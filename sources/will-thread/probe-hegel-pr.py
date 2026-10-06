#!/usr/bin/env python3
"""probe-hegel-pr.py — verify Hegel Philosophy-of-Right will-loci (t_15731c8f)."""
import html
import os
import re

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "primary")


def strip(name):
    raw = open(os.path.join(HERE, name), encoding="utf-8", errors="replace").read()
    text = re.sub(r"<script.*?</script>", " ", raw, flags=re.S)
    text = re.sub(r"<[^>]+>", " ", text)
    text = html.unescape(text)
    return re.sub(r"\s+", " ", text)


pr = strip("hegelforright.html") + " " + strip("hegel-pr-preface.html")
low = pr.lower()
for phrase in [
    "whoever moves the world",
    "moves himself",
    "pure indeterminacy",
    "the will contains",
    "element of pure indeterminateness",
    "the will is the unity of these two elements",
    "suspend",
    "resolves itself",
    "the will which is only within itself",
    "the free will which wills the free will",
    "the truth of the will",
    "in every self-consciousness",
    "universal freedom",
    "concrete",
]:
    idx = low.find(phrase)
    status = "FOUND" if idx >= 0 else "NOT FOUND"
    snippet = ""
    if idx >= 0:
        snippet = " ||| " + pr[max(0, idx - 300):idx + 300]
    print(f"[{status}] {phrase}{snippet}")
    print()