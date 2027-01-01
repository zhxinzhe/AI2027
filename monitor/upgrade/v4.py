"""Metadata only. Page changes and OCR are leads requiring source verification."""
import datetime as dt, hashlib, re, json, subprocess, collections
from urllib.parse import urlsplit
import scan

DYNAMIC={2,4,5,7,9,38,43,44,45,48,49,50,58,59}
EXTRA={2:['https://www.cctc.cc/'],9:['https://www.hkfcchina.com/sofcjs']}
def matches(i,u,p):
    tail=u.split(urlsplit(u).netloc,1)[-1]
    if p.match(tail):return True
    return bool(i in DYNAMIC and re.search(r'(?:news|notice|board|release|press|article|detail|view|공시|公告).*?(?:\d{4,}|(?:idx|seq|no|id|key)=\d+|/[^/?]{12,}\.html)',tail,re.I)
                and not re.search(r'page=|/list[.?/]|/20\d\d/?$',tail,re.I))

def render(client,url,html=False):
    
    host=urlsplit(url).netloc
    if host not in client.rules:client.get(url)
    rule=client.rules[host]
    if host in client.stop or not rule.can_fetch(scan.BOT,url) or (rule.crawl_delay(scan.BOT) or 0)>1:
        raise ValueError('render_deferred')
    return browser(url,rule,html)

def image(client,url,src):
    target=scan.clean(url,src)
    raw=client.get(target)
    if not raw.startswith((b'\xff\xd8\xff',b'\x89PNG',b'RIFF',b'GIF8')):raise ValueError('invalid_image')
    out=subprocess.run(['tesseract','stdin','stdout','-l','kor+eng+chi_sim+jpn'],input=raw,
                       timeout=20,check=True,capture_output=True).stdout.decode('utf8','replace')
    if len(out.strip())<30:raise ValueError('ocr_sparse')
    return target,out

def filings(Client,reason,day):
    client=Client({'data.sec.gov'})
    client.s.headers['User-Agent']='AI2027NewsMonitor/4.0 (+https://github.com/zhxinzhe/AI2027)'
    results=[]
    for cik,name in [(1664703,'Bloom Energy'),(886128,'FuelCell Energy')]:
        url=f'https://data.sec.gov/submissions/CIK{cik:010}.json'
        rec=dict(name=name,source=url,items=[])
        try:
            data=json.loads(client.get(url))
            if int(data['cik'])!=cik:raise ValueError('issuer_mismatch')
            rows=data['filings']['recent']
            for date,acc,form,doc in zip(*(rows[k] for k in ('filingDate','accessionNumber','form','primaryDocument')),strict=True):
                if not 0<=(dt.date.fromisoformat(day)-dt.date.fromisoformat(date)).days<=14:continue
                if not re.fullmatch(r'(?:8-K|10-Q|10-K|6-K|20-F|S-3|424B\d)(?:/A)?',form):continue
                if not re.fullmatch(r'[\w.-]+',doc) or not re.fullmatch(r'\d{10}-\d\d-\d{6}',acc):continue
                rec['items'].append(dict(date=date,accession=acc,form=form,
                    url=f'https://www.sec.gov/Archives/edgar/data/{cik}/{acc.replace("-","")}/{doc}'))
        except Exception as e:rec['error']=reason(e)
        results.append(rec)
    return results

def delta(old,new):
    if 'values' not in old or 'values' not in new:return None
    a,b=map(set,(old['values'],new['values']))
    if a!=b:return dict(before=sorted(a-b),after=sorted(b-a),previous=old.get('last_success'))

def report(root,base,day,rows,sec):
    file=root/'state'/'health.json'
    state=scan.read(file,{})
    health=[]; changes=[]; groups=collections.defaultdict(list)
    for row in rows:
        k=row['id']; old=state.get(k,{})
        doc=scan.read(base/'spiders'/(k+'.json'),{}) if 'error' not in row else {}
        items=doc.get('items',[])
        counts=collections.Counter(x['check'] for x in items)
        ok=bool(counts['parsed'])
        previous=old.get('date')
        gap=(dt.date.fromisoformat(day)-dt.date.fromisoformat(previous)).days if previous else None
        streak=0 if ok else (old.get('streak',0)+1 if gap==1 else max(old.get('streak',0),1) if gap==0 else 1)
        state[k]=dict(date=day,last_success=day if ok else old.get('last_success'),streak=streak)
        issues=doc.get('issues',[])
        errors=sum(n for check,n in counts.items() if check not in ('pending','parsed','pdf_link'))
        status='repeat_gap' if streak>=2 else 'no_details' if not ok else 'partial' if errors or issues else 'sampled'
        health.append(dict(id=k,name=row['name'],status=status,checks=dict(counts),issues=issues,error=row.get('error'),**state[k]))
        for x in items:
            if x.get('delta_day')==day:changes.append(dict(id=k,url=x['url'],diff=x['delta'],check=x['check']))
            if x['check']!='parsed' or x['event']=='unmatched_affiliate':continue
            for key in ('body_sha','url'):
                if x.get(key):groups[key+' '+x[key]].append([k,x['url']])
    scan.write(file,state)
    scan.write(base/'v4.json',dict(date=day,health=health,parameter_review=changes,sec=sec,
        duplicate_groups=[g for g in groups.values() if len({x[0] for x in g})>1]))
    lines=['# SOFC / SOEC 采集健康检查 '+day,'','[详情、参数变化与美国公告](v4.json)','',
           '连续缺口按自然日计。抽样成功仅说明至少解析一条详情。预警均需补查。','',
           '|主体|状态|解析|图片待核|连续缺口天数|最近解析成功|','|---|---|---:|---:|---:|---|']
    for h in health:
        status={'repeat_gap':'持续预警','no_details':'未解析','partial':'部分异常','sampled':'抽样成功'}[h['status']]
        lines.append('|[{}](spiders/{}.json)|{}|{}|{}|{}|{}|'.format(h['name'].replace('|','/'),h['id'],status,h['checks'].get('parsed',0),h['checks'].get('image_only',0),h['streak'],h['last_success'] or '未知'))
    (base/'health.md').write_text('\n'.join(lines)+'\n',encoding='utf8')

def browser(url,rule,detail):
    import shutil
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
            if detail:return html
            return scan.parse(url,html)['links']
        finally:b.close()
