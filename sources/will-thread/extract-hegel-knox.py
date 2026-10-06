#!/usr/bin/env python3
"""extract-hegel-knox.py — dump the Knox-PDF text operators to a clean file (t_15731c8f)."""
import os
import re
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
pdf = os.path.join(HERE, "primary", "hegel-pr-knox-1896.pdf")
raw = open(pdf, "rb").read()
streams = re.findall(rb"stream\r?\n(.*?)\r?\nendstream", raw, re.S)
chunks = []
for s in streams:
    try:
        chunks.append(zlib.decompress(s))
    except Exception:
        pass

all_ops = re.findall(rb"\((?:[^()\\]|\\.)*\)\s*T[jJ]", b"\n".join(chunks))
# Keep only the paren-literals, joined in order; pdf text ops are page-order here.
out = []
for op in all_ops:
    m = re.match(rb"\((.*)\)\s*T[jJ]", op, re.S)
    if m:
        out.append(m.group(1).decode("latin-1", "replace"))
full = "".join(out)
full = re.sub(r"\\(\d{3})", lambda m: chr(int(m.group(1), 8)), full)
full = full.replace("\\(", "(").replace("\\)", ")")
dst = os.path.join(HERE, "primary", "hegel-pr-knox-extract.txt")
open(dst, "w", encoding="utf-8").write(full)
print(f"ops={len(all_ops)} chars={len(full)} -> {dst}")
print(full[:500])