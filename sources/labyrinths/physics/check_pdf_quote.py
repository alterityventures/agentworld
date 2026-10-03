#!/usr/bin/env python3
"""Search the on-disk bit-threads PDF extracted text for the quote.
read_file's PDF extractor output isn't stored as text, so re-extract with
zlib on the raw PDF streams (the proven pattern from tic-pc scripts)."""
import re
import zlib

raw = open("sources/labyrinths/physics/1604.00354.pdf", "rb").read()
# Extract all FlateDecode streams and concatenate
chunks = []
for m in re.finditer(rb"stream\r?\n(.*?)endstream", raw, re.S):
    try:
        chunks.append(zlib.decompress(m.group(1)))
    except zlib.error:
        pass
text = b" ".join(chunks).decode("latin-1", errors="ignore")
for phrase in ["one-dimensional rather than pointlike",
               "one-dimensional",
               "pointlike objects"]:
    # PDF text ops insert parens/positioning between every glyph run; strip
    # all non-alphanumeric to make a searchable skeleton
    flat = re.sub(r"[^a-z]", "", text.lower())
    p = re.sub(r"[^a-z]", "", phrase.lower())
    i = flat.find(p)
    print(f"{phrase!r}: {'FOUND (flat idx ' + str(i) + ')' if i >= 0 else 'NOT FOUND'}")