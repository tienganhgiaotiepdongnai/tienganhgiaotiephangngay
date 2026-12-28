import json, pathlib, re, collections
from curriculum import VOCAB, GRAMMAR, PRON, SKILLS, SCENARIOS
P = pathlib.Path
raw = P('learning-data.js').read_text('utf-8')
data = json.loads(raw.split('=', 1)[1].strip().rstrip(';'))
assert set(data['levels']) == {'beginner', 'intermediate', 'advanced'}
for key, level in data['levels'].items():
    vocab, dialogs = level['vocabulary'], level['dialogues']
    assert len(vocab) == 500, (key, 'vocabulary rows', len(vocab))
    assert len({x['word'].strip().lower() for x in vocab}) == 500, (key, 'duplicate prompts')
    assert all(all(x.get(k) for k in ('word','ipa','meaning','example','exampleVi','topic')) for x in vocab)
    assert len(dialogs) == 500 and len({x['id'] for x in dialogs}) == 500
    assert all(len(x['lines']) == 6 and all(y.get('text') for y in x['lines']) for x in dialogs)
    assert set(level['skills']) == {'listening','speaking','reading','writing'}
    assert all(x['ipa'].startswith('/') and x['ipa'].endswith('/') for x in vocab)
    print(f"OK {level['label']}: 500 bản ghi từ vựng, 500 hội thoại, đủ 4 kỹ năng")

assert len(VOCAB) == 40
assert len(GRAMMAR) == 24
assert len(PRON) == 22
assert all(len(units) == 30 for _, units in SKILLS.values())
assert len(SCENARIOS) == 40
print('OK curriculum map: 40 chủ đề từ vựng, 24 ngữ pháp, 22 phát âm, 4 × 30 kỹ năng, 40 tình huống')

for f in ['index.html','app-index.html','app.css','app.js','learning-data.js','sitemap.xml','robots.txt','curriculum.py']:
    assert P(f).is_file() and P(f).stat().st_size > (10 if f == 'robots.txt' else 100), f
home = P('index.html').read_text('utf-8')
app = P('hoc-tu-vung.html').read_text('utf-8')
for asset in ['./app.css','./app.js','./learning-data.js']:
    assert asset in app, asset
cur = P('chuong-trinh-hoc.html').read_text('utf-8')
assert 'id="curriculum"' in cur and 'Danh mục kiến thức cần học từ A1 đến C2' in cur
assert 'bản ghi từ vựng' in home.lower()

for page_file in P('.').glob('*.html'):
    page_html = page_file.read_text('utf-8')
    for href in re.findall(r'''href=["']([^"']+)["']''', page_html):
        if href.startswith(('#','https://','http://','mailto:','tel:')):
            continue
        target = href.split('#',1)[0]
        if target:
            if target.startswith('/'):
                resolved = P(target.lstrip('/'))
                if resolved.is_dir(): resolved = resolved/'index.html'
            else:
                resolved = page_file.parent/target
            assert resolved.exists() or P(str(resolved)+'.html').exists(), ('broken local link', page_file.name, href)
print('OK links: mọi liên kết nội bộ đều có tệp đích')

modes = {'flashcards','listen','guess','missing','cloze','choice'}
app_js = P('app.js').read_text('utf-8')
for mode in modes:
    assert f"id:'{mode}'" in app_js, ('missing activity mode', mode)
assert 'function dialoguePracticeTip' in app_js
print(f'OK activities: {len(modes)} chế độ × 500 bản ghi × 3 cấp độ = {len(modes)*500*3} lượt nguồn')

for key, level in data['levels'].items():
    roots = [re.sub(r' (in everyday conversation|at work|at home)$', '', x['word'].strip().lower()) for x in level['vocabulary']]
    counts = collections.Counter(x['text'] for d in level['dialogues'] for x in d['lines'])
    repeated = sum(n-1 for n in counts.values() if n > 1)
    print(f"AUDIT {key}: {len(set(roots))} từ gốc theo quy tắc hậu tố; {len(counts)} câu thoại khác nhau; {repeated} lượt lặp")
print('NOTE: automated validation does not certify naturalness, translation accuracy, IPA correctness, CEFR alignment or speaking/writing proficiency.')
