#!/usr/bin/env python3
"""Check the generated nine-chapter publication, including semantic tables and routes."""
from html.parser import HTMLParser
from pathlib import Path
import re
from urllib.parse import urlsplit
ROOT=Path(__file__).resolve().parents[1]
BUILD=ROOT/"build"
ROUTES=["alopex-thread","alopex-foundations","alopex-partial-negative-result","activation-space-alopex","neural-manifold-alopex-v1","alopex-consequence-driven-dynamics","alopex-formation-of-computation","alopex-associative-interference","alopex-stability-adaptability","alopex-beyond","alopex-evidence"]
NEW=set(ROUTES)-{"alopex-partial-negative-result","activation-space-alopex","neural-manifold-alopex-v1"}
class Doc(HTMLParser):
    def __init__(self,s):
        super().__init__(); self.tags=[]; self.feed(s)
    def handle_starttag(self,t,a): self.tags.append((t,dict(a)))
for slug in ROUTES:
    p=BUILD/slug/"index.html"
    assert p.is_file(),f"Missing page: {p}"
    s=p.read_text()
    d=Doc(s)
    assert "{{asset " not in s and "{{& page_assets" not in s,slug
    links=[a.get("href","") for t,a in d.tags if t=="a"]
    if slug!="alopex-thread":
        assert "/pro-log/alopex-thread/" in links,slug
    else:
        missing=[r for r in ROUTES[1:] if "/pro-log/"+r+"/" not in links]
        assert not missing, (slug, missing, links)
    for href in links:
        path=urlsplit(href).path
        if path.startswith("/pro-log/") and path.strip("/").split("/")[-1] in ROUTES:
            assert (BUILD/path[len("/pro-log/"):].strip("/")/"index.html").is_file(),(slug,href)
    if slug in NEW or slug in {"activation-space-alopex","neural-manifold-alopex-v1"}:
        assert not re.search(r"(?m)^\s*\|[\s:|-]+\|\s*$",s),slug
        assert any(t=="table" for t,a in d.tags),slug
        assert any(t=="th" and a.get("scope")=="col" for t,a in d.tags),slug
        assert any("scientific-table-scroll" in a.get("class","") for t,a in d.tags),slug
    if slug in {"alopex-foundations","alopex-consequence-driven-dynamics","alopex-formation-of-computation","alopex-associative-interference","alopex-stability-adaptability"}:
        assert "katex" in s.lower(),f"{slug}: math assets missing"
    print("PASS",slug)
print("Nine-chapter generated HTML checks passed; browser reflow is separate.")

# New report figures: exact data values, source links, preserved route hierarchy.
import json
data=json.loads((ROOT/"docs/cnd-technical-figures-2026-12-15.json").read_text())
seen={}
class Figures(HTMLParser):
    def __init__(self,s):
        super().__init__(); self.current=None; self.figures={}; self.feed(s)
    def handle_starttag(self,t,a):
        a=dict(a)
        if t=="figure" and "data-cnd-figure" in a:
            self.current=a["data-cnd-figure"]; self.figures[self.current]=[]
        if self.current and "data-value" in a:
            self.figures[self.current].append(float(a["data-value"]))
    def handle_endtag(self,t):
        if t=="figure": self.current=None
for slug in ROUTES:
    d=Figures((BUILD/slug/"index.html").read_text())
    for k,v in d.figures.items():
        assert k not in seen,k
        seen[k]=v
assert set(seen)==set(data["figures"]), (set(seen),set(data["figures"]))
for k,f in data["figures"].items():
    expected=[r[1] for r in f["rows"]] if f["type"]=="bar" else [v for s in f["series"] for v in s["values"]]
    assert len(expected)==len(seen[k]) and all(abs(a-b)<1e-10 for a,b in zip(expected,seen[k])),k
print("PASS source-derived figure values:",len(seen))


# Report editorial contract: verify every display equation, not just KaTeX presence.
editorial=json.loads((ROOT/"docs/alopex-monograph-editorial-audit.json").read_text())
for slug,m in editorial["pages"].items():
    source=(ROOT/"pages"/(slug+".md")).read_text()
    built=(BUILD/slug/"index.html").read_text()
    assert not re.search(r"(?m)^\$$",source), (slug,"single-dollar display delimiter")
    blocks=re.findall(r"(?ms)^\$\$\s*\n(.*?)\n\$\$$",source)
    assert len(blocks)==m["equations"], (slug,"display count")
    if slug!="alopex-partial-negative-result":
        assert len(re.findall(r"\\\[",built))>=len(blocks),(slug,"generated display count")
        for b,f in zip(blocks,m.get("formulas",[])):
            tag=f["tag"]
            assert b.strip()==f["tex"],(slug,tag,"source equation changed")
            assert 'id="eq-'+tag.lower().replace(".","-")+'"' in built,(slug,tag)
            assert "Equation ("+tag+")" in built,(slug,tag)
    if m["abstract"]:
        assert "## Abstract" in source and 'id="abstract"' in built,slug
    if slug not in {"alopex-partial-negative-result","alopex-thread","alopex-evidence"}:
        assert source.index("## Abstract") < source.index("## Introduction") < source.index("## Discussion") < source.index("## Conclusion") < source.index("## Continue reading"),slug
    assert "*Technical update ·" not in source,slug
print("PASS report structure and display-equation counts")

for slug,m in editorial["pages"].items():
    if slug=="alopex-partial-negative-result": continue
    source=(ROOT/"pages"/(slug+".md")).read_text()
    inline=re.findall(r"(?<!\$)\$(?!\$)([^\n$]+?)\$(?!\$)",source)
    assert inline==m["inline_formulas"],(slug,"inline source changed")
    assert all("<" not in t and ">" not in t for t in inline),(slug,"unescaped angle in inline math")
print("PASS inline equation source audit")

for slug,m in editorial["pages"].items():
    if not m["equations"]: continue
    built=(BUILD/slug/"index.html").read_text()
    for asset in ["katex.min.css","katex.min.js","contrib/auto-render.min.js"]:
        assert "/assets/katex-0.16.10/"+asset in built,(slug,asset)
        assert (BUILD/"assets/katex-0.16.10"/asset).is_file(),asset
print("PASS same-origin pinned math assets")

# Text extractors include meter fallback children as well as the printed value.
family = (BUILD/"activation-space-alopex/index.html").read_text()
meters = re.findall(r"<meter\b([^>]*)>(.*?)</meter>\s*([\d.]+)%", family, re.S)
assert len(meters) == 9, "Missing cohort meters or numerical labels"
for attrs, fallback, label in meters:
    assert 'aria-hidden="true"' in attrs and not fallback.strip(), label
    assert f'value="{label}"' in attrs, label
switch = (BUILD/"alopex-stability-adaptability/index.html").read_text()
table = switch.split("<caption>Table VIII.3.", 1)[1].split("</table>", 1)[0]
assert re.findall(r'<th scope="row">([^<]+)</th>', table) == [
    "Inherited", "Reset", "Fresh sign", "Cross-objective"
]
assert "−0.001709" in table
print("PASS single cohort labels and all four VRA-16A arms")
