import json, pathlib, re, sys
P=pathlib.Path
raw=P("learning-data.js").read_text("utf-8")
data=json.loads(raw.split("=",1)[1].strip().rstrip(";"))
assert set(data["levels"]) == {"beginner","intermediate","advanced"}
for key, level in data["levels"].items():
    vocab=level["vocabulary"]; dialogs=level["dialogues"]
    assert len(vocab)==500, (key,"vocab",len(vocab))
    assert len({x["word"] for x in vocab})==500, (key,"duplicate vocabulary")
    assert all(all(x.get(k) for k in ("word","ipa","meaning","example","exampleVi","topic")) for x in vocab)
    assert len(dialogs)==500, (key,"dialogues",len(dialogs))
    assert len({x["id"] for x in dialogs})==500
    assert all(len(x["lines"])==6 and all(y.get("text") for y in x["lines"]) for x in dialogs)
    assert set(level["skills"])=={"listening","speaking","reading","writing"}
    print(f"{level['label']}: 500 mục từ vựng, 500 hội thoại, đủ 4 kỹ năng")
for f in ["index.html","app.css","app.js","learning-data.js","sitemap.xml","robots.txt"]:
    assert P(f).is_file() and P(f).stat().st_size>(20 if f=="robots.txt" else 100), f
html=P("index.html").read_text("utf-8")
for asset in ["./app.css","./app.js","./learning-data.js"]:
    assert asset in html, asset
print("OK: tài nguyên chính tồn tại và trang chủ nạp đủ ứng dụng.")

# Check every local href used by the home page points to a packaged file or an in-page anchor.
home=P("index.html").read_text("utf-8")
for href in re.findall(r'''href=["']([^"']+)["']''', home):
    if href.startswith(("#","https://","http://","mailto:","tel:")):
        continue
    target=href.split("#",1)[0]
    if target:
        assert (P(".")/target).exists(), ("broken homepage link",href)
print("OK: liên kết nội bộ trang chủ có đích đến.")

# Validate relative links on every generated HTML page.
for page_file in P(".").glob("*.html"):
    page_html=page_file.read_text("utf-8")
    for href in re.findall(r'''href=["']([^"']+)["']''', page_html):
        if href.startswith(("#","https://","http://","mailto:","tel:")):
            continue
        target=href.split("#",1)[0]
        if target and not (page_file.parent/target).exists():
            raise AssertionError(("broken local link",page_file.name,href))
print("OK: liên kết nội bộ trên các trang HTML đều có tệp đích.")
