#!/usr/bin/env python3
"""probe-hegel-knox-quotes.py — anchor Hegel loci in the Knox extract (t_15731c8f)."""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(HERE, "primary", "hegel-pr-knox-extract.txt")
raw = open(path, encoding="utf-8", errors="replace").read()
# normalize: lowercase, collapse whitespace, add spaces at case boundaries heuristically
text = re.sub(r"([a-z])([A-Z])", r"\1 \2", raw)
text = re.sub(r"\s+", " ", text)
text = text.replace("tlis", "this")  # common OCR 'this'
low = text.lower()

for phrase in [
    "whoever moves the world",
    "moves the world",
    "moves himself",
    "pure indeterminateness",
    "the will can withdraw",
    "suspends",
    "suspend",
    "determinate content",
    "resolve",
    "will the free will",
    "free will which wills the free will",
    "the will is the",
    "self-direction",
    "the self-consciousness",
    "this it knows as its own",
    "not bound",
    "caprice",
]:
    idx = low.find(phrase)
    status = "FOUND" if idx >= 0 else "NOT FOUND"
    snippet = ""
    if idx >= 0:
        snippet = " ||| " + text[max(0, idx - 350):idx + 350]
    print(f"[{status}] {phrase}{snippet}")
    print()