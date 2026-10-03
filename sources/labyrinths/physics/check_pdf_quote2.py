#!/usr/bin/env python3
"""Print the raw context around the one-dimensional/pointlike hits."""
import re
import zlib

raw = open("sources/labyrinths/physics/1604.00354.pdf", "rb").read()
chunks = []
for m in re.finditer(rb"stream\r?\n(.*?)endstream", raw, re.S):
    try:
        chunks.append(zlib.decompress(m.group(1)))
    except zlib.error:
        pass
text = b" ".join(chunks).decode("latin-1", errors="ignore")
flat = re.sub(r"[^a-z]", "", text.lower())
i = flat.find("onedimensional")
# Map flat index back approximately: find the raw window by scanning
# printable words near the corresponding region of the original text.
# Simpler: extract all parenthesized text ops (PDF text strings) and print
# the ones containing 'dimensional' or 'pointlike'.
ops = re.findall(r"\((.*?)\)\s*Tj", text, re.S)
joined = " ".join(ops)
for kw in ["dimensional", "pointlike"]:
    for m in re.finditer(kw, joined):
        print(f"--- {kw} @ {m.start()} ---")
        print(repr(joined[max(0, m.start() - 250):m.start() + 120]))
        print()