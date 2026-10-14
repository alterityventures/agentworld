#!/usr/bin/env python3
"""probe-entrydiag4-r109.py — the second 'D64' occurrence's exact
carrier string: is it the lossy-decode byte count '64,367' (the comma
form) or a literal 'D64' token? Byte-decide via regex."""
import os, re

ROOT = "/Users/curtisfox/agentworld"
t = open(os.path.join(ROOT, "NOTES.md"), encoding="utf-8").read()
k = t.find("DAMAGE NOT TAMPERING")
seg = t[max(0, k - 600):k + 200]
hits = [(m.group(0), m.start()) for m in re.finditer(r"D64|D6\d|6\d,\d{3}", seg)]
for token, pos in hits:
    print(repr(token), "at ctx:", repr(seg[max(0, pos - 40):pos + 50]))