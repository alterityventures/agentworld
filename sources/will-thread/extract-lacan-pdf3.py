#!/usr/bin/env python3
"""extract-lacan-pdf3.py — debug: decompress sizes + first-bytes preview (t_15731c8f)."""
import os
import re
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
pdf = os.path.join(HERE, "primary", "lacan-subversion-fink-1960.pdf")
raw = open(pdf, "rb").read()

streams = re.findall(rb"stream\r?\n(.*?)\r?\nendstream", raw, re.S)
sizes = []
sample_shown = 0
for i, s in enumerate(streams):
    try:
        d = zlib.decompress(s)
        sizes.append((len(s), len(d)))
        if sample_shown < 3 and b"BT" in d[:2000]:
            print(f"---- stream {i}: comp={len(s)} dec={len(d)} first 800 bytes ----")
            print(d[:800])
            sample_shown += 1
    except Exception:
        pass
print(f"decompressed count={len(sizes)} of {len(streams)}")
sizes.sort(key=lambda x: -x[1])
print("top-5 biggest decompressed:", sizes[:5])