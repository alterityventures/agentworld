#!/usr/bin/env python3
"""probe-hegel-gl2.py — locate 'moves the world / moves himself' + §15 'resolve to be' + §21 (t_15731c8f)."""
import html
import os
import re

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "primary")


def strip(path):
    raw = open(path, encoding="utf-8", errors="replace").read()
    t = re.sub(r"<script.*?</script>", " ", raw, flags=re.S)
    t = re.sub(r"<[^>]+>", " ", t)
    t = html.unescape(t)
    return re.sub(r"\s+", " ", t)


big = " ".join(strip(os.path.join(HERE, f)) for f in [
    "hegel-pr-5a.html", "hegel-pr-15.html", "hegel-pr-16.html", "hegel-pr-21.html",
    "hegel-pr-27.html", "hegel-pr-preface-gl.html",
])
low = big.lower()
for phrase in [
    "whoever", "moves the world", "moves himself", "withdraw", "resolve",
    "freedom of the void", "the free will which wills itself",
    "determinate content", "the will does not", "the will, as",
    "caprice", "the resolve",
]:
    idx = low.find(phrase)
    status = "FOUND" if idx >= 0 else "NOT FOUND"
    snippet = ""
    if idx >= 0:
        snippet = " ||| " + big[max(0, idx - 320):idx + 320]
    print(f"[{status}] {phrase}{snippet}")
    print()