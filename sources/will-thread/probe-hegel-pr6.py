#!/usr/bin/env python3
"""probe-hegel-pr6.py — find Hegel's 'moves the world / moves himself' locus (t_15731c8f)."""
import html
import os
import re

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "primary")
candidates = [
    "hegel-pr-printrod.html",
    "hegel-pr-preface.html",
    "hegelforright.html",
]
for fname in candidates:
    path = os.path.join(HERE, fname)
    if not os.path.exists(path):
        print(f"==={fname}: MISSING")
        continue
    raw = open(path, encoding="utf-8", errors="replace").read()
    text = re.sub(r"<script.*?</script>", " ", raw, flags=re.S)
    text = re.sub(r"<[^>]+>", " ", text)
    text = html.unescape(text)
    text = re.sub(r"\s+", " ", text)
    low = text.lower()
    print(f"===== {fname}  len={len(text)}")
    for phrase in ["move the world", "moves the world", "no man", "whoever", "will not pass", "he moves"]:
        idx = low.find(phrase)
        if idx >= 0:
            print(f"  [{phrase}] ...{text[max(0, idx-300):idx+300]}...")
            print()
        else:
            print(f"  [{phrase}] NOT FOUND")