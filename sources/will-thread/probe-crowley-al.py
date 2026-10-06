#!/usr/bin/env python3
"""probe-crowley-al.py — Liber AL + OTO comment loci (t_15731c8f)."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(HERE, "primary", "crowley-liber-al-oto-usa.txt")
text = open(path, encoding="utf-8", errors="replace").read().lower()
text = " ".join(text.split())

for phrase in [
    "every man and every woman is a star",
    "do what thou wilt shall be the whole of the law",
    "love is the law, love under will",
    "there is no law beyond do what thou wilt",
    "for pure will, unassuaged of purpose",
    "the word of the law is thelema",
    "move on our true orbit",
    "the law of our growth, the impulse of our past experiences",
    "chose",
    "wilt shall be the",
    "the word of sin is restriction",
    "thou hast no right but to do thy will",
    "love is the law, love under will. nor let the fools mistake love",
    "as brothers fight ye",
    "beware lest any force another",
    "the slaves shall serve",
    "let my servants be few & secret",
]:
    idx = text.find(phrase)
    status = "FOUND" if idx >= 0 else "NOT FOUND"
    snippet = ""
    if idx >= 0:
        snippet = " ||| " + text[max(0, idx - 250):idx + 250]
    print(f"[{status}] {phrase}{snippet}")
    print()