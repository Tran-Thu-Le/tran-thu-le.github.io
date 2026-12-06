"""Build docs/index.html from *.kg.md (uses `king parse`). Usage: python kgsrc/build.py"""
import json, subprocess, sys, tempfile, os, pathlib

HERE = pathlib.Path(__file__).parent
OUT = HERE.parent / "docs" / "index.html"
POSTS = ["set-theory.kg.md"]          # first = pinned at top of Home


def parse(name):
    tmp = tempfile.NamedTemporaryFile(suffix=".json", delete=False); tmp.close()
    r = subprocess.run(["king", "parse", "--strict", name, "-o", tmp.name], cwd=HERE, capture_output=True, text=True)
    if r.returncode:
        sys.exit(r.stdout + r.stderr)
    d = json.load(open(tmp.name, encoding="utf8")); os.unlink(tmp.name)
    return d


schema = parse("schema.kg.md")
topics = {n["id"]: n["label"] for n in schema["nodes"] if n.get("type") == "Topic"}
tagkeys = [n.get("label") for n in schema["nodes"] if str(n["id"]).startswith("tag-")]

posts = []
for f in POSTS:
    d = parse(f)
    nodes, secs = [], {}
    for n in d["nodes"]:
        if n["kind"] == "section":
            secs[n["id"]] = n
    for n in d["nodes"]:
        if n["kind"] != "node":
            continue
        a = n.get("attrs", {})
        bad = [t for t in a.get("topics", []) if t not in topics]
        if bad:
            sys.exit(f"{f}:{n['line']}: unknown topic {bad}; add it to schema.kg.md")
        sec = secs.get(n.get("parent"))
        nodes.append(dict(id=n["id"], label=n["label"], type=n["type"], attrs=a,
                          content=n.get("content", ""), section=sec["title"] if sec else "", sec=n.get("parent"), line=n["line"],
                          level=sec["level"] if sec else 1))
    sections = [dict(id=n["id"], title=n["title"], level=n["level"], parent=n.get("parent"), line=n["line"], content=n.get("content", ""))
                for n in d["nodes"] if n["kind"] == "section"]
    links = [dict(s=l["source"], t=l["target"], type=l["type"]) for l in d["links"] if l["type"] not in ("contains", "mention")]
    posts.append(dict(file=f, sections=sections, src=(HERE / f).read_text(encoding='utf8'), nodes=nodes, links=links))

data = dict(topics=topics, tagkeys=tagkeys, posts=posts)
html = (HERE / "template.html").read_text(encoding="utf8").replace("__DATA__", json.dumps(data, ensure_ascii=False))
import unicodedata; html = unicodedata.normalize("NFC", html)
OUT.write_text(html, encoding="utf8")
print("wrote", OUT, len(html), "bytes;", sum(len(p["nodes"]) for p in posts), "nodes")
