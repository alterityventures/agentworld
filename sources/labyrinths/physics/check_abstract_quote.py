#!/usr/bin/env python3
"""Dump the full abstract from the on-disk arXiv abs page for 1604.00354."""
import re

t = open("sources/labyrinths/physics/abs-1604.00354.html",
         encoding="utf-8", errors="ignore").read()
m = re.search(r'<blockquote class="abstract[^"]*">(.*?)</blockquote>', t, re.S)
if m:
    abs_text = re.sub(r"<[^>]+>", " ", m.group(1))
    abs_text = re.sub(r"\s+", " ", abs_text).strip()
    print("ABSTRACT:", abs_text)
else:
    # fallback: print the region around the first 'Abstract' marker
    i = t.find("Abstract")
    print(repr(t[i:i + 2500]))