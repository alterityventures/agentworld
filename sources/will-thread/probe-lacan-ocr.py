#!/usr/bin/env python3
"""probe-lacan-ocr.py — check the 2.5MB scan PDF for a text layer (t_15731c8f)."""
import os
import re
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
pdf = os.path.join(HERE, "primary", "lacan-subversion-ocr.pdf")
raw = open(pdf, "rb").read()

streams = re.findall(rb"stream\r?\n(.*?)\r?\nendstream", raw, re.S)
text_bits = []
for s in streams:
    try:
        d = zlib.decompress(s)
    except Exception:
        continue
    hits = re.findall(rb"\((?:[^()\\]|\\.)*\)\s*T[jJ]", d)
    if hits:
        text_bits.extend(hits)

print(f"streams={len(streams)} text_ops={len(text_bits)}")
preview = b" ".join(text_bits[:80])
print(preview[:900].decode("latin-1", "replace"))