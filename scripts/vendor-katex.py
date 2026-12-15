#!/usr/bin/env python3
"""Vendor the exact KaTeX version emitted by pinned Goku into generated output.

Use npm's integrity-checked versioned package rather than a runtime CDN CSS
dependency. The historical reader's separate frozen KaTeX bundle is untouched.
"""
import hashlib
import json
from pathlib import Path
import re
import subprocess
import tarfile
import tempfile

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"build"
VERSION="0.16.10"
REMOTE="https://cdn.jsdelivr.net/npm/katex@"+VERSION+"/dist/"
DEST=OUT/"assets"/("katex-"+VERSION)
prefix=json.loads((ROOT/"publishing.json").read_text()).get("prefix","").rstrip("/")
LOCAL=prefix+"/assets/katex-"+VERSION+"/"
pages=[p for p in OUT.rglob("index.html") if REMOTE in p.read_text(encoding="utf-8")]
assert pages,"Expected pinned Goku KaTeX resources"
DEST.mkdir(parents=True,exist_ok=True)
required={"katex.min.css","katex.min.js","contrib/auto-render.min.js"}
with tempfile.TemporaryDirectory() as tmp:
    subprocess.run(["npm","pack","--ignore-scripts","--silent","katex@"+VERSION],cwd=tmp,check=True)
    tarball=Path(tmp)/("katex-"+VERSION+".tgz")
    with tarfile.open(tarball) as tf:
        meta=json.load(tf.extractfile("package/package.json"))
        assert meta["name"]=="katex" and meta["version"]==VERSION
        for member in tf.getmembers():
            if not member.isfile(): continue
            name=member.name
            rel=name.removeprefix("package/dist/")
            if rel not in required and not re.fullmatch(r"fonts/KaTeX_[A-Za-z0-9_-]+\.(woff2|woff|ttf)",rel): continue
            target=DEST/rel
            target.parent.mkdir(parents=True,exist_ok=True)
            target.write_bytes(tf.extractfile(member).read())
        (DEST/"LICENSE").write_bytes(tf.extractfile("package/LICENSE").read())
for rel in required: assert (DEST/rel).is_file(),rel
css=(DEST/"katex.min.css").read_text()
for url in re.findall(r"url\(([^)]+)\)",css):
    url=url.strip("'\"")
    if url.startswith("fonts/"): assert (DEST/url).is_file(),url
def replace_tag(match):
    tag=match.group(0)
    if REMOTE not in tag: return tag
    # Local byte-identical package resources no longer need the generator's CDN SRI.
    tag=re.sub(r'\s+(?:integrity|crossorigin)="[^"]*"', "",tag)
    return tag.replace(REMOTE,LOCAL)
for p in pages:
    source=p.read_text(encoding="utf-8")
    source=re.sub(r"<(?:link|script)\b[^>]*>",replace_tag,source,flags=re.I)
    assert REMOTE not in source,p
    p.write_text(source,encoding="utf-8")
print("PASS local KaTeX",VERSION,len(pages),"pages, CSS SHA256",hashlib.sha256((DEST/"katex.min.css").read_bytes()).hexdigest())
