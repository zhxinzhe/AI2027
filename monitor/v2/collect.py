"""Independent RSS, PDF and dynamic-page checks for the public SOFC digest."""
import sys, re, sqlite3, hashlib, json, time, subprocess, shutil
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urlsplit
from urllib.robotparser import RobotFileParser
from tempfile import TemporaryDirectory

import requests
from defusedxml import ElementTree as ET
HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
import scan

def digest(data):
    return hashlib.sha256(data).hexdigest()

def feed(url,raw):
    root=ET.fromstring(raw)
    entries={}
    for el in root.iter():
        if el.tag.split('}')[-1] not in ('item','entry'): continue
        label=' '.join((el.findtext('{*}title') or '').split())[:220]
        date=next((el.findtext('{*}'+tag) for tag in ('pubDate','published','updated','date') if el.findtext('{*}'+tag)),None)
        for link in el.findall('{*}link'):
            if link.get('rel','alternate')!='alternate':continue
            value=link.get('href') or link.text
            if not value or not label:continue
            u=scan.clean(url,value.strip())
            if u.startswith(('https://','http://')) and len(u)<600:
                entries[u]=dict(title=label,date=date and date[:70])
                break
        if len(entries)>=100:break
    if not entries:raise ValueError('no_feed_items')
    return dict(links=entries)

def pdf(data):
    import pymupdf
    if not data.startswith(b'%PDF-'):raise ValueError('invalid_pdf')
    marks=[];ocr=[];skipped=[];hits=[]
    with pymupdf.open(stream=data,filetype='pdf') as doc:
        total=doc.page_count
        for i in range(min(total,40)):
            p=doc[i]
            txt=p.get_text()
            if len(txt.strip())<32:
                if len(ocr)<3 and shutil.which('tesseract'):
                    scale=min(2,1800/max(p.rect.width,p.rect.height,1))
                    img=p.get_pixmap(matrix=pymupdf.Matrix(scale,scale),colorspace=pymupdf.csGRAY)
                    try:
                        txt=subprocess.run(['tesseract','stdin','stdout','-l','eng+chi_sim+kor+jpn'],input=img.tobytes('png'),capture_output=True,timeout=20,check=True).stdout.decode('utf8','replace')
                        ocr.append(i+1)
                    except subprocess.SubprocessError:pass
                if len(txt.strip())<10:skipped.append(i+1)
            normalized=' '.join(txt.split())
            marks.append(digest(normalized.encode()))
            if scan.KEY.search(normalized):hits.append(i+1)
    if not marks or len(skipped)==len(marks):raise ValueError('pdf_text_unavailable')
    return dict(file_sha=digest(data),pages=total,hashes=marks,ocr=ocr,
                unreadable=skipped,truncated=total>len(marks),keyword_pages=hits)

def rules_for(s,host):
    data=scan.request(s,'https://'+host+'/robots.txt',True)
    if not isinstance(data,bytes):raise ValueError('robots_redirect')
    r=RobotFileParser()
    r.parse(data.decode('utf8','replace').splitlines())
    return r

def render(url,rule):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as api:
        chrome=shutil.which('google-chrome') or shutil.which('chromium-browser')
        b=api.chromium.launch(executable_path=chrome,headless=True)
        try:
            c=b.new_context(service_workers='block',accept_downloads=False,user_agent=scan.BOT+'/2.0')
            c.route_web_socket('**/*',lambda ws:ws.close())
            def intercept(route):
                r=route.request
                u=urlsplit(r.url)
                if (r.method!='GET' or r.resource_type not in ('document','script','fetch','xhr')
                        or u.scheme!='https' or u.netloc!=urlsplit(url).netloc
                        or not rule.can_fetch(scan.BOT,r.url)):
                    return route.abort()
                # Fetch without following off-origin redirects.
                try:response=route.fetch(max_redirects=0,timeout=9000)
                except Exception:return route.abort()
                if 300<=response.status<400:return route.abort()
                route.fulfill(response=response)
            c.route('**/*',intercept)
            page=c.new_page()
            res=page.goto(url,wait_until='domcontentloaded',timeout=21000)
            if not res or res.status>=400:raise ValueError('render_http_error')
            page.wait_for_timeout(2500)
            html=page.content()
            for frame in page.frames[1:6]:
                if urlsplit(frame.url).netloc==urlsplit(url).netloc:
                    html=html.replace('</body>',frame.locator('body').inner_html(timeout=2000)+'</body>',1)
            value=scan.parse(url,html)
            if not value['links']:raise ValueError('render_no_links')
            return value
        finally:b.close()

def read_pdf(s,url):
    with s.get(url,stream=True,timeout=(6,20),allow_redirects=False) as res:
        res.raise_for_status()
        if res.is_redirect:raise ValueError('redirect_review')
        buf=bytearray()
        for chunk in res.iter_content(65536):
            buf.extend(chunk)
            if len(buf)>16_000_000:raise ValueError('oversize')
        return pdf(bytes(buf))

def retrieve(item):
    kind,key,url=item
    try:
        with requests.Session() as s:
            s.headers['User-Agent']=scan.BOT+'/2.0'
            rule=rules_for(s,urlsplit(url).netloc)
            if not rule.can_fetch(scan.BOT,url):raise ValueError('robots_disallow')
            delay=rule.crawl_delay(scan.BOT) or 1
            if delay>20:raise ValueError('long_crawl_delay')
            time.sleep(delay)
            if kind=='render':return render(url,rule)
            if kind=="pdf":return read_pdf(s,url)
            raw=scan.request(s,url)
            if not isinstance(raw,bytes):raise ValueError('redirect_review')
            return feed(url,raw)
    except requests.HTTPError as exc:return 'HTTP_'+str(exc.response.status_code)
    except Exception as exc:
        msg=str(exc)
        return msg if type(exc)==ValueError and re.fullmatch('[a-z_]{2,40}',msg) else type(exc).__name__

def compare(old,new):
    if isinstance(new,str):return dict(status='failed',reason=new)
    result=dict(status='baseline' if old is None else ('same' if old==new else 'changed'))
    if 'links' in new:
        result['count']=len(new['links'])
        result['items']=[dict(url=u,**(t if isinstance(t,dict) else {'title':t}))
                         for u,t in new['links'].items() if old and old['links'].get(u)!=t]
    else:
        result.update({k:v for k,v in new.items() if k!='hashes'})
        if old:
            result['changed_pages']=[i+1 for i,v in enumerate(new['hashes']) if old['hashes'][i:i+1]!=[v]]
            result['previous_pages']=old['pages']
    return result

def database(root,dest):
    with sqlite3.connect(dest) as db:
        db.execute('CREATE TABLE IF NOT EXISTS history(day,company,kind,url,status,detail, PRIMARY KEY(day,company,kind,url))')
        for f in root.glob('runs/*/*/enhanced.json'):
            r=scan.read(f,{})
            for x in r['results']:
                db.execute('INSERT OR REPLACE INTO history VALUES(?,?,?,?,?,?)',
                    (r['date'],x['company'],x['kind'],x['url'],x['status'],json.dumps(x,ensure_ascii=False)))
        return db.execute('SELECT count(*) FROM history').fetchone()[0]

def main():
    root=scan.ROOT
    day=scan.dt.datetime.now(scan.TZ).date().isoformat()
    base=root/'runs'/day[:7]/day
    cfg=scan.read(HERE/'config.json',{})
    sources={str(x['id']):x for x in scan.read(root/'sources.json',[])}
    items=[(kind,key,u) for kind,table in cfg.items() for key,urls in table.items() if key in sources
           for u in (urls if isinstance(urls,list) else [urls])]
    # Only fixed, reviewed targets and at most one newly linked same-site PDF per company.
    for k,x in sources.items():
        rows=scan.read(base/(k.zfill(2)+'.json'),{}).get('signals',[])
        hosts={urlsplit(u).netloc for u in x['pages']}
        for link in (i for row in rows for i in row['changes']):
            url=link['url']
            if (url.startswith('https://') and urlsplit(url).netloc in hosts and
                urlsplit(url).path.lower().endswith('.pdf') and link['relevant'] and
                ('pdf',k,url) not in items):
                items.append(('pdf',k,url));break
        if len(items)>=25:break
    statefile=root/'state'/'enhanced.json'
    state=scan.read(statefile,{})
    prev=scan.read(base/'enhanced.json',{})
    signals=prev.get('signals',[])
    rows=[]
    def group(host):
        return [(i,retrieve(i)) for i in items if urlsplit(i[2]).netloc==host]
    def collect_groups():
        hosts={urlsplit(i[2]).netloc for i in items}
        browser_hosts={urlsplit(i[2]).netloc for i in items if i[0]=='render'}
        with ThreadPoolExecutor(4) as pool:
            yield from pool.map(group,sorted(hosts-browser_hosts))
        for host in sorted(browser_hosts):
            yield group(host)
    for group_rows in collect_groups():
        for (kind,k,url),value in group_rows:
            row=dict(kind=kind,company=sources[k]['name'],url=url,**compare(state.get(url),value))
            if row['status']=='changed' and row not in signals:signals.append(row)
            if row['status']!='failed':state[url]=value
            rows.append(row)
            print(kind,k,row['status'],row.get('reason',''),row.get('count',''),flush=True)
    scan.write(statefile,state)
    scan.write(base/'enhanced.json',dict(date=day,results=rows,signals=signals))
    with TemporaryDirectory() as d:print('SQLite records',database(root,Path(d)/'history.db'))

if __name__=='__main__':
    if len(sys.argv)==3 and sys.argv[1]=='--sqlite':print(database(scan.ROOT,sys.argv[2]))
    else:main()
