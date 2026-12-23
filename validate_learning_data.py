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

# Quality gates for the interactive practice bank. Each mode draws from every vocabulary record.
MODES = {"flashcards", "listen", "guess", "missing", "cloze", "choice"}
assert len(MODES) == 6
for key, level in data["levels"].items():
    assert len(level["vocabulary"]) == 500
    words = [x["word"].strip().lower() for x in level["vocabulary"]]
    assert len(set(words)) == 500, (key, "duplicate activity prompts")
    assert all(x["ipa"].startswith("/") and x["ipa"].endswith("/") for x in level["vocabulary"])
    assert all(len(x["word"]) > 1 and len(x["meaning"]) > 0 for x in level["vocabulary"])
    assert not any("the the" in line["text"].lower() for d in level["dialogues"] for line in d["lines"])
    assert not any(re.search(r"\b[12] years of experience\b", line["text"]) for d in level["dialogues"] for line in d["lines"])
    print(f"OK activities {key}: {len(MODES)} modes × 500 source items = {len(MODES)*500} exercise records")
print("NOTE: automated checks verify structure, counts, formatting and selected error patterns; they do not certify CEFR alignment or replace expert linguistic review.")

# Report lexical uniqueness separately from the 500-row count. Context suffixes are not new headwords.
for key, level in data["levels"].items():
    roots = [re.sub(r" (in everyday conversation|at work|at home)$", "", x["word"]) for x in level["vocabulary"]]
    print(f"WARNING {key}: 500 vocabulary rows but only {len(set(roots))} distinct headwords after removing context suffixes")

# Check that the six interactive modes are wired into the app and all cloze items have a matching example token.
app_js = P("app.js").read_text("utf-8")
for mode in MODES:
    assert f"id:'{mode}'" in app_js, ("missing activity mode", mode)
for key, level in data["levels"].items():
    for item in level["vocabulary"]:
        target = re.sub(r" (in everyday conversation|at work|at home)$", "", item["word"])
        assert re.search(r"(?<!\\w)" + re.escape(target) + r"(?!\\w)", item["example"], re.I), (key, "cloze example missing target", target)
    print(f"OK {key}: all 500 cloze records contain the answer in their example sentence")
