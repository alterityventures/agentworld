#!/usr/bin/env python3
"""probe-hegel-grundlinien.py — anchor the grundlinien.de §5/§15/§27 loci (t_15731c8f)."""
import html
import os
import re

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "primary")
targets = {
    "hegel-pr-5a.html": [
        "pure indeterminateness",
        "pure reflection of the ego",
        "dissipation of every restriction",
        "whoever moves the world",
        "moves himself",
    ],
    "hegel-pr-15.html": [
        "withdraw",
        "can withdraw",
        "freedom of the void",
        "caprice",
        "resolve",
    ],
    "hegel-pr-27.html": [
        "free will which wills the free will",
        "free will wants the free will",
        "absolute drive",
    ],
}
for fname, phrases in targets.items():
    raw = open(os.path.join(HERE, fname), encoding="utf-8", errors="replace").read()
    t = re.sub(r"<script.*?</script>", " ", raw, flags=re.S)
    t = re.sub(r"<[^>]+>", " ", t)
    t = html.unescape(t)
    t = re.sub(r"\s+", " ", t)
    low = t.lower()
    print(f"===== {fname} len={len(t)}")
    for phrase in phrases:
        idx = low.find(phrase.lower())
        status = "FOUND" if idx >= 0 else "NOT FOUND"
        snippet = ""
        if idx >= 0:
            snippet = " ||| " + t[max(0, idx - 300):idx + 300]
        print(f"[{status}] {phrase}{snippet}")
        print()