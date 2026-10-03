#!/usr/bin/env python3
"""Check the bit-threads abstract quote on the on-disk abs page."""
import re

t = open("sources/labyrinths/physics/abs-1604.00354.html",
         encoding="utf-8", errors="ignore").read()
# arXiv abs pages have the abstract in a blockquote; find the phrase directly
for phrase in ["one-dimensional rather than pointlike",
               "counting one-dimensional",
               "bit threads",
               "Planck-thickness"]:
    i = t.find(phrase)
    print(f"{phrase!r}: {'FOUND at ' + str(i) if i >= 0 else 'NOT FOUND'}")
    if i >= 0:
        print("   context:", re.sub(r"<[^>]+>", " ", t[max(0, i - 200):i + 200])
              .replace("\n", " ")[:380])