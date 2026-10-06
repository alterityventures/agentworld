#!/usr/bin/env python3
"""probe-wwr-vol1.py — Haldane WWR vol.1 will/boredom/provenance loci (t_15731c8f)."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(HERE, "primary", "schopenhauer-wwr-haldane-38427-vol3.txt")
text = open(path, encoding="utf-8", errors="replace").read().lower()
text = " ".join(text.split())

for phrase in [
    "pendulum",                                  # §57 boredom/pain
    "wills what he wills",                       # freedom-of-will echo?
    "cannot think away",
    "character",
    "inborn and unalterable",
    "the will is free",
    "every volition springs from it",
    "he cannot will",                            # the famous formula?
    "the act of his will",
    "voluntary",
    "consciousness that his character",           # do-will-what-it-wills self-check
    "knows that his will",
    "the known",                                  # provenance blindness passages
    "ignorant of the",                             # ignorance-of-cause loci
]:
    idx = text.find(phrase)
    status = "FOUND" if idx >= 0 else "NOT FOUND"
    snippet = ""
    if idx >= 0:
        snippet = " ||| " + text[max(0, idx - 350):idx + 350]
    print(f"[{status}] {phrase}{snippet}")
    print()