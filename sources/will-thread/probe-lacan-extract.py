#!/usr/bin/env python3
"""probe-lacan-extract.py — check the zlib extract for the load-bearing loci (t_15731c8f)."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(HERE, "scratch-lacan-extract.txt")
if not os.path.exists(path):
    raise SystemExit("run extract-lacan-pdf.py first")
text = open(path, encoding="utf-8", errors="replace").read().lower()
text = " ".join(text.split())

for phrase in [
    "che vuoi",
    "desire of the other",
    "discourse of the other",
    "what do you want",
    "qua other that he desires",
    "subtraction",
    "unconscious is the discourse",
]:
    idx = text.find(phrase)
    status = "FOUND" if idx >= 0 else "NOT FOUND"
    snippet = ""
    if idx >= 0:
        snippet = " ||| " + text[max(0, idx - 300):idx + 300]
    print(f"[{status}] {phrase}{snippet}")
    print()