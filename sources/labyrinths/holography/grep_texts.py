#!/usr/bin/env python3
"""Grep-with-context across the extracted holography texts."""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "text"

fname = sys.argv[1]
pats = sys.argv[2:]

t = (OUT / fname).read_text()
t = re.sub(r"\s+", " ", t)
for pat in pats:
    hits = list(re.finditer(pat, t, re.I))
    print(f"== '{pat}': {len(hits)} hits")
    for m in hits[:5]:
        a, b = max(0, m.start() - 140), min(len(t), m.end() + 190)
        print(f"   ...{t[a:b]}...")
        print()