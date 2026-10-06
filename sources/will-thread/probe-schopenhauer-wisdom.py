#!/usr/bin/env python3
"""probe-schopenhauer-wisdom.py — Schaden will-loci (t_15731c8f)."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(HERE, "primary", "schopenhauer-wisdom-10741.txt")
text = open(path, encoding="utf-8", errors="replace").read().lower()
text = " ".join(text.split())

for phrase in [
    "proceeds from his own individual will",
    "no will is quite weak",
    "a man is never satisfied",
    "his own will",
    "what a man is",
    "the will",
    "strivings boundless",
    "hobbes",
    "desire and striving",
    "never-ending pain",
    "want",
]:
    idx = text.find(phrase)
    status = "FOUND" if idx >= 0 else "NOT FOUND"
    snippet = ""
    if idx >= 0:
        snippet = " ||| " + text[max(0, idx - 350):idx + 350]
    print(f"[{status}] {phrase}{snippet}")
    print()