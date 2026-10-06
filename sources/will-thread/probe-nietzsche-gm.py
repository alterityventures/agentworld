#!/usr/bin/env python3
"""probe-nietzsche-gm.py — locate the Genealogy's will-loci (t_15731c8f)."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(HERE, "primary", "nietzsche-genealogy-52319.txt")
text = open(path, encoding="utf-8", errors="replace").read().lower().replace("\n", " ")

for phrase in [
    "a thought comes",
    "when it wants",
    "weakness of the will",
    "will to power",
    "command and obey",
    "commanding",
    "obedience",
    "the willing",
    "strength of the will",
    "the right to make exceptions",
    "sovereign individual",
]:
    idx = text.find(phrase)
    status = "FOUND" if idx >= 0 else "NOT FOUND"
    snippet = ""
    if idx >= 0:
        snippet = " ||| " + text[max(0, idx - 300):idx + 300]
    print(f"[{status}] {phrase}{snippet}")
    print()