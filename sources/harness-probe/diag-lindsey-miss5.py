#!/usr/bin/env python3
"""Diagnose the five MISS passages: show raw squeezed-stream context around loose anchor substrings."""
import re
import zlib
from pathlib import Path

PDF = Path(__file__).resolve().parent.parent / "lindsey-introspective-awareness-2601.01828.pdf"
data = PDF.read_bytes()

chunks = []
for m in re.finditer(rb"stream\r?\n", data):
    s = m.end()
    e = data.find(b"endstream", s)
    if e < 0:
        continue
    try:
        chunks.append(zlib.decompress(data[s:e]))
    except Exception:
        pass
blob = b"\n".join(chunks)
strings = re.findall(rb"\((?:\\.|[^()\\])*\)", blob)
joined = b"".join(s[1:-1] for s in strings)
txt = joined.decode("latin-1", errors="ignore")
sq = re.sub(r"\s+", "", txt)

anchors = ["mechanistic", "Answerimmediately", "didnotproduce", "abstract", "silently", "instructedtothink"]
for a in anchors:
    locs = [m.start() for m in re.finditer(re.escape(a), sq)]
    print(f"=== anchor '{a}': {len(locs)} hits ===")
    for i, loc in enumerate(locs[:6]):
        print(f"   [{i}] ...{sq[max(0,loc-90):loc+150]}...")