#!/usr/bin/env python3
"""Find the actual 'threads thus naturally implement the holographic
principle' sentence and its surrounding context in the PDF."""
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
# Extract TJ/Tj arrays and clean them into readable text lines.
segs = re.findall(r"\[(.*?)\]\s*TJ", text, re.S)
cleaned = []
for s in segs:
    words = re.findall(r"\((.*?)\)", s)
    line = "".join(words)
    cleaned.append(line)
blob = " ".join(cleaned)
blob = blob.replace("\\035", "fl").replace("\\050", "(").replace("\\051", ")")
for kw in ["naturally implement", "holographic principle",
           "rather than a volume"]:
    i = blob.find(kw)
    print(f"--- {kw!r}: {'FOUND @ ' + str(i) if i >= 0 else 'NOT FOUND'}")
    if i >= 0:
        print(repr(blob[max(0, i - 300):i + 150]))
        print()