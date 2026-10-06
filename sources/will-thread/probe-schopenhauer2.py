#!/usr/bin/env python3
"""probe-schopenhauer2.py — second Schaden sweep: Hobbes passage + boredom/will (t_15731c8f)."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(HERE, "primary", "schopenhauer-wisdom-10741.txt")
text = open(path, encoding="utf-8", errors="replace").read().lower()
text = " ".join(text.split())

for phrase in [
    "if the road hither were as short",
    "no man has ever been perfectly happy",
    "excellence of character",          # ch. on character as inborn
    "born with it",
    "innate",
    "inborn",
    "wants, is the result",
    "which no man can",                  # can't-alter-what-a-man-is loci
    "cannot alter",
    "free will",                         # does he discuss it?
    "what we are", 
    "the will of the individual",
    "the world is my representation",
    "we will", 
    "will it", 
    "desire is the",                     # desiring-loci
]:
    idx = text.find(phrase)
    status = "FOUND" if idx >= 0 else "NOT FOUND"
    snippet = ""
    if idx >= 0:
        snippet = " ||| " + text[max(0, idx - 300):idx + 300]
    print(f"[{status}] {phrase}{snippet}")
    print()