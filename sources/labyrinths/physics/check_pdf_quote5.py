#!/usr/bin/env python3
"""Locate 'one-dimensional' (with hyphen inside a single TJ string) and
print the reconstructed sentence."""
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
print("flat index:", i)
# Scan every raw position; compute its flat offset incrementally is O(n^2),
# so instead: find all raw indices of the literal 'one-' and 'pointlike'
# and print windows around each 'pointlike'.
hits = [m.start() for m in re.finditer("pointlike", text)]
print("pointlike raw hits:", len(hits))
for h in hits:
    start = max(0, h - 1500)
    window = text[start:h + 500]
    words = re.findall(r"\((.*?)\)", window)
    line = "".join(words)
    for esc, rep in [("\\035", "fl"), ("\\050", "("), ("\\051", ")"),
                     ("\\", "")]:
        line = line.replace(esc, rep)
    print("RECON:", line[-700:])
    print("=" * 60)