"""Bước cuối của build: gắn thanh tiêu đề + banner cho mọi trang, thêm hậu tố SEO vào URL."""
import json,re,pathlib
from bs4 import BeautifulSoup as B
P=pathlib.Path
S='-tieng-anh-giao-tiep-hang-ngay'
U=json.loads(P('seo.json').read_text('utf-8'))['site']['url'].rstrip('/')
skip=lambda f:f.name=='app-index.html' or f.name.startswith('google') or f.stem.endswith(S)
pages=[f for f in P('.').glob('*.html') if not skip(f)]
slugs={f.stem for f in pages if f.stem not in('index','404') and not f.stem.endswith(S)}

home=B(P('index.html').read_text('utf-8'),'html.parser')
parts=[home.select_one('header.site-header'),home.select_one('section.banner'),home.select_one('.banner-actions')]
assert all(parts),'Trang chủ thiếu thanh tiêu đề hoặc banner'
header,banner,actions=map(str,parts)

P('chrome.css').write_text("""/* Thanh tiêu đề và banner dùng chung (tạo bởi finalize.py) */
header.site-header{display:flex;flex-wrap:wrap;gap:8px 20px;align-items:center;justify-content:space-between;height:auto;margin:0;padding:12px max(16px,calc((100% - 1448px)/2));background:#fff;color:#123d56;border-bottom:1px solid #e1ebef;position:static;font-family:'Be Vietnam Pro',system-ui,sans-serif;line-height:1.4}
header.site-header a{text-decoration:none;color:#123d56}
.site-header .brand{display:flex;gap:11px;align-items:center}
.site-header .brand-mark{width:42px;height:42px;display:grid;place-items:center;background:linear-gradient(135deg,#176b87,#42b8c5);border-radius:13px;color:#fff;font-weight:800;font-size:17px}
.site-header .brand b{display:block;font-size:13px;letter-spacing:1.1px}
.site-header .brand small{display:block;font-size:9px;letter-spacing:1.1px;color:#637987}
.site-header .main-nav{display:flex!important;flex-direction:row;flex-wrap:wrap;gap:8px;position:static;padding:8px 0;margin:0;background:none;box-shadow:none}
.site-header .main-nav a{border:1px solid #c9d9e0;border-radius:8px;padding:7px 12px;background:#fff;font-size:14px;font-weight:600;white-space:nowrap}
.site-header .mobile-menu{display:none!important}
.site-banner{max-width:1448px;margin:14px auto;padding:0 16px}
.site-banner .banner{margin:0;border-radius:14px;overflow:hidden}
.site-banner .banner img{display:block;width:100%;height:auto}
.site-banner .banner-actions{display:flex;flex-wrap:wrap;gap:12px;justify-content:center;margin-top:14px}
.site-banner a.btn{display:inline-flex;gap:12px;padding:12px 19px;border-radius:10px;background:#f4c65c;color:#193b4c;font-weight:700;font-size:14px;text-decoration:none}
""",'utf-8')

for f in pages:
    raw=f.read_text('utf-8')
    if '<body' not in raw:   # trang tối giản như 404
        inner=raw[raw.index('<h1'):].replace('</html>','')
        raw=raw[:raw.index('<h1')].replace('<meta charset','<head><meta charset',1)+'</head><body><main style="text-align:center">'+inner+'</main></body></html>'
    d=B(raw,'html.parser');body=d.body
    for x in d.select('.site-banner,section.banner,.banner-actions'): x.decompose()
    new=B(header,'html.parser').header
    old=body.find('header',recursive=False)
    if old: old.replace_with(new)
    else: body.insert(0,new)
    new.insert_after(B(f'<div class="site-banner">{banner}{actions}</div>','html.parser'))
    for x in d.select('link[href$="chrome.css"]'): x.decompose()
    d.head.append(d.new_tag('link',rel='stylesheet',href='./chrome.css'))
    if f.name=='404.html' and not d.head.base: d.head.insert(0,d.new_tag('base',href='/'))
    f.write_text(str(d),'utf-8')

# Đổi URL: ./slug, ./slug.html, /slug, URL tuyệt đối -> slug + hậu tố
alt='|'.join(sorted(map(re.escape,slugs),key=len,reverse=True))
link=re.compile(r'''(%s/|\./|(?<=["'(])/|(?<=href=["']))(%s)(?:\.html)?(?=["'#?)<\s]|$)'''%(re.escape(U),alt),re.M)
def fix(s):
    s=link.sub(lambda m:m[1]+m[2]+S,s)
    s=re.sub(r'''(\./|%s/|(?<=href=["']))index\.html'''%re.escape(U),r'\1',s)
    s=re.sub(r'''href=(["'])\1''',r'href=\1./\1',s)
    # link do script tạo từ tên tệp
    return s.replace(r"p.file.replace(/\.html$/,'')",r"p.file.replace(/\.html$/,'"+S+"')")
for f in pages+[P('sitemap.xml'),P('llms.txt'),*P('.').glob('*.js')]:
    f.write_text(fix(f.read_text('utf-8')),'utf-8')
for s in slugs: P(s+'.html').replace(P(s+S+'.html'))
# Link cũ chuyển hướng 301 sang link mới
with P('_redirects').open('a',encoding='utf-8') as r:
    r.write(''.join(f'/{s} /{s}{S} 301\n' for s in sorted(slugs)))
print(f'Hoàn tất: {len(pages)} trang có banner, {len(slugs)} URL đã thêm hậu tố')
