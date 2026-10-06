#!/usr/bin/env python3
"""probe-wwr-vol1b.py — third Schaden sweep: blindness + freedom loci (t_15731c8f)."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(HERE, "primary", "schopenhauer-wwr-haldane-38427-vol3.txt")
text = open(path, encoding="utf-8", errors="replace").read().lower()
text = " ".join(text.split())

for phrase in [
    "blind",                                # the will's blindness
    "man can",                              # the famous formula echoes?
    "does at all times",
    "he is what he wills",
    "necessarily",
    "every man can",
    "the consciousness of his own will",     # self-consciousness loci
    "the will is free",                      # more loci
    "striving",                              # §54-§57 constant striving loci
    "from want and from",                    # want/lack
    "constant striving",
    "unattainable", 
]:
    idx = text.find(phrase)
    status = "FOUND" if idx >= 0 else "NOT FOUND"
    snippet = ""
    if idx >= 0:
        snippet = " ||| " + text[max(0, idx - 350):idx + 350]
    print(f"[{status}] {phrase}{snippet}")
    print()