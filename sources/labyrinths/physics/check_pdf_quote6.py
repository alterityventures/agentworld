#!/usr/bin/env python3
"""Dump ALL readable text ops (TJ arrays + Tj strings) into one blob, then
find 'one-dimensional' with context. The PDF may use TJ arrays with
hex strings or split words, so build from every text-showing op."""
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

# Collect every parenthesized string inside TJ arrays and bare Tj ops.
all_words = re.findall(r"\(((?:[^()\\]|\\.)*)\)", text)
blob = "".join(all_words)
for esc, rep in [("\\035", "fl"), ("\\050", "("), ("\\051", ")")]:
    blob = blob.replace(esc, rep)
blob = blob.replace("\\", "")
print("blob length:", len(blob))
i = blob.find("one-dimensional")
print("one-dimensional at:", i)
j = blob.find("pointlike")
print("pointlike at:", j)
if j >= 0:
    print("CONTEXT:", blob[max(0, j - 400):j + 200])