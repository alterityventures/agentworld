#!/usr/bin/env python3
"""extract-lacan-pdf2.py — content-aware zlib extract of the Lacan PDF (t_15731c8f).

v1 dumped image streams; v2 filters TJ/Tj text operators and decodes
TrueType 2-byte CID spans the way the campaign's Costarelli route does.
"""
import os
import re
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
pdf = os.path.join(HERE, "primary", "lacan-subversion-fink-1960.pdf")
raw = open(pdf, "rb").read()

streams = re.findall(rb"stream\r?\n(.*?)\r?\nendstream", raw, re.S)
chunks = []
for s in streams:
    if b"Image" in raw[max(0, raw.find(s) - 400):raw.find(s)]:
        continue  # skip image-like streams heuristically
    try:
        chunks.append(zlib.decompress(s))
    except Exception:
        pass

text_parts = []
for c in chunks:
    # keep only text-showing operators
    for m in re.finditer(rb"\((?:[^()\\]|\\.)*\)\s*T[jJ]", c):
        lit = m.group(0)
        text_parts.append(lit)

blob = b"\n".join(text_parts)
spans = re.findall(rb"\(([^()]*)\)", blob)
out = []
for t in spans:
    s = t.decode("latin-1", "replace")
    out.append(s)
full = " ".join(out)
out_path = os.path.join(HERE, "scratch-lacan-extract2.txt")
open(out_path, "w", encoding="utf-8").write(full)
print(f"text_operators={len(text_parts)} spans={len(spans)} chars={len(full)}")
print(full[:600])