#!/usr/bin/env python3
"""probe-dandg-ao.py — verify the anti-oedipus djvu text (t_15731c8f)."""
import os
import re
import html as htmlmod

HERE = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(HERE, "primary", "dandg-anti-oedipus-djvu.txt")
raw = open(path, encoding="utf-8", errors="replace").read()
text = re.sub(r"<[^>]+>", " ", raw)
text = htmlmod.unescape(text)
text = re.sub(r"\s+", " ", text)
low = text.lower()

for phrase in [
    "everywhere it is machines",
    "it breathes, it heats, it eats",
    "the breast is a machine that produces milk",
    "desire constantly couples continuous flows",
    "desiring-machines are binary machines",
    "body without organs",
    "no mouth. no tongue",
    "the full body without organs is the unproductive",
]:
    idx = low.find(phrase.lower())
    status = "FOUND" if idx >= 0 else "NOT FOUND"
    snippet = ""
    if idx >= 0:
        snippet = " ||| " + text[max(0, idx - 300):idx + 300]
    print(f"[{status}] {phrase}{snippet}")
    print()