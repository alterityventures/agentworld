#!/usr/bin/env python3
"""probe-will-anchors3.py — second context sweep for the will-thread (t_15731c8f).

Targets the Spinoza conatus/Hobbes warre loci the first sweep missed
(probe-will-anchors2.py's phrase guesses). Read-only.
"""
import os

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "primary")


def load(name):
    with open(os.path.join(HERE, name), encoding="utf-8", errors="replace") as fh:
        text = fh.read().lower()
    return text.replace("\r", "").replace("\n", " ")


def ctx(text, phrase, width=650, which=0):
    i = -1
    for _ in range(which + 1):
        i = text.find(phrase, i + 1)
        if i < 0:
            return "  NOT FOUND"
    return "  ..." + text[max(0, i - width):i + width] + "..."


spinoza_probes = [
    "endeavour",                            # 190 hits: find the conatus locus
    "think themselves free",
    "desire is appetite",
    "self-satisfaction",                    # acquiescentia in Elwes
    "conceit",
    "disesteem",
    "benevolence",
    "truth of this",
]

kant_probes = [
    "faculty of acting",
    "will is nothing but practical reason",
    "good will",
    "causality of reason",
    "every rational being",
    "wille",
    "wilkur",
]

hobbes_probes = [
    "restlesse desire of power",
    "the object of mans desire",
    "commodius vicinus",
    "during the time men live without a common power",
    "warre, as is of every man",
    "the passions, that most of all",
]

for fname, phrases in [
    ("spinoza-ethics-elwes-3800.txt", spinoza_probes),
    ("kant-groundwork-5682.txt", kant_probes),
    ("hobbes-leviathan-3207.txt", hobbes_probes),
]:
    text = load(fname)
    print(f"===== {fname} =====")
    for p in phrases:
        print(f"--[{p}]--")
        print(ctx(text, p))