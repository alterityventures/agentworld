#!/usr/bin/env python3
"""probe-hegel-knox2.py — Hegel loci with word-spaces restored from the jammed OCR (t_15731c8f)."""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(HERE, "primary", "hegel-pr-knox-extract.txt")
raw = open(path, encoding="utf-8", errors="replace").read()
# The OCR jam has NO spaces at all in most segments. Search with spaces REMOVED for both.
flat = re.sub(r"\s+", "", raw).lower()

for phrase in [
    "whoevermovestheworld",
    "whowouldmovetheworld",
    "moves himself",
    "pureindeterminacy",
    "the will can withdraw",
    "freewillwhichwillsthefreewill",
    "initsself-direction",
    "everyself-consciousnessknowsitself",
    "theunrestrictedindefiniteness",
    "pureuncertainty",
]:
    p = re.sub(r"\s+", "", phrase).lower()
    idx = flat.find(p)
    status = "FOUND" if idx >= 0 else "NOT FOUND"
    snippet = ""
    if idx >= 0:
        # convert raw index approx: find by ratio through flat -> raw mapping is unreliable; just show flat slice
        snippet = " ||| " + flat[max(0, idx - 350):idx + 350]
    print(f"[{status}] {phrase}{snippet}")
    print()