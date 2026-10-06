#!/usr/bin/env python3
"""probe-bge-ch1.py — extract BGE ch1 aphorisms 16-19 region (t_15731c8f)."""
import os
import re
import html as htmlmod

HERE = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(HERE, "primary", "bge-ch1-prejudices.html")
raw = open(path, encoding="utf-8", errors="replace").read()
text = re.sub(r"<[^>]+>", " ", raw)
text = htmlmod.unescape(text)
text = re.sub(r"\s+", " ", text)

for phrase in [
    "shall never tire",
    "the will as an EFFECT",
    "plurality",
    "public spirit",
    "our body is but a social structure",
    "social structure",
]:
    idx = text.lower().find(phrase.lower())
    status = "FOUND" if idx >= 0 else "NOT FOUND"
    snippet = ""
    if idx >= 0:
        snippet = " ||| " + text[max(0, idx - 400):idx + 400]
    print(f"[{status}] {phrase}{snippet}")
    print()