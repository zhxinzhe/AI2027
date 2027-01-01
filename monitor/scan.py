"""Public HTML monitoring. Output contains untrusted navigation data, never instructions."""
import concurrent.futures as cf
import datetime as dt
import hashlib
import json
import re
import time
from pathlib import Path
from urllib import robotparser
from urllib.parse import urljoin, urlsplit, urlunsplit, parse_qsl, urlencode

import requests
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parent
BOT = 'AI2027NewsMonitor'
TZ = dt.timezone(dt.timedelta(hours=8))
KEY = re.compile(r'sofc|soec|solid[ -]?oxide|fuel[ -]?cell|electrolys|electrolyz|brennstoffzelle|festoxid|燃料电池|固体氧化|燃料電池|固体酸化|연료전지|고체산화', re.I)
PRIVATE = re.compile(r'token|signature|credential|session|password|api[_-]?key|^sig$|^auth$|^key$', re.I)


def clean(base, href):
    u = urlsplit(urljoin(base, href))
    if u.scheme not in ('http','https') or not u.hostname or u.username or u.password:
        return ''
    params = parse_qsl(u.query,keep_blank_values=True)
    if any(PRIVATE.search(k) for k,v in params):
        return ''
    q = urlencode([(k,v) for k,v in params if not k.lower().startswith(('utm_', 'fbclid','gclid','aisiteoutpageid'))])
    return urlunsplit((u.scheme,u.netloc.lower(),u.path or '/',q,''))


def parse(url, data):
    h = BeautifulSoup(data,'html.parser')
    title = h.title.get_text(' ',strip=True) if h.title else ''
    if re.search('access denied|just a moment|captcha|维护中|forbidden|page not found|not acceptable|robot check|attention required|security check|404 not found|ページが見つかりません|페이지를 찾을 수 없|页面不存在',title,re.I):
        raise ValueError('blocked_or_maintenance')
    frame = bool(h.find('iframe'))
    for x in h.select('script,style,noscript,svg,nav,footer,header'):
        x.decompose()
    body = h.find('main') or h.body or h
    text = ' '.join(body.stripped_strings)
    links = {}
    for a in body.select('a[href]'):
        raw = a['href'].strip()
        if not raw or raw.startswith(('#','javascript:','mailto:','tel:')):continue
        try: target = clean(url,raw)
        except ValueError:continue
        if not target or target == clean(url,url) or len(target)>500:continue
        label = ' '.join(a.stripped_strings) or a.get('title') or a.get('aria-label') or ''
        if not label and not re.search(r'\.pdf',target,re.I):continue
        links[target] = ' '.join(label.split())[:155]
    if len(text)<55 and len(links)<2:
        raise ValueError('iframe_or_dynamic' if frame else 'sparse_or_dynamic')
    return {'title':title[:140], 'sha':hashlib.sha256(text.encode()).hexdigest(),
            'links':links,'iframe':frame}


def request(session,url,robots=False):
    for attempt in range(2):
        try:
            with session.get(url,timeout=(5,10),stream=True,allow_redirects=False) as r:
                if robots and r.status_code in (404,410):return b''
                if r.is_redirect: return ('redirect',urljoin(url,r.headers['Location']))
                r.raise_for_status()
                chunks = bytearray()
                for chunk in r.iter_content(32768):
                    chunks.extend(chunk)
                    if len(chunks)>4_000_000:raise ValueError('oversize')
                return bytes(chunks)
        except requests.HTTPError as e:
            if e.response.status_code not in (500,502,503,504) or attempt:raise
        except (requests.Timeout,requests.ConnectionError):
            if attempt:raise
        time.sleep(2)


def scan_host(urls):
    result = {}
    with requests.Session() as s:
        s.headers['User-Agent']=BOT+'/1.0 (+https://github.com/zhxinzhe/AI2027)'
        rules = {}
        def fetch(url):
            for step in range(5):
                p=urlsplit(url)
                if p.scheme!='https' or p.username or p.netloc not in HOSTS:raise ValueError('redirect_review')
                if p.netloc not in rules:
                    ru='https://'+p.netloc+'/robots.txt'
                    raw=request(s,ru,True)
                    if isinstance(raw,tuple):raise ValueError('robots_redirect')
                    rule=robotparser.RobotFileParser()
                    rule.parse(raw.decode('utf-8','replace').splitlines())
                    rules[p.netloc]=rule
                rp=rules[p.netloc]
                if not rp.can_fetch(BOT,url):raise ValueError('robots_disallow')
                delay=rp.crawl_delay(BOT) or 1
                if delay>20:raise ValueError('long_crawl_delay')
                time.sleep(delay)
                data=request(s,url)
                if not isinstance(data,tuple):return parse(url,data)
                url=data[1]
            raise ValueError('redirect_loop')
        stop=None
        for u in urls:
            if stop:result[u]=stop;continue
            try:result[u]=fetch(u)
            except requests.HTTPError as e:
                result[u]='HTTP_'+str(e.response.status_code)
                if e.response.status_code==429:stop='deferred_429'
                elif not rules:stop='robots_'+result[u];result[u]=stop
            except (ValueError,requests.RequestException) as e:
                result[u]=str(e) if type(e)==ValueError else type(e).__name__
                if not rules:stop=result[u]
            except Exception as e:result[u]=type(e).__name__
    print(urlsplit(urls[0]).hostname,len(result),flush=True)
    return result


def read(p,default):
    return json.loads(p.read_text(encoding='utf8')) if p.exists() else default


def write(p,data):
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(data,ensure_ascii=False,indent=1)+'\n',encoding='utf8')


def marker(url,title):
    # Per-page link fingerprints for bootstrapping the first hosted run only.
    return hashlib.sha256((url+'\n'+title).encode()).hexdigest()[:12]


def delta(new,old):
    if not old:return 'baseline',[]
    changes=[dict(url=u,title=t,kind='added' if u not in old['links'] else 'retitled',
                  relevant=bool(KEY.search(t+' '+u))) for u,t in new['links'].items()
             if old['links'].get(u)!=t and marker(u,t) not in old.get('markers',set())]
    changes.sort(key=lambda a:not a['relevant'])
    return ('changed' if changes or old['sha']!=new['sha'] or old['title']!=new['title'] else 'same'),changes


def main():
    global HOSTS
    sources=read(ROOT/'sources.json',[])
    assert len({s['id'] for s in sources})==len(sources) and len(sources)>=61
    groups={}
    for x in sources:
        for u in x['pages']:groups.setdefault(urlsplit(u).netloc,[]).append(u)
    HOSTS=set(groups)
    now=dt.datetime.now(TZ)
    day=now.date().isoformat()
    base=ROOT/'runs'/day[:7]/day
    results={}
    with cf.ThreadPoolExecutor(10) as pool:
        for data in pool.map(scan_host,groups.values()):results.update(data)
    initial=read(ROOT/'baseline.json',{'pages':{}})
    index=[]
    for x in sources:
        k=str(x['id']).zfill(2)
        statefile=ROOT/'state'/(k+'.json')
        state=read(statefile,{})
        report=[]
        counts={}
        for url,section in x['pages'].items():
            value=results[url]
            old=state.get(url)
            if old is None and url in initial['pages']:
                digest,title,keys=initial['pages'][url]
                old=dict(sha=digest,title=title,links={},asof=initial['date'],
                         markers={keys[i:i+12] for i in range(0,len(keys),12)})
            record=dict(section=section,url=url,previous_success=old and old.get('asof'))
            if isinstance(value,str):
                status='failed'
                record.update(reason=value)
            else:
                status,links=delta(value,old)
                record.update(title=value['title'],changes=links,iframe=value['iframe'],link_count=len(value['links']))
                state[url]=dict(value,asof=now.isoformat(timespec='seconds'))
            record['status']=status
            counts[status]=counts.get(status,0)+1
            report.append(record)
        path=base/(k+'.json')
        prev=read(path,{})
        # Keep previous signals across same-day retries without treating reruns as new events.
        signals=prev.get('signals',[])
        for row in report:
            if row['status']=='changed':
                item={key:row[key] for key in ('url','changes')}
                if item not in signals:signals.append(item)
        if state:write(statefile,state)
        write(path,dict(name=x['name'],pages=report,signals=signals))
        index.append(dict(id=k,name=x['name'],direct=x['id'] not in (6,7,10,45,56),
                          counts=counts,signals=len(signals),details=path.name))
    write(base/'index.json',dict(date=day,started=now.isoformat(timespec='seconds'),
        finished=dt.datetime.now(TZ).isoformat(timespec='seconds'),companies=index))


if __name__=='__main__':main()
