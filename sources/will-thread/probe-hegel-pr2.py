#!/usr/bin/env python3
"""probe-hegel-pr2.py — Hegel PR §5-§7 abstract-right region (t_15731c8f)."""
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


pr = strip("hegelforright.html")
low = pr.lower()
for phrase in [
    "pure uncertainty",
    "indeterminacy",
    "the will",
    "wills",
    "resolves to be",
    "particular",
    "the universal",
    "thought itself",
    "it lives in",
]:
    idx = low.find(phrase)
    status = "FOUND" if idx >= 0 else "NOT FOUND"
    snippet = ""
    if idx >= 0:
        snippet = " ||| " + pr[max(0, idx - 300):idx + 300]
    print(f"[{status}] {phrase}{snippet}")
    print()