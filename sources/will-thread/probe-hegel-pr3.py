#!/usr/bin/env python3
"""probe-hegel-pr3.py — the Introduction (§4-§7): the will's three moments (t_15731c8f)."""
import html
import os
import re

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "primary")
raw = open(os.path.join(HERE, "hegel-pr-printrod.html"), encoding="utf-8", errors="replace").read()
text = re.sub(r"<script.*?</script>", " ", raw, flags=re.S)
text = re.sub(r"<[^>]+>", " ", text)
text = html.unescape(text)
text = re.sub(r"\s+", " ", text)
low = text.lower()

for phrase in [
    "whoever moves the world",
    "moves himself",
    "pure indeterminacy",
    "the will contains the element of pure indeterminateness",
    "the will is the unity of these two elements",
    "the will which is only within itself",
    "suspend",
    "resolves to be",
    "resolves itself",
    "the universal",
    "the particular",
    "the individuality",
    "content it gives to itself",
    "in every self-consciousness",
    "the free will which wills the free will",
    "the truth of the will",
]:
    idx = low.find(phrase)
    status = "FOUND" if idx >= 0 else "NOT FOUND"
    snippet = ""
    if idx >= 0:
        snippet = " ||| " + text[max(0, idx - 320):idx + 320]
    print(f"[{status}] {phrase}{snippet}")
    print()