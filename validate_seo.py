import json, re, sys, os
from pathlib import Path
root=Path('.')
pages=json.loads((root/'seo-content.json').read_text('utf-8'))
errors=[]
for field in ('slug','title','description','url'):
    vals=[p[field] for p in pages]
    if len(vals)!=len(set(vals)): errors.append(f'Duplicate {field}')
for p in pages:
    f=root/p.get('file',p['slug'].replace('/','-')+'.html')
    if not f.is_file(): errors.append(f'Missing flat page file: {f.name}'); continue
    h=f.read_text('utf-8')
    for token in ('<title>','name="description"','rel="canonical"','application/ld+json','<h1>'):
        if token not in h: errors.append(f'{f.name}: missing {token}')
    if p['url'] not in h: errors.append(f'{f.name}: canonical/url missing')
    if not p['tags'] or len(set(p['tags']))!=len(p['tags']): errors.append(f'{f.name}: missing/duplicate hashtags')
    if len(p['title'])>60: errors.append(f'{f["name"]}: title > 60 chars')
    if len(p['description'])>160: errors.append(f'{f.name}: description > 160 chars')
    for href in re.findall(r'''href=["']([^"']+)''', h):
        if href.startswith('./') and not href.startswith('./#'):
            target=root/href[2:].split('#')[0].split('?')[0]
            if target and not target.exists(): errors.append(f'{f.name}: broken link {href}')
sitemap=(root/'sitemap.xml').read_text('utf-8')
for p in pages:
    present=p['url'] in sitemap
    if present != bool(p.get('indexable',True)):
        errors.append(f'{p["file"]}: sitemap/indexable mismatch')
if any(p.is_dir() for p in root.iterdir()): errors.append('Repository contains subdirectories; expected flat root only')
if errors:
    print('\n'.join(errors)); sys.exit(1)
print(f'SEO OK: {len(pages)} unique flat pages; {sum(bool(p.get("indexable",True)) for p in pages)} indexable; {sum(not p.get("indexable",True) for p in pages)} noindex pending fuller lessons; no subdirectories.')
