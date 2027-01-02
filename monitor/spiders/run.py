"""Site-aware bulletin collector. Do not publish article bodies or raw HTML."""
from shared import ROOT,spool,scan
from profiles import SITES
from upgrade import v4
import datetime as dt
from urllib.parse import urlsplit,parse_qsl,urlunsplit,urlencode
import concurrent.futures as cf
import hashlib, json, re, time, requests
from bs4 import BeautifulSoup
from urllib.robotparser import RobotFileParser
from pathlib import Path

DAY=dt.datetime.now(scan.TZ).date().isoformat()
BASE=ROOT/'runs'/DAY[:7]/DAY
RELATED={6:'超燃动力|固体氧化物|SOEC|SOFC',7:'臻泰',45:'STX에너지솔루션|STX Energy Solution',56:'森村|Morimura'}
PARAM=re.compile(r'(?<![\d.,])\d+(?:\.\d+)?\s*(?:[kMG]W(?:h|e)?|W/cm²|mW/cm²|°C|℃|%|Nm³/h|kWh/kg|小时)(?![a-z])')
MONTHS='Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.lower().split()
DATE=re.compile(r'(?<!\d)(20\d\d)[.年/\- ]+\s*(\d{1,2})[.月/\- ]+\s*(\d{1,2})(?!\d)')
META='meta[property="article:published_time"],meta[name="date"],meta[itemprop="datePublished"]'
GENERIC=re.compile(r'^(read more|continue reading|learn more|more|查看详情|详情|view more|download|[→»\d]+)$',re.I)

def date(s):
    m=DATE.search(s)
    try:
        if m:return dt.date(*map(int,m.groups())).isoformat()
        m=re.search(r'\b(\d{1,2})[./](\d{1,2})[./](20\d\d)\b',s)
        if m and (int(m[1])>12 or int(m[2])>12 or m[1]==m[2]):
            a,b,y=map(int,m.groups())
            return dt.date(y,min(a,b),max(a,b)).isoformat()
        m=re.search(r'\b(\d{1,2})?\s*([a-zA-Z]{3,9})\.?\s+(\d{1,2})?,?\s*(20\d\d)\b',s)
        if m:return dt.date(int(m[4]),MONTHS.index(m[2][:3].lower())+1,int(m[1] or m[3])).isoformat()
    except (ValueError,TypeError):pass
    return None

def path(u):
    p=urlsplit(u)
    return p.path or '/'

def canonical(base,href):
    try:
        u=scan.clean(base,href.strip())
        p=urlsplit(u)
        if p.scheme!='https' or len(u)>550 or p.port not in (443,None):return ''
        args=[(k,v) for k,v in parse_qsl(p.query) if k.lower() not in
              ('page','pageindex','npage','listrowsize','f','param2','search_txt','searchword','searchtype','trk')]
        return urlunsplit((p.scheme,p.netloc,p.path,urlencode(sorted(args)),''))
    except (ValueError,AttributeError):return ''

def text(node):
    return ' '.join(node.stripped_strings) if node else ''

def inspect_html(raw):
    soup=BeautifulSoup(raw,'html.parser')
    if re.search('access denied|just a moment|captcha|维护中|forbidden|page not found|ページが見つかりません|robot check|404 not found|系统维护',text(soup.title),re.I):
        raise ValueError('maintenance_or_error')
    return soup

def listing(key,url,raw):
    soup=inspect_html(raw)
    entries=[]
    for node in soup.select('a[href]'):
        href=node['href']
        if not href or href.startswith(('#','javascript:', 'mailto:')):continue
        u=canonical(url,href)
        if not u or not v4.matches(key,u,SITES[key]):continue
        title=text(node) or node.get('title','') or node.get('aria-label','')
        card=node.find_parent(['li','tr','article']) or node.parent
        if key==7:title=text(node.select_one('.news-item-title')) or title
        if not title or GENERIC.fullmatch(title):
            title=text(card.select_one('h2,h3,h4,.title')) or title
        when=date(text(node)[:90])
        if not when and card and len(card.select('a[href]'))<=3:
            when=date(text(card)[:180])
        entries.append((u,title,when))
    follow=None
    for a in soup.select('a[href]'):
        if 'next' in a.get('rel',[]) or text(a).lower() in ('next','下页','下一页','次へ','다음','2','next page'):
            try:target=scan.clean(url,a['href'])
            except ValueError:continue
            if target and urlsplit(target).netloc==urlsplit(url).netloc and re.search(r'page[/=_-]?2\b|page=2|index_2\.',target,re.I):
                follow=target;break
    return entries,follow

def extract(key,url,raw):
    p=SITES[key]
    h=inspect_html(raw)
    for e in h.select('script,style,nav,footer,noscript,aside:not(.bbs-view-top) .share'):e.decompose()
    head=h.select_one('meta[property="og:title"]')
    title=text(h.select_one(p.title)) or (head and head.get('content')) or text(h.title)
    if title.lower() in ('home','news','뉴스','공지사항','보도자료','press release') or len(title)<4:
        title=(head and head.get('content')) or text(h.title)
    when=None
    for d in h.select(META+','+p.date+',time[datetime]')[:6]:
        when=date(d.get('content') or d.get('datetime') or text(d)[:170])
        if when:break
    blocks=h.select(p.body)
    if not blocks:blocks=h.select('article,main,[itemprop=articleBody],.entry-content')
    if not blocks and key in (4,7,47):
        blocks=[x for x in h.select('div,section') if len(text(x))>=100 and len(x.select('a'))<8
                and (scan.KEY.search(text(x)) or x.find('p'))]
        if blocks:blocks=[min(blocks,key=lambda x:abs(len(text(x))-1200))]
    if not blocks:raise ValueError('body_not_located')
    section=max(blocks,key=lambda b:len(text(b)))
    if key in (14,22,23,26,51,53,56) and head:title=head.get('content') or title
    title=re.sub('<[^>]+>',' ',title).strip()
    if len(text(section))<60 and section.find('img'):
        img=section.find('img')
        src=img.get('data-src') or img.get('src','')
        return dict(detail_title=title[:220],published=when,chars=0,files=[],image_only=True,_src=src,
                    topic=bool(scan.KEY.search(title)),body_sha=hashlib.sha256(str(section).encode()).hexdigest())
    body=text(section)
    if len(body)<60:raise ValueError('image_or_short_body' if section.find('img') else 'short_body')
    if not when and key==3:when=date(text(h.select_one('.article'))[:170])
    pdfs=[]
    for a in h.select('a[href]'):
        u=canonical(url,a['href'])
        if u and (path(u).lower().endswith('.pdf') or re.search(r'첨부파일|\.pdf|附件下载',text(a),re.I)):
            if u not in pdfs and (a in section.descendants or key in (41,42,47,55,60)):
                pdfs.append(u)
    return dict(detail_title=title[:220],published=when,body_sha=hashlib.sha256(body.encode()).hexdigest(),
                chars=len(body),files=pdfs[:10],topic=bool(scan.KEY.search(title+' '+body)),
                related_match=key not in RELATED or bool(re.search(RELATED[key],title+' '+body,re.I)),
                values=list(dict.fromkeys(PARAM.findall(body)))[:20] if scan.KEY.search(body) else [])

class Client:
    def __init__(self,allowed):
        self.allowed=allowed
        self.s=requests.Session()
        self.s.headers['User-Agent']=scan.BOT+'/3.0'
        self.rules={}
        self.stop=set()
    def get(self,url):
        for _ in range(4):
            p=urlsplit(url)
            if p.scheme!='https' or p.netloc not in self.allowed:raise ValueError('external_link')
            host=p.netloc
            if host in self.stop:raise ValueError('host_deferred')
            if host not in self.rules:
                self.stop.add(host)
                raw=scan.request(self.s,'https://'+host+'/robots.txt',True)
                for hop in range(3):
                    if isinstance(raw,bytes):break
                    target=urlsplit(raw[1])
                    if target.scheme!='https' or target.netloc!=host or not target.path.endswith('/robots.txt'):
                        raise ValueError('robots_redirect')
                    raw=scan.request(self.s,raw[1],True)
                if not isinstance(raw,bytes):raise ValueError('robots_redirect')
                rp=RobotFileParser()
                rp.parse(raw.decode('utf8','replace').splitlines())
                self.rules[host]=rp
                self.stop.remove(host)
            rp=self.rules[host]
            delay=rp.crawl_delay(scan.BOT) or 1
            if not rp.can_fetch(scan.BOT,url) or delay>20:raise ValueError('robots_policy')
            time.sleep(delay)
            try:raw=scan.request(self.s,url)
            except requests.HTTPError as e:
                if e.response.status_code in (429,403):self.stop.add(host)
                raise
            if isinstance(raw,bytes):return raw
            url=raw[1]
        raise ValueError('redirect_limit')

def reason(e):
    if isinstance(e,requests.HTTPError):return 'HTTP_'+str(e.response.status_code)
    if type(e)==ValueError and re.fullmatch('[a-z_]{3,40}',str(e)):return str(e)
    return type(e).__name__

def run_one(source):
    i=source['id']; k=f'{i:02d}'; p=SITES[i]
    statefile=ROOT/'state'/'spiders'/(k+'.json')
    state=scan.read(statefile,{})
    seen=state.get('seen',{})
    entries={}
    issues=[]
    pages=list(source['pages'])
    urls=[u for u in pages if re.search(p.sections,path(u),re.I)]+list(p.extra)
    urls=list(dict.fromkeys(urls+v4.EXTRA.get(i,[])))
    allowed={urlsplit(u).netloc for u in pages+list(p.extra)}
    client=Client(allowed)
    static=scan.read(ROOT/'state'/(k+'.json'),{})
    checks={a['url']:a for a in scan.read(BASE/(k+'.json'),{}).get('pages',[])}
    def offer(u,t,d,where,kind='article'):
        u=canonical(where,u)
        if not u:return
        host=urlsplit(u).netloc
        if host not in allowed:
            if 'www.'+host not in allowed and not (host.startswith('www.') and host[4:] in allowed):return
            allowed.add(host)
        if path(u).lower().endswith('.pdf'):kind='pdf'
        if not t or GENERIC.fullmatch(t):t=''
        t=' '.join(t.split())[:210]
        if u not in entries:entries[u]=dict(title=t,date=d,listed_at=where,kind=kind)
        else:
            if len(t)>len(entries[u]['title']):entries[u]['title']=t
            if d:entries[u]['date']=d
    paged=False
    for u in urls:
        if (p.mode=='product' or i==34 and 'newgensofc' in u):
            offer(u,source['pages'][u],None,u,'product')
        try:
            f=spool(u)
            if f.exists():raw=f.read_bytes()
            elif checks.get(u,{}).get('status')=='failed':
                raise ValueError('static_failed')
            elif u in static and u in checks:
                for link,t in static[u]['links'].items():
                    if v4.matches(i,link,p):offer(link,t,None,u)
                continue
            else:raw=client.get(u)
            found,nxt=listing(i,u,raw)
            for link,t,d in found:offer(link,t,d,u)
            if nxt and not paged and nxt!=u:
                paged=True
                for link,t,d in listing(i,nxt,client.get(nxt))[0]:offer(link,t,d,nxt)
        except Exception as e:
            issues.append([u,checks.get(u,{}).get('reason') or reason(e)])
    for row in scan.read(BASE/'enhanced.json',{}).get('results',[]):
        if row['company']!=source['name'] or row['status']=='failed' or row['kind']=='pdf':continue
        meta=scan.read(ROOT/'state'/'enhanced.json',{}).get(row['url'],{})
        for link,t in meta.get('links',{}).items():
            if row['kind']=='rss':offer(link,t['title'],date(t['date'] or ''),row['url'],'feed')
            elif v4.matches(i,link,p):offer(link,t,None,row['url'])
    if not entries:
        for where,meta in static.items():
            if where not in checks or checks[where].get('status')=='failed':continue
            for link,t in meta.get('links',{}).items():
                if v4.matches(i,link,p):offer(link,t,None,where)
    if not entries and i in v4.DYNAMIC:
        for where in urls[:2]:
            if checks.get(where,{}).get('reason','').startswith(('robots_HTTP','HTTP_403','HTTP_429')):continue
            if where==urls[0] and len(urls)>1 and path(where)=='/':continue
            try:
                for link,t in v4.render(client,where).items():
                    if v4.matches(i,link,p):offer(link,t,None,where)
                if entries:break
            except Exception as e:issues.append([where,reason(e)])
    live=len(entries)
    backlog=0
    for u,old in reversed(list(seen.items())):
        if backlog>=3:break
        if urlsplit(u).netloc not in allowed:continue
        if u in entries or (old.get('last_success') and not old.get('image_only')) or old.get('kind')=='pdf':continue
        if old.get('attempt') and old['attempt']<(dt.date.fromisoformat(DAY)-dt.timedelta(days=14)).isoformat():continue
        offer(u,old['title'],old.get('date'),old['listed_at'],old['kind'])
        if u in entries:entries[u]['backfill']=True;backlog+=1
    prior=scan.read(BASE/'spiders'/(k+'.json'),{})
    changes=prior.get('changes',[])
    def rank(u):
        x=entries[u]
        old=seen.get(u,{})
        return (bool(old) and old.get('title')==x['title'],old.get('attempt',''),
                not bool(scan.KEY.search(u+' '+x['title'])),not bool(x['date']),-int((x.get('date') or '0').replace('-','')))
    budget=4 if source['priority']=='S' else 2
    if live>budget:budget+=2
    budget+=min(backlog,1)
    results=[]
    for u in sorted(entries,key=rank):
        x=entries[u]; old=seen.get(u,{})
        now=dict(old,**x)
        now['backfill']=bool(x.get('backfill'))
        event='new_candidate' if not old and state else 'baseline' if not old else 'retitled' if x['title']!=old.get('title') else 'known'
        check='pending'
        if x['kind']=='pdf':check='pdf_link'
        if budget>0 and (x['kind']!='pdf' or p.mode in ('archive','filing','catalog') or i==55):
            budget-=1
            now["attempt"]=DAY
            try:
                f=spool(u)
                raw=f.read_bytes() if f.exists() else client.get(u)
                if x['kind']=='pdf':
                    import sys
                    if str(ROOT/'v2') not in sys.path:sys.path.insert(0,str(ROOT/'v2'))
                    import collect
                    doc=collect.pdf(raw)
                    body=dict(body_sha=doc['file_sha'],pdf=doc,topic=bool(doc['keyword_pages']),files=[u])
                else:
                    try:body=extract(i,u,raw)
                    except ValueError as exc:
                        if i not in (4,7,47) or str(exc) not in ('body_not_located','short_body'):raise
                        body=extract(i,u,v4.render(client,u,True))
                if body.get('image_only'):
                    src=body.pop('_src')
                    try:
                        if not src:raise ValueError('missing_image')
                        img,txt=v4.image(client,u,src)
                        body.update(ocr=True,image_url=img,chars=len(txt),topic=bool(scan.KEY.search(txt) or body['topic']),
                                    body_sha=hashlib.sha256(txt.encode()).hexdigest(),values=list(dict.fromkeys(PARAM.findall(txt)))[:20])
                    except Exception as e:body['ocr_error']=reason(e)
                diff=v4.delta(old,body)
                if diff:now.update(delta=diff,delta_day=DAY)
                for field in ('image_only','ocr','ocr_error','image_url','values','published','related_match','detail_title','pdf','chars'):
                    now.pop(field,None)
                if old.get('body_sha') and old['body_sha']!=body['body_sha']:event='body_changed'
                now.update(body)
                if not body.get('image_only'):now['last_success']=DAY
                check='image_only' if body.get('image_only') else 'parsed'
            except Exception as e:check=reason(e)
        if i in RELATED and not now.get('related_match') and not re.search(RELATED[i],x['title'],re.I):
            event='unmatched_affiliate'
        if old and check=='parsed' and (now['backfill'] or old.get('image_only') or (not old.get('body_sha') and event=='known')):event='detail_backfill'
        if event in ('detail_backfill','new_candidate','retitled','body_changed') and u not in changes:changes.append(u)
        seen[u]=now
        results.append(dict(uid=scan.marker(k,u),url=u,event=event,check=check,**now))
    if entries:scan.write(statefile,dict(seen=seen))
    report=dict(id=k,name=source['name'],scope=p.mode,sections=urls,issues=issues,
                parsed=sum(r['check']=='parsed' for r in results),candidates=live,backlog=backlog,
                pdf_links=sum(r['kind']=='pdf' for r in results),changes=changes)
    scan.write(BASE/'spiders'/(k+'.json'),dict(report,items=results))
    return {key:report[key] for key in ('id','name','scope','parsed','candidates','pdf_links')}|dict(changes=len(changes),issues=len(issues))

def safe_run(s):
    try:return run_one(s)
    except Exception as e:return dict(id=str(s['id']).zfill(2),name=s['name'],error=reason(e))

if __name__=='__main__':
    sources=scan.read(ROOT/'sources.json',[])
    with cf.ThreadPoolExecutor(8) as pool:rows=list(pool.map(safe_run,sources))
    scan.write(BASE/'spiders'/'index.json',dict(date=DAY,companies=rows))
    print('Profiles',len(rows),'lists',sum(bool(r.get('candidates')) for r in rows),
          'detail sources',sum(bool(r.get('parsed')) for r in rows),'errors',sum('error' in r for r in rows))
    import review_queue
    review_queue.publish(BASE, DAY, rows, True)
    v4.report(ROOT,BASE,DAY,rows,v4.filings(Client,reason,DAY))
