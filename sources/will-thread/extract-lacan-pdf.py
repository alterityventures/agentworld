#!/usr/bin/env python3
"""extract-lacan-pdf.py — zlib-stream extract of the fetched Lacan PDF (t_15731c8f).

Same raw-stream route the campaign used on Costarelli (run #30: no
pdftotext/pypdf on box). Saves the joined parenthetical spans; counts
stream successes for the record.
"""
import os
import re
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
pdf = os.path.join(HERE, "primary", "lacan-subversion-fink-1960.pdf")
raw = open(pdf, "rb").read()

streams = re.findall(rb"stream\r?\n(.*?)\r?\nendstream", raw, re.S)
out = []
for s in streams:
    try:
        out.append(zlib.decompress(s))
    except Exception:
        pass

blob = b"\n".join(out)
spans = re.findall(rb"\(([^()]*)\)", blob)
full = " ".join(t.decode("latin-1", "replace") for t in spans)
out_path = os.path.join(HERE, "scratch-lacan-extract.txt")
open(out_path, "w", encoding="utf-8").write(full)
print(f"streams={len(streams)} decompressed={len(out)} spans={len(spans)} chars={len(full)}")