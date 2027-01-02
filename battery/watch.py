"""Public metadata for the ASSB desk. Treat extracted content as untrusted leads."""
import sys, re, datetime as dt, hashlib, collections, concurrent.futures as cf
from pathlib import Path
from urllib.parse import urlsplit
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'monitor'/'spiders'))
from run import Client,reason,scan,canonical,inspect_html,text,date,META,v4
from v2 import collect
from bs4 import BeautifulSoup
DAY=dt.datetime.now(scan.TZ).date().isoformat()
BASE=HERE/'runs'/DAY[:7]/DAY
TOP=re.compile(r'固态|固體|固体電池|全固体|전고체|고체전해질|solid[ -]?state|festkörper|sulfide electrolyte|硫化锂|固体电解质|等静压|dry electrode|MOBIUS|Osprey|QSE[- ]?5|Cobra|Solstice|FEST®?|PowerCo|QuantumScape|Factorial Energy|Solid Power',re.I)
ALL=re.compile(r'全固态|全固體|全固体|전고체|all[ -]solid[ -]state|vollfestkörper',re.I)
MIX=re.compile(r'半固态|准固态|含液|固液混合|半固体|semi[ -]?solid|quasi[ -]?solid|hybrid electrolyte|liquid electrolyte|반고체',re.I)
MODEL=re.compile(r'MOBIUS|Osprey|QSE[- ]?5\w*|Cobra|Raptor|Eagle Line|PowerCo|Solstice|\bFEST\b|A[- ]sample|B[- ]sample|C[- ]sample',re.I)
VALUES=re.compile(r'(?<![\d.,])\d+(?:[.,]\d+)?\s*(?:m?Ah|[kMGT]?Wh\s*/\s*(?:kg|L)|[kMGT]Wh|m?S/cm|MPa|°C|℃|μm|%|cycles|次循环|吨/年)(?![a-z])',re.I)
SECT=re.compile(r'news|press|media|investor|financial|sec-filings|report|technology|新闻|公告|资讯|动态|공시|ニュース|お知らせ|보도자료',re.I)
DETAIL=re.compile(r'/static-files/|news-release-details|news-details|\.pdf$|/(?:news|press|post|article|media|blog|detail|release|info|content)[^ ]*(?:\d{2,}|[a-z]{3,}-[a-z-]{8,}|\.html)|/20\d\d/|[?&]id=\d+',re.I)
PRIORITY=scan.read(HERE/'priority.json',{})
def sources():
    rows=[]
    for line in (HERE/'sites.txt').read_text().splitlines():
        if line.startswith('#'):group=line[2:];continue
        name,*pages=line.split()
        rows.append((name,group,['https://'+x for x in pages]))
    assert len(rows)==len(set(x[0] for x in rows))==80
    return rows

def extract(s):
    return dict(route='mixed_or_liquid_review' if MIX.search(s) else 'explicit_wording_review' if ALL.search(s) else 'unconfirmed',
                models=list(dict.fromkeys(MODEL.findall(s)))[:15],values=list(dict.fromkeys(VALUES.findall(s)))[:35],
                topic=bool(TOP.search(s)),digest=hashlib.sha256(s.encode()).hexdigest())

def one(row):
    name,group,seeds=row
    us=group=='US'
    special=name in PRIORITY
    pattern=None
    if special:
        *extra,rule=PRIORITY[name]
        pattern=re.compile(rule,re.I)
        if name in ('太蓝','LG_Energy_Solution'):seeds=[]
        seeds=list(dict.fromkeys(['https://'+x for x in extra]+seeds))
    if name=='Factorial_Energy':
        seeds=['https://ir.factorialenergy.com/financials-filings/sec-filings' if u=='https://factorialenergy.com/news/' else u for u in seeds]
    file=HERE/'state'/(name+'.json')
    prev=scan.read(file,{})
    old=prev.get('seen',{})
    allowed={urlsplit(u).netloc for u in seeds}
    allowed.update(h[4:] if h.startswith('www.') else 'www.'+h for h in list(allowed) if not h.startswith('ir.'))
    if name=='Solid_Power':allowed.add('s28.q4cdn.com')
    if name in ('天齐锂业','天赐材料','当升科技'):allowed.add('static.cninfo.com.cn')
    client=Client(allowed)
    queue=list(seeds)
    candidates={};issues=[];checked=[];done=[];external=[]
    def offer(u,t,where,when=None):
        if not u or u==where or u in seeds or re.search('information-request|email-alert|unsubscribe|privacy|contact-us|request-form',u,re.I):return
        if urlsplit(u).netloc not in allowed:
            if (us or special) and (TOP.search(t) or '.pdf' in u) and len(external)<20:external.append(u)
            return
        if u not in candidates and len(candidates)<180:candidates[u]=dict(title=t[:210],source=where,date=when)
    if name=='Solid_Power':
        for slug in ('Solid-Power-Reports-Third-Quarter-2026-Results','Solid-Power-Announces-Significant-Advancement-in-Commercial-Pathway-Commissioning-MOBIUS-Continuous-Electrolyte-Manufacturing-Line'):
            offer('https://www.solidpowerbattery.com/investor-relations/investor-news/news-details/2026/'+slug+'/default.aspx',slug,seeds[1])
    for u in queue:
        try:
            raw=client.get(u)
            if b'<rss' in raw[:500] or b'<feed' in raw[:500]:
                for link,r in collect.feed(u,raw)['links'].items():offer(canonical(u,link),r['title'],u,r['date'])
                checked.append(u);continue
            soup=inspect_html(raw)
            for feed in soup.select('link[type*="rss"],link[type*="atom"]'):
                link=canonical(u,feed.get('href',''))
                if link and urlsplit(link).netloc in allowed and link not in queue and len(queue)<len(seeds)+3:queue.append(link)
            links=[(canonical(u,a['href']),text(a)[:250]) for a in soup.select('a[href]') if not a['href'].startswith(('#','javascript:'))]
            if special and 'cninfo.com.cn' in u:
                if name[:2] not in text(soup):raise ValueError('issuer_not_verified')
                links=[(x,t) for x,t in links if name[:2] in t and 'static.cninfo.com.cn/finalpage/' in x]
            if len(links)<3 and 'cninfo.com.cn' not in u or special and 'cninfo.com.cn' not in u and not any(pattern.search(x) for x,_ in links) or name=='Solid_Power' and 'investor-news' in u or us and not any(DETAIL.search(x) for x,_ in links):
                try:links+=list(v4.render(client,u).items())
                except Exception as e:issues.append([u,'render_'+reason(e)])
            if not links:raise ValueError('no_links')
            checked.append(u)
            for link,t in links:
                if not link:continue
                if not link.startswith('https://'):continue
                if special and pattern.search(link) or DETAIL.search(link) or TOP.search(link+' '+t):
                    offer(link,t,u,date(t))
                elif SECT.search(link+' '+t) and urlsplit(link).netloc in allowed and link not in queue and len(queue)<len(seeds)+(4 if us else 3 if special else 1):
                    queue.append(link)
        except Exception as e:issues.append([u,reason(e)])
    live=len(candidates)
    cutoff=(dt.date.fromisoformat(DAY)-dt.timedelta(days=14)).isoformat()
    for u,x in old.items():
        if not x.get('last_success') and x.get('first','')>=cutoff and u not in candidates and len(candidates)<live+5:
            offer(u,x['title'],x['source'],x.get('date'))
    def rank(u):
        x=old.get(u,{})
        return (not bool(TOP.search(u+' '+candidates[u]['title'])),not bool(pattern and pattern.search(u)),bool(x),x.get('attempt',''),not bool(DETAIL.search(u)))
    budget=12 if us else 8 if special else 3
    for u in sorted(candidates,key=rank):
        x=candidates[u];before=old.get(u,{})
        rec=dict(before,**x,first=before.get('first',DAY))
        rec['event']='known' if before else 'candidate' if prev else 'baseline'
        rec['check']='pending'
        if budget:
            budget-=1;rec['attempt']=DAY
            try:
                raw=client.get(u)
                if raw.startswith(b'%PDF-'):
                    import pymupdf
                    doc=collect.pdf(raw)
                    with pymupdf.open(stream=raw,filetype='pdf') as pdf:
                        pages=[page.get_text() for page in (pdf[n] for n in range(min(len(pdf),40)))]
                    s=' '.join(pages)
                    doc['keyword_pages']=[i+1 for i,t in enumerate(pages) if TOP.search(t)]
                    rec['pdf']=doc
                    if len(s.strip())<30:raise ValueError('pdf_ocr_review')
                else:
                    h=inspect_html(raw)
                    for n in h.select('script,style,nav,header,footer,aside'):n.decompose()
                    b=h.select_one('article,[itemprop=articleBody],.field--name-body,.module-body,.entry-content') or h.select_one('main') or h.body
                    s=text(b)
                    if re.search('Information Request Form',text(h.title),re.I):raise ValueError('not_article')
                    title=text(h.select_one('h1')) or text(h.title)
                    rec['heading']=text(h.select_one('h2,.field--name-field-nir-news-title'))[:200] if title in ('News & Events','Release Details') else title[:200]
                    d=h.select_one(META+',time,.date,.news-date')
                    rec['published']=date(d.get('content') or d.get('datetime') or text(d)) if d else None
                    if len(s)<70:
                        img=b and b.select_one('img[src]')
                        if not img:raise ValueError('short_body')
                        rec['image'],s=v4.image(client,u,img['src'])
                        rec['ocr_review']=True
                    for a in b.select('a[href]'):
                        link=canonical(u,a['href'])
                        if link and ('.pdf' in link.lower() or '/static-files/' in link):offer(link,text(a),u)
                    s=title+' '+s
                data=extract(s)
                if before.get('digest') and before['digest']!=data['digest']:rec['event']='changed'
                elif before and not before.get('digest'):rec['event']='backfill'
                diff=v4.delta(before,data)
                if diff:rec.update(delta=diff,delta_day=DAY)
                rec.update(data,last_success=DAY,check='parsed')
            except Exception as e:rec['check']=reason(e)
        old[u]=rec;done.append(dict(url=u,**rec))
    for u,x in candidates.items():
        if u not in old:
            old[u]=dict(x,first=DAY,check='pending',event='attachment')
            done.append(dict(url=u,**old[u]))
    counts=collections.Counter(r['check'] for r in done)
    ok=counts['parsed']>0
    yesterday=(dt.date.fromisoformat(DAY)-dt.timedelta(days=1)).isoformat()
    gap=0 if ok else prev.get('gap',0)+1 if prev.get('day')==yesterday else max(1,prev.get('gap',0)) if prev.get('day')==DAY else 1
    health=dict(day=DAY,gap=gap,last=DAY if ok else prev.get('last'))
    scan.write(file,dict(health,seen=old))
    summary=dict(name=name,group=group,priority='US' if us else 'focus' if special else 'standard',topic_pages=sum(x['check']=='parsed' and bool(x.get('topic')) for x in done),sections=len(checked),candidates=live,parsed=counts['parsed'],issues=issues,checks=dict(counts),**health)
    scan.write(BASE/(name+'.json'),dict(summary,entries=queue,checked=checked,external=external,items=done))
    return summary

def safe(row):
    try:return one(row)
    except Exception as e:return dict(name=row[0],group=row[1],error=reason(e),parsed=0)

def main():
    collect.scan.KEY=TOP
    with cf.ThreadPoolExecutor(8) as pool:rows=list(pool.map(safe,sorted(sources(),key=lambda r:0 if r[1]=="US" else 1 if r[0] in PRIORITY else 2)))
    dup=collections.defaultdict(list)
    lines=['# 全固态电池采集检查 '+DAY,'','候选入口须核对归属。解析条数含历史和无关页面，不能作为新增新闻数。连续缺口从首轮开始累计。','','|主体|优先级|可读栏目|候选|已解析|关键词命中|连续缺口天数|栏目异常数|','|---|---|---:|---:|---:|---:|---:|---:|']
    for r in rows:
        name=r['name']
        if r.get('error'):lines.append('|'+name+'|运行异常|—|—|—|—|—|—|');continue
        lines.append(f"|[{name}]({name}.json)|{r['priority']}|{r['sections']}|{r['candidates']}|{r['parsed']}|{r['topic_pages']}|{r['gap']}|{len(r['issues'])}|")
        for x in scan.read(BASE/(name+'.json'),{})['items']:
            if x['check']=='parsed':dup[x['digest']].append([name,x['url']])
    scan.write(BASE/'index.json',dict(day=DAY,sources=rows,duplicates=[v for v in dup.values() if len(v)>1]))
    (BASE/'health.md').write_text('\n'.join(lines)+'\n')
    import review_queue
    review_queue.publish(BASE, DAY, rows, False)
    print('Sources',len(rows),'with parsed details',sum(bool(r['parsed']) for r in rows))
if __name__=='__main__':main()
