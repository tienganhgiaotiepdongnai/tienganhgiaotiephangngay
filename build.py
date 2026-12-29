"""Build toàn site. Sửa SEO trong seo.json rồi chạy: python build.py"""
import json,re,html,hashlib,datetime,subprocess,sys,pathlib
from bs4 import BeautifulSoup as B
P=pathlib.Path
def run(f): subprocess.run([sys.executable,f],check=True)
run('site_pages.py'); run('seo_expansion.py')
C=json.loads(P('seo.json').read_text('utf-8'));S=C['site'];U=S['url'].rstrip('/')
TABS=C['tabs'];e=lambda s:html.escape(str(s),quote=True)
def soup(s): return B(s,'html.parser')

# Nội dung do JS tạo: dựng sẵn từ dữ liệu
phr=re.findall(r"'([^'\n]+)':`([^`]+)`",P('extra.js').read_text('utf-8'))
PHR=''.join(f'<article><h3>{e(k)}</h3>'+''.join(f'<button type="button" class="phrase"><b>{e(a)}</b><span>{e(b)}</span></button>' for a,b in (r.split('|',1) for r in v.split(';') if '|' in r))+'</article>' for k,v in phr)

D=json.loads(re.search(r'LEARNING_DATA\s*=\s*(.*);\s*$',P('learning-data.js').read_text('utf-8'),re.S)[1])['levels']['beginner']
VOC=''.join(f'<article class="vocab-card"><div class="vocab-main"><div class="word-line"><h5>{e(x["word"])}</h5></div><p>{e(x.get("ipa",""))} · {e(x["meaning"])}</p><p>{e(x.get("example",""))}</p></div></article>' for x in D['vocabulary'][:12])
DIA=''.join(f'<article class="dialogue-card"><h5>{e(x["title"])}</h5>'+''.join(f'<p>{e(l["speaker"])}: {e(l["text"])}</p>' for l in x['lines'])+'</article>' for x in D['dialogues'][:8])
SKI='<div id="ssr-skills">'+''.join(f'<article><h4>{n}</h4>'+''.join('<p>'+e(' · '.join(str(v) for v in (x.values() if isinstance(x,dict) else [x])))+'</p>' for x in (D['skills'][k] if isinstance(D['skills'][k],list) else [D['skills'][k]]))+'</article>' for k,n in (('listening','Nghe'),('speaking','Nói'),('reading','Đọc'),('writing','Viết')))+'</div>'
ACT=''.join(f'<div class="activity-mode"><b>{e(a)}</b><p>{e(b)}</p></div>' for a,b in re.findall(r"title:'([^']+)',skill:'[^']+',desc:'([^']+)'",P('app.js').read_text('utf-8')))
APP=P('app-index.html').read_text('utf-8')
ANCHOR={'#learn':'hoc-tu-vung','#curriculum':'chuong-trinh-hoc','#lessons':'kho-bai-hoc','#phrases':'mau-cau','#practice':'luyen-tap','#guide':'lo-trinh'}
TABURL={t['tab']:t['slug'] for t in TABS if t['tab']}
MENU=[('./','Trang chủ')]+[('./'+t['slug'],t['menu']) for t in TABS]+[('./'+p['slug'],p['menu']) for p in C['trang'] if p.get('menu') and p['slug']]+[('./kham-pha','Tất cả bài')]
NAV=''.join(f'<a href="{h}">{e(n)}</a>' for h,n in MENU)

def app_page(t):
    d=soup(APP);main=d.main
    keep=t['section'] if t else None
    for el in list(main.find_all(recursive=False)):
        sid=el.get('id'); cls=el.get('class') or []
        if not t:
            if el.name=='section' and sid: el.decompose()
            continue
        if sid==keep: continue
        if keep in('learn','practice','lessons','phrases') and sid in('learn','phrases'):
            el['hidden']=''   # giữ khung rỗng để JS không lỗi
            for x in el.select('#vocabList,#dialogueList,#phraseList,.panel-intro,h2,h3,h4,p'): x.clear()
        else: el.decompose()
    if t:
        h=d.new_tag('h1',attrs={'class':'page-title'});h.string=t['h1'];main.insert(0,h)
        if t['tab']:
            for x in d.select('.tab-panel'):
                if x['id']!='panel-'+t['tab']:
                    x['hidden']=''
                    for y in x.select('#vocabList,#dialogueList'): y.clear()
                elif x.has_attr('hidden'): del x['hidden']
        if keep=='phrases' or keep=='practice':
            x=d.select_one('#phraseList')
            if x: x.clear();x.append(soup(PHR))
        for i,h_,tb in(('#vocabList',VOC,'vocabulary'),('#dialogueList',DIA,'dialogues'),('#skillContent',SKI,'skills'),('#activityModes',ACT,'activities')):
            x=d.select_one(i)
            if x and keep=='learn' and t['tab']==tb: x.clear();x.append(soup(h_))
        d.body['data-tab']=t['tab'] or 'vocabulary'
        for s in d.select('script[src]'):
            if keep not in('learn','phrases','practice','lessons'): s.decompose()
        if keep not in('learn','phrases','practice','lessons'):
            d.body.append(soup("<script>document.getElementById('mobileMenu').onclick=()=>document.querySelector('.main-nav').classList.toggle('open');document.getElementById('year').textContent=new Date().getFullYear()</script>"))
    else:
        for s in d.select('script[src]'): s.decompose()
        d.body.append(soup("<script>var m="+json.dumps({k:'./'+v for k,v in ANCHOR.items()})+";if(m[location.hash])location.replace(m[location.hash]);document.getElementById('mobileMenu').onclick=()=>document.querySelector('.main-nav').classList.toggle('open');document.getElementById('year').textContent=new Date().getFullYear()</script>"))
        main.append(soup('<section class="section"><h2>Chọn phần học</h2><div class="curriculum-grid">'+''.join(f'<article class="curriculum-card"><div><h3><a href="./{x["slug"]}">{e(x["menu"])}</a></h3><p>{e(x["desc"])}</p></div></article>' for x in TABS)+'</div></section>'))
    for x in d.select('.tab[data-tab]'):
        x.name='a';x['href']='./'+TABURL[x['data-tab']]
        x['class']=['tab']+(['active'] if t and x['data-tab']==t['tab'] else [])
    return str(d)

meta={p['slug']:p for p in C['trang']}
for t in TABS: meta[t['slug']]=t
for p in json.loads(P('seo-content.json').read_text('utf-8')):
    s=p['file'][:-5]
    meta.setdefault(s,{'title':p['title'],'desc':p['description'],'h1':p['title'],'tags':p['tags'],'kw':[p['title'].lower(),'tiếng anh giao tiếp biên hoà'],'noindex':not p.get('indexable',True)})
for k,v in C['override'].items(): meta[k].update(v)
P('index.html').write_text(app_page(None),'utf-8')
for t in TABS: P(t['slug']+'.html').write_text(app_page(t),'utf-8')

def fit(s,hi):
    s=' '.join(s.split())
    return s if len(s)<=hi else s[:hi-1].rsplit(' ',1)[0].rstrip(' ,;:.–-')+'…'
url=lambda s:U+'/'+s
NAME=S['ten'];ADDR=f"{S['duong']}, TP {S['tp']}";TEL=S['dienthoai']
NAP=f'<p class="nap"><strong>{e(NAME)}</strong> · {e(ADDR)} (khu vực {e(S["khuvuc"])}) · <a href="tel:{TEL.replace(" ","")}">{TEL}</a> Thầy Trần</p>'
org={"@type":["Organization","LocalBusiness"],"@id":U+"/#org","name":NAME,"url":U+"/","telephone":"+84"+TEL.replace(' ','')[1:],"image":U+"/og.png","address":{"@type":"PostalAddress","streetAddress":S['duong'],"addressLocality":S['tp'],"addressCountry":"VN"},"areaServed":S['khuvuc']}
old=json.loads(P('lastmod-all.json').read_text()) if P('lastmod-all.json').exists() else {}
new={};titles={};descs={};slugs=sorted(meta)
for s in slugs:
    m=meta[s];f=P((s or 'index')+'.html');d=soup(f.read_text('utf-8'))
    title=fit(m['title'],60)
    if title in titles: title=fit(m['title'],50)+f' ({len(titles)})'
    desc=m['desc']
    if len(desc)<120: desc+=' Học cùng Tiếng Anh Giao Tiếp Hàng Ngày, khu vực Biên Hoà.'
    desc=fit(desc,158)
    if desc in descs: desc=fit(title+'. '+desc,158)
    titles[title]=s;descs[desc]=s
    for x in d.head.select('title,meta[name=description],meta[name=keywords],meta[name=robots],meta[property^="og:"],meta[name^="twitter:"],link[rel=canonical],link[rel=alternate],script[type="application/ld+json"]'): x.decompose()
    crumbs=[('',"Trang chủ")]
    pre=next((r for r in('tu-vung','ngu-phap','phat-am','nghe','noi','doc','viet','tinh-huong','hoi-thoai') if s.startswith(r+'-') and r in meta),None)
    if m.get('cm'): pre=m['cm']
    if pre: crumbs.append((pre,meta[pre]['h1']))
    if s: crumbs.append((s,m['h1']))
    g=[org,{"@type":"WebSite","@id":U+"/#web","url":U+"/","name":NAME},{"@type":"WebPage","url":url(s),"name":title,"description":desc,"inLanguage":"vi"},{"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":url(k)} for i,(k,n) in enumerate(crumbs)]}]
    art=m.get('loai')=='bai' or pre
    if art: g.append({"@type":"Article","headline":m['h1'],"mainEntityOfPage":url(s),"publisher":{"@id":U+"/#org"}})
    if s=='khoa-hoc': g.append({"@type":"Course","name":m['h1'],"description":desc,"provider":{"@id":U+"/#org"}})
    if m.get('faq'): g.append({"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in m['faq']]})
    og=[('og:type','article' if art else 'website'),('og:locale','vi_VN'),('og:site_name',NAME),('og:title',title),('og:description',desc),('og:url',url(s)),('og:image',U+'/og.png')]
    tw=[('twitter:card','summary_large_image'),('twitter:title',title),('twitter:description',desc),('twitter:image',U+'/og.png')]
    ld=json.dumps({"@context":"https://schema.org","@graph":g},ensure_ascii=False).replace('<','\\u003c')
    d.head.append(soup(f'<title>{e(title)}</title><meta name="description" content="{e(desc)}"><meta name="keywords" content="{e(", ".join(m["kw"]))}"><link rel="canonical" href="{url(s)}">'+('<meta name="robots" content="noindex,follow">' if m.get('noindex') else '')+''.join(f'<meta property="{a}" content="{e(b)}">' for a,b in og)+''.join(f'<meta name="{a}" content="{e(b)}">' for a,b in tw)+f'<script type="application/ld+json">{ld}</script><style>a.tab{{text-decoration:none}}.page-title,.crumbs,.related,.nap{{max-width:1448px;margin:12px auto;padding:0 16px}}[hidden]{{display:none!important}}.main-nav{{flex-wrap:wrap}}</style>'))
    app=d.select_one('.main-nav')
    if app: app.clear();app.append(soup(NAV))
    else:
        h=d.body.find('header')
        if h: h.clear();h.append(soup('<nav aria-label="Menu chính">'+NAV+'</nav>'))
    main=d.main
    for x in d.select('.crumb,.crumbs,.related'): x.decompose()
    if s: main.insert(0,soup('<nav class="crumbs" aria-label="Đường dẫn">'+' / '.join(f'<a href="./{k}">{e(n)}</a>' for k,n in crumbs)+'</nav>'))
    sib=[k for k in slugs if pre and k.startswith(pre+'-') and k!=s and not meta[k].get('noindex')]
    if sib:
        i=sum(k<s for k in sib); rel=(sib[i:]+sib[:i])[:4]
        main.append(soup('<section class="related"><h2>Bài liên quan</h2><ul>'+''.join(f'<li><a href="./{k}">{e(meta[k]["h1"])}</a></li>' for k in rel)+'</ul></section>'))
    if not d.select_one('.tags'): main.append(soup('<p class="tags related">'+e(' '.join(m['tags']))+'</p>'))
    foot=d.body.find('footer')
    if not foot: foot=d.new_tag('footer');d.body.append(foot)
    for x in foot.select('.nap'): x.decompose()
    foot.append(soup(NAP))
    for a in d.select('a[href],area[href]'):
        h=a['href']
        if h in ANCHOR: h='./'+ANCHOR[h]
        h=re.sub(r'^\./index(\.html)?$','./',re.sub(r'^(\./[\w-]+)\.html(?=$|#)',r'\1',h))
        a['href']=h
    out=str(d).replace('0903774745 Thầy','0903 774 745 Thầy').replace('>0903774745<','>0903 774 745<').replace('Trung Tâm Tiếng Anh Giao Tiếp Biên Hoà',NAME)
    # liên kết do script tạo cũng dùng URL không đuôi
    out=out.replace('a.href=p.file;',"a.href=p.file.replace(/\\.html$/,'');")
    f.write_text(out,'utf-8')
    hv=hashlib.sha256(out.encode()).hexdigest()[:16]
    new[s]=old[s] if old.get(s,[''])[0]==hv else [hv,datetime.date.today().isoformat()]
P('lastmod-all.json').write_text(json.dumps(new)+'\n')
idx=[s for s in slugs if not meta[s].get('noindex')]
P('sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{url(s)}</loc><lastmod>{new[s][1]}</lastmod></url>\n' for s in idx)+'</urlset>\n')
P('llms.txt').write_text(f'# {NAME}\n\n> {ADDR}. Điện thoại {TEL}\n\n'+''.join(f'- [{meta[s]["h1"]}]({url(s)}): {meta[s]["desc"]}\n' for s in idx),'utf-8')
P('robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {U}/sitemap.xml\n')
P('_redirects').write_text('/index / 301\n/app-index / 301\n/app-index.html / 301\n')
P('_headers').write_text('/app-index*\n  X-Robots-Tag: noindex\n')
# Kiểm tra
bad=[];broken=[]
for s in slugs:
    d=soup(P((s or 'index')+'.html').read_text('utf-8'))
    if len(d.find_all('h1'))!=1: bad.append((s,'h1',len(d.find_all('h1'))))
    if not(meta[s]['kw'] and meta[s]['tags']): bad.append((s,'kw'))
    for a in d.select('[href],[src]'):
        h=a.get('href') or a.get('src')
        if h.startswith(('./','/')) and not h.startswith('//'):
            n=h.lstrip('./').split('#')[0].split('?')[0] or 'index'
            if not(P(n).is_file() or P(n+'.html').is_file()): broken.append((s,h))
short=sum(len(x)<120 for x in descs)
print(f'Trang: {len(slugs)} (index {len(idx)}) | title trùng: {len(slugs)-len(titles)} | desc trùng: {len(slugs)-len(descs)} | desc<120: {short} | link hỏng: {len(broken)} | lỗi H1/kw: {len(bad)}')
if broken or bad or short or len(titles)<len(slugs) or len(descs)<len(slugs): print(broken[:5],bad[:5]);sys.exit(1)
run('finalize.py')
