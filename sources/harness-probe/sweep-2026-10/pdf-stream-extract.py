#!/opt/homebrew/bin/python3.14
"""pdf-stream-extract.py — squeeze text out of a PDF's zlib streams by
concatenating parenthesized PDF string literals (the route that worked for
Beckmann-Butlin stream extraction, run #17). Crude (loses glyph-position
layout; joins hyphenless linebreaks) but fast and dependency-free.
Usage: pdf-stream-extract.py <in.pdf> <out.txt>
"""
import re
import sys
import zlib
from pathlib import Path

src, dst = sys.argv[1], sys.argv[2]
data = Path(src).read_bytes()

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
parts = []
for s in strings:
    body = s[1:-1]
    # unescape the common PDF escapes
    body = body.replace(b"\\(", b"(").replace(b"\\)", b")").replace(b"\\\\", b"\\")
    parts.append(body.decode("latin-1", errors="ignore"))
txt = "".join(parts)
# ligatures latin-1 can't see; map the common ones
for a, b in [("\ufb01", "fi"), ("\ufb02", "fl"), ("\ufb00", "ff"), ("\ufb03", "ffi"), ("\ufb04", "ffl")]:
    txt = txt.replace(a, b)
# join word-splits across concatenated literals
txt = re.sub(r"(\w)- (\w)", r"\1-\2", txt)
Path(dst).write_text(txt)
print(f"{dst}: {len(txt)} chars from {len(chunks)} streams")