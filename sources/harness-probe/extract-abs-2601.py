#!/usr/bin/env python3
"""Extract title/dates/authors/abstract verbatim from freshly fetched arXiv abs pages.

Usage: python3 extract-abs-2601.py <abs.html> [<abs.html> ...]
Writes nothing — prints clean text for pinning in arm2-abs-verified.txt."""
import html
import re
import sys

def clean(s: str) -> str:
    s = re.sub(r"<[^>]+>", " ", s)
    s = html.unescape(s)
    return re.sub(r"\s+", " ", s).strip()

for path in sys.argv[1:]:
    raw = open(path, encoding="utf-8", errors="replace").read()
    print(f"=== {path} ===")
    t = re.search(r"<h1 class=\"title[^>]*>(.*?)</h1>", raw, re.S)
    a = re.search(r"<blockquote class=\"abstract[^>]*>(.*?)</blockquote>", raw, re.S)
    d = re.search(r"<div class=\"dateline\">(.*?)</div>", raw, re.S)
    au = re.search(r"<div class=\"authors\">(.*?)</div>", raw, re.S)
    for label, m in (("TITLE", t), ("DATES", d), ("AUTHORS", au), ("ABSTRACT", a)):
        if m:
            print(f"{label}: {clean(m.group(1))}")
    sub = re.search(r"Submitted[^<]*", raw)
    rev = re.search(r"last revised[^<]*", raw)
    if sub:
        print("SUBMITTED:", clean(sub.group(0)))
    if rev:
        print("REVISED:", clean(rev.group(0)))
    print()