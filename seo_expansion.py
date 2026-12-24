"""Generate crawlable, one-topic-per-URL static learning pages for GitHub Pages."""
from __future__ import annotations
import json, re, unicodedata, html, shutil, os
from pathlib import Path
import curriculum

ROOT=Path('.')
BASE=os.environ.get('SITE_URL', 'https://tienganhgiaotiephangngay.pages.dev').rstrip('/')
BRAND='Tiếng Anh Giao Tiếp Hàng Ngày'

# Read the existing learning bank without executing browser JavaScript.
raw=(ROOT/'learning-data.js').read_text('utf-8')
m=re.search(r'window\.LEARNING_DATA\s*=\s*(.*);\s*$',raw,re.S)
LEARNING=json.loads(m.group(1)) if m else {'levels':{}}

def esc(x): return html.escape(str(x), quote=True)
def slugify(s):
    s=unicodedata.normalize('NFD',s)
    s=''.join(ch for ch in s if unicodedata.category(ch)!='Mn')
    s=s.replace('đ','d').replace('Đ','D').lower()
    s=re.sub(r'[^a-z0-9]+','-',s).strip('-')
    return s

def tags_for(kind, slug):
    base={'tu-vung':'tuvungtienganh','ngu-phap':'nguphaptienganh','phat-am':'phatamtienganh','nghe':'luyenghengoaingu','noi':'luyenn tiengnoi'.replace(' ',''),'doc':'luyendoc','viet':'luyenviet','tinh-huong':'tienganhgiaotiep','hoi-thoai':'hoithoa tienganh'.replace(' ','')}.get(kind,'hoctienganh')
    return ['#'+slug.replace('-',''), '#'+base, '#tienganhgiaotiephangngay']

def topic_vocab_matches(topic):
    found=[]
    for level,data in LEARNING.get('levels',{}).items():
        for row in data.get('vocabulary',[]):
            if row.get('topic','').casefold()==topic.casefold():
                found.append((level,row))
    return found

def dialogue_matches(topic):
    found=[]
    for level,data in LEARNING.get('levels',{}).items():
        for row in data.get('dialogues',[]):
            if row.get('topic','').casefold()==topic.casefold(): found.append((level,row))
    return found

pages=[]
def seo_desc(value, limit=158):
    value=re.sub(r'\s+',' ',str(value)).strip()
    if len(value)<=limit: return value
    return value[:limit-1].rsplit(' ',1)[0].rstrip(' ,;:.')+'…'

def add_page(path,kind,title,description,summary,body,extra_tags=None,indexable=True):
    description=seo_desc(description)
    path=path.strip('/')
    flat_slug=path.replace('/', '-')
    url=f'{BASE}/{flat_slug}.html'
    tags=['#'+slugify(title).replace('-',''), '#'+kind.replace('-',''), '#tienganhgiaotiephangngay']
    if extra_tags: tags=tags[:1]+['#'+slugify(x).replace('-','') for x in extra_tags[:1]]+tags[1:]
    tags=list(dict.fromkeys(tags))
    page={'slug':path,'file':flat_slug+'.html','kind':kind,'title':title,'description':description,'summary':summary,'url':url,'tags':tags,'indexable':bool(indexable),'body_text':re.sub('<[^>]+>',' ',body)}
    pages.append(page)
    out=render_page(page,body)
    dest=ROOT/(flat_slug+'.html'); dest.write_text(out,'utf-8')
    return page

def render_page(p,body):
    url=p['url']; title=p['title']; desc=p['description']
    crumbs=p['slug'].split('/')
    breadcrumb=[{'@type':'ListItem','position':1,'name':'Trang chủ','item':BASE+'/'}]
    acc=[]
    for i,part in enumerate(crumbs):
        acc.append(part); label=part.replace('-',' ').title()
        breadcrumb.append({'@type':'ListItem','position':i+2,'name':label,'item':BASE+'/'+('-'.join(acc))+'.html'})
    schema={'@context':'https://schema.org','@graph':[
      {'@type':'WebPage','@id':url+'#page','url':url,'name':title,'description':desc,'inLanguage':'vi','isPartOf':{'@type':'WebSite','url':BASE+'/','name':BRAND}},
      {'@type':'LearningResource','name':title,'description':desc,'url':url,'inLanguage':'vi','learningResourceType':'lesson','educationalUse':'self-study','isAccessibleForFree':True},
      {'@type':'BreadcrumbList','itemListElement':breadcrumb}
    ]}
    nav='''<a href="./index.html">Trang chủ</a><a href="./tu-vung.html">Từ vựng</a><a href="./ngu-phap.html">Ngữ pháp</a><a href="./phat-am.html">Phát âm</a><a href="./nghe.html">Nghe</a><a href="./noi.html">Nói</a><a href="./doc.html">Đọc</a><a href="./viet.html">Viết</a><a href="./tinh-huong.html">Tình huống</a><a href="./hoi-thoai.html">Hội thoại</a>'''
    return f'''<!doctype html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title[:58])}</title><meta name="description" content="{esc(desc)}"><meta name="robots" content="{"index,follow,max-image-preview:large" if p.get("indexable", True) else "noindex,follow"}">
<link rel="canonical" href="{esc(url)}"><link rel="alternate" hreflang="vi-VN" href="{esc(url)}">
<meta property="og:type" content="article"><meta property="og:locale" content="vi_VN"><meta property="og:site_name" content="{esc(BRAND)}"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{esc(url)}"><meta property="og:image" content="{BASE}/og.png">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{esc(title)}"><meta name="twitter:description" content="{esc(desc)}"><meta name="twitter:image" content="{BASE}/og.png">
<script type="application/ld+json">{json.dumps(schema,ensure_ascii=False).replace('<','\\u003c')}</script>
<link rel="stylesheet" href="./style.css"><style>
body{{margin:0;color:#17323a;font:17px/1.75 system-ui,sans-serif}}header,footer{{background:#0b5563;color:white;padding:16px max(16px,calc((100% - 1120px)/2))}}header a,footer a{{color:white}}nav{{display:flex;flex-wrap:wrap;gap:8px 18px}}main{{max-width:1000px;margin:auto;padding:28px 18px}}h1{{font-size:clamp(2rem,5vw,3rem);line-height:1.2}}h2{{margin-top:2rem}}.meta{{color:#53666b;font-size:.92rem}}.lesson-box{{background:#f2f8f8;border-radius:16px;padding:18px;margin:18px 0}}.tags a{{display:inline-block;margin:4px;padding:4px 10px;border-radius:20px;background:#edf4f4;color:#0b5563;text-decoration:none}}.word-list{{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:12px}}.word{{border:1px solid #d8e3e5;border-radius:12px;padding:12px}}.dialogue{{border-left:4px solid #ffd23f;padding:8px 14px;margin:12px 0;background:#fafafa}}a{{color:#075d70}}.crumb{{font-size:.9rem;margin-bottom:18px}}
</style></head><body><header><nav aria-label="Điều hướng chính">{nav}</nav></header><main><div class="crumb"><a href="./index.html">Trang chủ</a> / {esc(p['kind'].replace('-',' ').title())}</div>
<h1>{esc(title)}</h1><p class="meta">{esc(desc)}</p><p>{esc(p['summary'])}</p>{body}
<div class="lesson-box"><h2>Cách tự học mục này</h2><ol><li>Đọc mục tiêu và ví dụ, ghi lại từ/cấu trúc chưa biết.</li><li>Đọc thành tiếng hoặc tự trả lời mà không nhìn mẫu.</li><li>Ôn lại sau 1 ngày và 1 tuần; tự ghi âm/viết để theo dõi tiến bộ.</li></ol><p>Nội dung trang là tài liệu tự học miễn phí. Với các mục được ghi là bản đồ chương trình, người học nên xem đây là mục tiêu học tập, không phải chứng nhận năng lực.</p></div>
<h2>Hashtags chủ đề</h2><p class="tags">{' '.join(f'<span>{esc(t)}</span>' for t in p['tags'])}</p>
<p><a href="./kham-pha.html">Xem toàn bộ danh mục bài học</a> · <a href="./index.html">Quay lại khu học tập tương tác</a></p></main><footer><p><strong>{esc(BRAND)}</strong> · Học miễn phí mỗi ngày.</p><p><a href="./gioi-thieu.html">Giới thiệu</a> · <a href="./lien-he.html">Liên hệ</a></p></footer></body></html>'''

# Category landing pages.
collections={
 'tu-vung':('Từ vựng tiếng Anh theo 40 chủ đề','Học từ vựng tiếng Anh giao tiếp theo 40 chủ đề từ cơ bản đến nâng cao, có nghĩa tiếng Việt, IPA và ví dụ để ôn tập theo ngữ cảnh.','Chọn một chủ đề từ vựng phù hợp với mục tiêu giao tiếp của bạn.'),
 'ngu-phap':('Ngữ pháp tiếng Anh từ cơ bản đến nâng cao','Hệ thống 24 chủ điểm ngữ pháp tiếng Anh từ cấu trúc câu đến mệnh đề nâng cao, kèm giải thích ngắn và ví dụ thực tế.','Lộ trình ngữ pháp tham khảo từ nền tảng đến nâng cao.'),
 'phat-am':('Phát âm tiếng Anh và IPA','Luyện bảng chữ cái, nguyên âm, phụ âm, âm cuối, trọng âm, nối âm và ngữ điệu để nói tiếng Anh rõ ràng, dễ hiểu.','Danh mục phát âm và IPA giúp người học xây nền tảng phát âm.'),
 'nghe':('Luyện nghe tiếng Anh theo 30 đơn vị','Lộ trình luyện nghe tiếng Anh từ nhận diện âm, thông tin cá nhân đến hội thoại, cuộc họp, tin tức và suy luận.','Chọn bài nghe theo kỹ năng và mức độ khó.'),
 'noi':('Luyện nói tiếng Anh giao tiếp theo 30 đơn vị','Thực hành nói tiếng Anh từ chào hỏi, giới thiệu bản thân đến thảo luận, phỏng vấn, thuyết trình và phản biện.','Chọn bài luyện nói để tăng phản xạ và độ trôi chảy.'),
 'doc':('Luyện đọc tiếng Anh theo 30 đơn vị','Rèn kỹ năng đọc biển báo, tin nhắn, email, bài báo, báo cáo, văn bản học thuật và đọc hiểu phản biện.','Chọn bài đọc phù hợp với mục tiêu học tập.'),
 'viet':('Luyện viết tiếng Anh theo 30 đơn vị','Học viết từ câu đơn, đoạn văn, tin nhắn, email đến báo cáo, CV, đề xuất và bài luận tiếng Anh.','Chọn bài luyện viết và tự rà soát theo mục tiêu.'),
 'tinh-huong':('40 tình huống tiếng Anh giao tiếp thực tế','Học tiếng Anh giao tiếp qua 40 tình huống như nhà hàng, mua sắm, hỏi đường, công việc, du lịch và dịch vụ.','Mỗi tình huống giúp bạn chuẩn bị cách mở đầu, trao đổi và kết thúc hội thoại.'),
 'hoi-thoai':('Hội thoại tiếng Anh theo chủ đề và cấp độ','Luyện hội thoại tiếng Anh theo chủ đề thực tế và ba nhóm trình độ A1–A2, B1–B2, C1–C2.','Đọc vai, nghe mẫu bằng giọng đọc thiết bị và thay thông tin để luyện phản xạ.')
}

# Build topic/unit pages.
for name,desc in curriculum.VOCAB:
    slug=slugify(name); matches=topic_vocab_matches(name)
    body='<h2>Nội dung cần nắm</h2><p>'+esc(desc)+'</p>'
    if matches:
        body+='<h2>Một số mục từ trong ngân hàng hiện có</h2><div class="word-list">'
        seen=set()
        for level,row in matches:
            w=row.get('word','')
            if w.lower() in seen: continue
            seen.add(w.lower())
            body+=f'<article class="word"><strong>{esc(w)}</strong> <span>{esc(row.get("ipa",""))}</span><p>{esc(row.get("meaning",""))}</p><p><em>{esc(row.get("example",""))}</em><br>{esc(row.get("exampleVi",""))}</p><small>Cấp độ: {esc(level)}</small></article>'
            if len(seen)>=12: break
        body+='</div>'
    else:
        body+='<div class="lesson-box"><b>Gợi ý biên soạn:</b> Mở rộng chủ đề bằng danh sách từ gốc, IPA đã kiểm tra, nghĩa tiếng Việt, kết hợp từ, câu ví dụ tự nhiên và bài tập ôn tập.</div>'
    body+='<h2>Gợi ý luyện tập</h2><p>Chọn 5–10 từ liên quan, đặt câu về bản thân hoặc môi trường làm việc, sau đó đọc thành tiếng và tự kiểm tra nghĩa trong ngữ cảnh.</p>'
    title=f'Từ vựng tiếng Anh: {name}'
    description=f'Học từ vựng tiếng Anh chủ đề {name.lower()}: {desc[:90]} Ôn nghĩa, ví dụ và cách dùng trong giao tiếp.'
    add_page(f'tu-vung/{slug}','tu-vung',title,description,desc,body,indexable=bool(matches))

for name,desc,example in curriculum.GRAMMAR:
    slug=slugify(name); body=f'<h2>Giải thích trọng tâm</h2><p>{esc(desc)}</p><h2>Ví dụ tiếng Anh</h2><div class="lesson-box"><p><strong>{esc(example)}</strong></p></div><h2>Bài tập tự luyện</h2><ol><li>Gạch chân thành phần ngữ pháp đang học trong ví dụ.</li><li>Viết 3 câu mới về bản thân hoặc công việc.</li><li>Viết lại một câu ở dạng phủ định hoặc câu hỏi nếu phù hợp.</li></ol>'
    title=f'Ngữ pháp tiếng Anh: {name}'
    description=f'Học {name.lower()} trong ngữ pháp tiếng Anh. {desc} Xem ví dụ và cách tự luyện để dùng đúng trong giao tiếp.'
    add_page(f'ngu-phap/{slug}','ngu-phap',title,description,desc,body)

for name,desc,example in curriculum.PRON:
    slug=slugify(name); body=f'<h2>Mục tiêu phát âm</h2><p>{esc(desc)}</p><h2>Ví dụ luyện tập</h2><div class="lesson-box"><p><strong>{esc(example)}</strong></p></div><h2>Quy trình luyện</h2><ol><li>Nghe mẫu phát âm đáng tin cậy từ từ điển có âm thanh.</li><li>Đọc chậm, chú ý khẩu hình và vị trí lưỡi.</li><li>Ghi âm, nghe lại và so sánh độ rõ; không cố bắt chước accent bằng mọi giá.</li></ol>'
    title=f'Phát âm tiếng Anh: {name}'
    description=f'Luyện phát âm tiếng Anh: {name.lower()}. {desc} Có ví dụ và quy trình tự luyện để nói rõ, dễ hiểu hơn.'
    add_page(f'phat-am/{slug}','phat-am',title,description,desc,body)

for key,(label,units) in curriculum.SKILLS.items():
    root={'listening':'nghe','speaking':'noi','reading':'doc','writing':'viet'}[key]
    for name,desc in units:
        slug=slugify(name); body=f'<h2>Mục tiêu bài học</h2><p>{esc(desc)}</p><h2>Thực hành theo 3 bước</h2><ol><li>Chuẩn bị 5 từ khóa liên quan đến chủ đề <b>{esc(name.lower())}</b>.</li><li>Thực hiện nhiệm vụ: {esc(desc)}</li><li>Tự đánh giá: bạn đã hoàn thành đúng mục tiêu, dùng từ phù hợp và diễn đạt rõ ràng chưa?</li></ol>'
        title=f'{label} tiếng Anh: {name}'
        description=f'Luyện kỹ năng {label.lower()} tiếng Anh với chủ đề {name.lower()}. {desc} Có mục tiêu và hướng dẫn tự thực hành.'
        add_page(f'{root}/{slug}','ky-nang-'+root,title,description,desc,body, [label], indexable=False)

for name in curriculum.SCENARIOS:
    slug=slugify(name); matched=[]
    # Match loosely by important tokens; fallback to any related conversation topics.
    tokens=[t for t in slug.split('-') if len(t)>2]
    for topic in sorted({d.get('topic','') for lv in LEARNING.get('levels',{}).values() for d in lv.get('dialogues',[])}):
        ts=slugify(topic)
        if any(t in ts or ts in slug for t in tokens): matched.append(topic)
    body=f'<h2>Mục tiêu giao tiếp</h2><p>Thực hành tình huống <b>{esc(name.lower())}</b>: xác định vai trò, mục đích nói, thông tin cần trao đổi và cách kết thúc lịch sự.</p><h2>Cụm câu nên chuẩn bị</h2><ul><li>Mở đầu: chào hỏi hoặc nêu lý do bắt chuyện.</li><li>Trao đổi: đặt câu hỏi rõ ràng, cung cấp thông tin cụ thể.</li><li>Làm rõ: nhờ nhắc lại, xác nhận thông tin hoặc hỏi thêm.</li><li>Kết thúc: cảm ơn và xác nhận bước tiếp theo.</li></ul>'
    if matched:
        for topic in matched[:2]:
            ds=dialogue_matches(topic)[:2]
            if ds:
                body+=f'<h2>Hội thoại liên quan: {esc(topic)}</h2>'
                for level,d in ds:
                    body+=f'<div class="dialogue"><b>{esc(d.get("title",topic))} · {esc(level)}</b>'
                    for line in d.get('lines',[]): body+=f'<p><strong>{esc(line.get("speaker","A"))}:</strong> {esc(line.get("text",""))}</p>'
                    body+='</div>'
    body+='<h2>Bài tập đóng vai</h2><p>Đổi vai A/B, thay tên người, địa điểm, thời gian hoặc con số; thực hành lại lần hai mà không nhìn toàn bộ lời thoại.</p>'
    title=f'Tiếng Anh giao tiếp: {name}'
    description=f'Học tiếng Anh giao tiếp trong tình huống {name.lower()}. Xem mục tiêu, mẫu trao đổi, hội thoại liên quan và bài tập đóng vai thực tế.'
    add_page(f'tinh-huong/{slug}','tinh-huong',title,description,f'Tình huống thực hành: {name}.',body,indexable=bool(matched))

# Separate conversation pages for every real topic in the dialogue bank.
all_topics=sorted({d.get('topic','') for lv in LEARNING.get('levels',{}).values() for d in lv.get('dialogues',[]) if d.get('topic')})
for topic in all_topics:
    slug=slugify(topic); body=f'<h2>Mục tiêu hội thoại</h2><p>Luyện nghe hiểu ý chính, nhận diện lượt lời và thay thông tin để có thể sử dụng chủ đề <b>{esc(topic.lower())}</b> trong giao tiếp.</p>'
    for level in ('beginner','intermediate','advanced'):
        ds=[d for d in LEARNING.get('levels',{}).get(level,{}).get('dialogues',[]) if d.get('topic','').casefold()==topic.casefold()][:2]
        for d in ds:
            body+=f'<h2>{esc(d.get("title",topic))} · {esc(LEARNING["levels"][level].get("label",level))}</h2><div class="dialogue">'
            for line in d.get('lines',[]): body+=f'<p><strong>{esc(line.get("speaker","A"))}:</strong> {esc(line.get("text",""))}</p>'
            body+=f'<p><b>Thử thách:</b> {esc(d.get("challenge","Thay thông tin và luyện lại."))}</p></div>'
    body+='<h2>Cách luyện hội thoại</h2><ol><li>Đọc và hiểu toàn bộ ý nghĩa.</li><li>Đọc theo vai A và B, chú ý nhịp và ngữ điệu.</li><li>Đổi ít nhất hai chi tiết và thực hành lại không nhìn mẫu.</li></ol>'
    title=f'Hội thoại tiếng Anh: {topic}'
    description=f'Luyện hội thoại tiếng Anh chủ đề {topic.lower()} theo các cấp độ. Đọc vai, thực hành mẫu câu, thay thông tin và tăng phản xạ giao tiếp.'
    add_page(f'hoi-thoai/{slug}','hoi-thoai',title,description,f'Hội thoại thực hành theo chủ đề {topic}.',body)

# Landing pages after detail URLs have been created.
for root,(title,desc,summary) in collections.items():
    sub=[p for p in pages if p['slug'].startswith(root+'/')]
    if root=='tinh-huong': sub=[p for p in pages if p['slug'].startswith('tinh-huong/')]
    body='<div class="word-list">'+''.join('<article class="word"><h2><a href="./'+esc(p["file"] )+'">'+esc(p["title"])+'</a></h2><p>'+esc(p["description"])+'</p><p class="tags">'+esc(' '.join(p["tags"]))+'</p></article>' for p in sub)+'</div>'
    add_page(root,'danh-muc',title,desc,summary,body)

# One directory page with crawlable links to every public learning URL.
body="""<p>Danh mục tập trung các đường dẫn học tập. Mỗi trang có tiêu đề, mô tả, nội dung và thẻ chủ đề riêng.</p><div class=\"lesson-box\"><label for=\"catalog-search\">Tìm bài học theo từ khóa</label><input id=\"catalog-search\" type=\"search\" placeholder=\"Ví dụ: câu điều kiện, hỏi đường, phát âm…\" style=\"width:100%;padding:12px;border:1px solid #b9cbd0;border-radius:8px;margin-top:8px\"><div id=\"catalog-results\" aria-live=\"polite\"></div></div><ul id=\"catalog-all-links\">"""
for p in pages:
    body+=f'<li><a href="./{esc(p["file"])}">{esc(p["title"])}</a> — {esc(p["description"])}</li>'
body+="""</ul><script>
const input=document.getElementById('catalog-search'),results=document.getElementById('catalog-results'),all=document.getElementById('catalog-all-links');
let catalog=[];
fetch('./seo-content.json').then(r=>r.json()).then(d=>catalog=d).catch(()=>{});
input.addEventListener('input',async()=>{
 const q=input.value.trim(); if(q.length<2){results.textContent='Nhập ít nhất 2 ký tự để tìm kiếm.';all.hidden=false;return;}
 all.hidden=true; let found=[];
 found=catalog.filter(p=>(p.title+' '+p.description+' '+p.summary).toLocaleLowerCase('vi').includes(q.toLocaleLowerCase('vi'))).slice(0,30);
 results.replaceChildren(); if(!found.length){results.textContent='Chưa tìm thấy bài phù hợp.';return;}
 const ul=document.createElement('ul');found.slice(0,30).forEach(p=>{const li=document.createElement('li'),a=document.createElement('a');a.href=p.file;a.textContent=p.title;li.append(a);const d=document.createElement('p');d.textContent=p.description;li.append(d);ul.append(li)});results.append(ul);
});
</script>"""
add_page('kham-pha','danh-muc','Danh mục bài học tiếng Anh giao tiếp','Khám phá toàn bộ trang học tiếng Anh giao tiếp theo chủ đề, ngữ pháp, phát âm, bốn kỹ năng và hội thoại.','Chọn trực tiếp từng đơn vị kiến thức trong hệ thống học tiếng Anh giao tiếp.',body)

# Static search data and SEO assets.
(ROOT/'seo-content.json').write_text(json.dumps(pages,ensure_ascii=False,separators=(',',':')),'utf-8')
# Merge all URLs into sitemap; preserve old static pages.
urls={p['url']:None for p in pages if p.get('indexable', True)}
for path in ['', 'tu-vung.html','ngu-phap.html','phat-am.html','nghe.html','noi.html','doc.html','viet.html','tinh-huong.html','hoi-thoai.html','kham-pha.html','gioi-thieu.html','khoa-hoc.html','bai-viet.html','lien-he.html','chao-hoi-lam-quen.html','tinh-huong-doi-thuong.html','chao-hoi-tieng-anh.html','hoi-duong-tieng-anh.html','mua-sam-tieng-anh.html']:
    urls[BASE+'/'+path]=None
sitemap='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{esc(u)}</loc></url>\n' for u in sorted(urls))+'</urlset>\n'
(ROOT/'sitemap.xml').write_text(sitemap,'utf-8')
# Extend the learning homepage with an explicit, crawlable HTML directory.
idx=ROOT/'index.html'
if idx.exists():
    text=idx.read_text('utf-8')
    marker='</main>'
    directory='''<section class="section" id="seo-directory"><h2>Khám phá bài học theo từng đường dẫn</h2><p>Mỗi chủ đề có trang riêng để bạn lưu lại, chia sẻ và học tiếp.</p><div class="curriculum-grid">'''
    for root,(title,desc,summary) in collections.items(): directory+=f'<article class="curriculum-card"><div><h3><a href="./{root}.html">{esc(title)}</a></h3><p>{esc(desc)}</p></div></article>'
    directory+='</div><p><a href="./kham-pha.html">Xem toàn bộ danh mục bài học →</a></p></section>'
    if 'id="seo-directory"' not in text and marker in text: text=text.replace(marker,directory+marker,1)
    idx.write_text(text,'utf-8')
# Ensure sitemap declaration in robots and keep existing verification token.
robots=ROOT/'robots.txt'; r=robots.read_text('utf-8') if robots.exists() else 'User-agent: *\nAllow: /\n'
if 'Sitemap:' not in r: r+='\nSitemap: '+BASE+'/sitemap.xml\n'
robots.write_text(r,'utf-8')
print(f'Generated {len(pages)} unique learning/category URLs; sitemap total {len(urls)} URLs.')
