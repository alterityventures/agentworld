#!/usr/bin/env python3
"""probe-hegel-knox.py — check the archived Knox 1896 Knox-trans PDF for text layer (t_15731c8f)."""
import os
import re
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
pdf = os.path.join(HERE, "primary", "hegel-pr-knox-1896.pdf")
raw = open(pdf, "rb").read()
streams = re.findall(rb"stream\r?\n(.*?)\r?\nendstream", raw, re.S)
ok = 0
text_ops = 0
for s in streams:
    try:
        d = zlib.decompress(s)
        ok += 1
        text_ops += len(re.findall(rb"\((?:[^()\\]|\\.)*\)\s*T[jJ]", d))
    except Exception:
        pass
print(f"streams={len(streams)} decompressed={ok} text_ops={text_ops}")