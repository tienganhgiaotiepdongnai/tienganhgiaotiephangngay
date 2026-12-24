import json,hashlib,datetime,re,pathlib,html,os
import content
P=pathlib.Path
c=json.loads(P('site.json').read_text('utf-8'));S=c['site'];T=c['trang'];U=os.environ.get('SITE_URL', S['url']).rstrip('/')
e=lambda s:html.escape(s,quote=True)
url=lambda p:U+'/'+(p['slug']+'.html' if p['slug'] else '')
link=lambda p:f"<a href='./{p['slug']+'.html' if p['slug'] else ''}'>{e(p.get('menu') or p['h1'])}</a>"
for k in('slug','title','desc','h1'):
    v=[p[k] for p in T];assert len(v)==len(set(v)),'trùng '+k
bad=[f"{p['slug']}: title {len(p['title'])}, desc {len(p['desc'])}" for p in T if len(p['title'])>60 or not 120<=len(p['desc'])<=158]
assert not bad,bad
CSS=""":root{--m:#0b5563;--v:#ffd23f;--c:#17323a}*{box-sizing:border-box}body{margin:0;font:17px/1.7 'Be Vietnam Pro',system-ui,sans-serif;color:var(--c);background:#fff}
header,footer{background:var(--m);color:#fff;padding:16px max(16px,50% - 700px)}a{color:var(--m)}header a,footer a{color:#fff}nav{display:flex;flex-wrap:wrap;gap:4px 18px}
main{max-width:1448px;margin:auto;padding:24px 16px}h1{font-size:clamp(1.8rem,6vw,2.8rem);line-height:1.2}
.chat span{display:block;width:fit-content;background:var(--v);padding:10px 18px;border-radius:20px 20px 20px 2px;margin:8px 0}.chat span+span{margin-left:auto;background:var(--m);color:#fff;border-radius:20px 20px 2px 20px}.crumb,.tags{font-size:.85rem}"""
P('style.css').write_text(CSS+'\n'+'.center-info{display:flex;flex-wrap:wrap;gap:20px;align-items:flex-start;font-size:14px;line-height:1.7}.center-info>div{flex:1 1 280px;min-width:0}.center-info strong{font-size:17px}.center-info a{color:#fff;font-weight:700}.center-map iframe{display:block;width:100%;max-width:600px;height:auto;aspect-ratio:4/3}\n','utf-8')
old=json.loads(P('lastmod.json').read_text()) if P('lastmod.json').exists() else {}
new={};home=T[0];posts=[p for p in T if p.get('loai')=='bai']
by={p['slug']:p for p in T};kind=lambda k:[p for p in T if p.get('loai')==k]
items=lambda a:'<ul>'+''.join(f"<li>{link(x)}: {e(x['desc'])}</li>" for x in a)+'</ul>'
biz={"@type":"LocalBusiness","@id":U+"/#org","name":S['ten'],"url":U+"/","address":{"@type":"PostalAddress","streetAddress":S['duong'],"addressLocality":S['tp'],"addressCountry":"VN"},"areaServed":S['khuvuc']}
if S['dienthoai']:biz['telephone']=S['dienthoai']
nap=f"<strong>{e(S['ten'])}</strong><br>Địa chỉ: {e(S['duong'])}, TP {e(S['tp'])} (khu vực {e(S['khuvuc'])})"+(f"<br>Điện thoại: <a href='tel:{S['dienthoai'].replace(' ','')}'>{e(S['dienthoai'])}</a>" if S['dienthoai'] else '')
neo=''
FOOT='<div class="center-info"><div><strong>Trung Tâm Tiếng Anh Giao Tiếp Biên Hoà</strong><p>Địa chỉ: 19/6 Đường Thầy Trần, khu phố 6, phường Long Bình, tp Đồng Nai (ngay công viên 30/4 Hố Nai - hông giáo xứ Hà Nội)</p><p>Hotline: <a href="tel:0903774745">0903774745</a> Thầy Trần.</p></div><div class="center-map"><iframe title="Bản đồ Trung Tâm Tiếng Anh Giao Tiếp Biên Hoà" src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3916.94231795904!2d106.8939123!3d10.967726599999999!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x3174dd2769dbb169%3A0x6fadca216c6bc91a!2zVGnhur9uZyBBbmggR2lhbyBUaeG6v3AgQmnDqm4gSG_DoA!5e0!3m2!1svi!2s!4v1798011696626!5m2!1svi!2s" width="600" height="450" style="border:0;" allowfullscreen="" loading="lazy" referrerpolicy="strict-origin-when-cross-origin"></iframe></div></div>'
if c.get('neo_cu'):
    assert all(v.strip('/') in by for v in c['neo_cu'].values()),'neo_cu trỏ tới trang không có'
    neo='<script>(function(m){var t=m[location.hash];if(t)location.replace(t)})('+json.dumps(c['neo_cu']).replace('<','\\u003c')+')</script>'
def write(n,s):P(n).write_text(s,'utf-8')
for p in T:
    bai=p.get('loai')=='bai'
    trail=[home]+([T[3]] if p.get('loai') in('bai','chuyenmuc') else [])+([by[p['cm']]] if p.get('cm') else [])+([T[2]] if p.get('loai')=='khoahoc' else [])+([p] if p['slug'] else [])
    g=[biz,{"@type":"WebSite","@id":U+"/#web","url":U+"/","name":S['ten']},{"@type":"WebPage","url":url(p),"name":p['title'],"description":p['desc'],"inLanguage":"vi"},{"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":x.get('menu') or x['h1'],"item":url(x)} for i,x in enumerate(trail)]}]
    if bai:g.append({"@type":"Article","headline":p['h1'],"mainEntityOfPage":url(p),"publisher":{"@id":U+"/#org"}})
    body=re.sub(r"href=['\"]/(?!/)([^'\"]+)['\"]", lambda m: "href='./"+(m.group(1).removesuffix('.html')+'.html' if not m.group(1).endswith('.html') else m.group(1))+"'", p['body'])
    if p['slug']=='bai-viet':body+='<h2>Chuyên mục</h2>'+items(kind('chuyenmuc'))+'<h2>Bài viết</h2>'+items(posts)
    if p.get('loai')=='chuyenmuc':body+=items([x for x in posts if x['cm']==p['slug']])
    if p['slug']=='khoa-hoc' and kind('khoahoc'):body+=items(kind('khoahoc'))
    if p.get('loai')=='khoahoc':g.append({"@type":"Course","name":p['h1'],"description":p['desc'],"url":url(p),"provider":{"@id":U+"/#org"}})
    if p.get('faq'):
        body+='<h2>Câu hỏi thường gặp</h2>'+''.join(f"<details open><summary>{e(q)}</summary><p>{e(an)}</p></details>" for q,an in p['faq'])
        g.append({"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":an}} for q,an in p['faq']]})
    if p['slug']=='lien-he':body='<p>'+nap+'</p>'+body
    more=[x for x in (posts if bai else T[:4]+posts) if x is not p][:4]
    ld=json.dumps({"@context":"https://schema.org","@graph":g},ensure_ascii=False).replace('<','\\u003c')
    t,d=e(p['title']),e(p['desc'])
    out=f"""<!doctype html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t}</title><meta name="description" content="{d}"><meta name="keywords" content="{e(', '.join(p['kw']))}">
<link rel="canonical" href="{url(p)}"><meta property="og:type" content="{'article' if bai else 'website'}"><meta property="og:locale" content="vi_VN"><meta property="og:title" content="{t}"><meta property="og:description" content="{d}"><meta property="og:url" content="{url(p)}">
<meta property="og:image" content="{U}/og.png"><meta name="twitter:image" content="{U}/og.png"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{t}"><meta name="twitter:description" content="{d}">
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;700&display=swap" rel="stylesheet"><link rel="stylesheet" href="./style.css">
<script type="application/ld+json">{ld}</script>{neo if not p['slug'] else ''}</head><body>
<header><nav aria-label="Menu chính">{''.join(link(x) for x in T if x.get('menu'))}</nav></header><main>
<nav class="crumb" aria-label="Đường dẫn">{' / '.join(link(x) for x in trail)}</nav>
<h1>{e(p['h1'])}</h1>{body}
<h2>Khám phá thêm</h2><ul>{''.join('<li>'+link(x)+'</li>' for x in more)}</ul><p class="tags">{' '.join(p['tags'])}</p>
</main><footer>{FOOT}</footer></body></html>
"""
    name=(p['slug'] or 'index')+'.html';write(name,out)
    h=hashlib.sha256(out.encode()).hexdigest()[:16]
    new[p['slug']]=old[p['slug']] if old.get(p['slug'],[None])[0]==h else [h,datetime.date.today().isoformat()]
write('404.html','<!doctype html><html lang="vi"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Không tìm thấy trang</title><h1>Không tìm thấy trang</h1><p><a href="/">Về trang chủ</a></p></html>\n')
write('lastmod.json',json.dumps(new)+'\n')
write('sitemap.xml','<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f"<url><loc>{url(p)}</loc><lastmod>{new[p['slug']][1]}</lastmod></url>\n" for p in T)+'</urlset>\n')
write('robots.txt',f"User-agent: *\nAllow: /\nSitemap: {U}/sitemap.xml\n")
write('llms.txt',f"# {S['ten']}\n\n> {S['duong']}, TP {S['tp']}\n\n"+''.join(f"- [{p['h1']}]({url(p)}): {p['desc']}\n" for p in T))
ok={'/'+p['slug'] for p in T}|{'/style.css'}
broken=[(p['slug'],h) for p in T for h in re.findall(r"""href=["'](/[^"'#]*)""",P((p['slug'] or 'index')+'.html').read_text('utf-8')) if h not in ok]
assert not broken,broken
assert all(P((p['slug'] or 'index')+'.html').read_text('utf-8').count('<h1')==1 and p['kw'] and p['tags'] for p in T)
print('OK:',len(T),'trang, title/desc trùng 0, link nội bộ hỏng 0')

# Keep the interactive learning experience as the generated homepage.
if P('app-index.html').exists():
    P('index.html').write_text(P('app-index.html').read_text('utf-8'), 'utf-8')
