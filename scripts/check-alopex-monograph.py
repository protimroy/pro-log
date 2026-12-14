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
