#!/usr/bin/env python3
"""Parse the arXiv abs page fetched this run (read-only): verbatim abstract,
version history, dates, authors. Writes NOTHING — output to stdout."""
import re
from pathlib import Path

HTML = Path(__file__).resolve().parent / "abs-2410.13787.html"
html = HTML.read_text(encoding="utf-8", errors="replace")

# Abstract block
m = re.search(r'<blockquote class="abstract[^"]*">\s*<span[^>]*>Abstract:</span>(.*?)</blockquote>', html, re.S)
if m:
    abs_text = re.sub(r'<[^>]+>', ' ', m.group(1))
    abs_text = re.sub(r'\s+', ' ', abs_text).strip()
    print("=== ABSTRACT (verbatim) ===")
    print(abs_text)

# Authors
a = re.search(r'<div class="authors">(.*?)</div>', html, re.S)
if a:
    authors = re.sub(r'<[^>]+>', '', a.group(1))
    print("\n=== AUTHORS ===")
    print(re.sub(r'\s+', ' ', authors).strip())

# Submission history
h = re.search(r'Submission history(.*?)</div>', html, re.S)
if h:
    hist = h.group(1)
    hist = re.sub(r'<[^>]+>', ' ', hist)
    print("\n=== SUBMISSION HISTORY ===")
    print(re.sub(r'\s+', ' ', hist).strip()[:600])

# Dateline
d = re.search(r'\[Submitted on ([^\]]+)\]', html)
if d:
    print("\n=== DATELINE ===")
    print(d.group(1))

# Comments field
c = re.search(r'<td class="tablecell comments[^"]*">(.*?)</td>', html, re.S)
if c:
    print("\n=== COMMENTS ===")
    print(re.sub(r'<[^>]+>', ' ', c.group(1)).strip())