#!/usr/bin/env python3
"""Extract quote-contexts for the will-thread mappings (t_15731c8f).

For each (file, phrase) below print the surrounding context so the
verbatim quotes in the mapping files can be anchored to the actual
Gutenberg text on disk. Read-only.
"""
import os

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "primary")


def load(name):
    with open(os.path.join(HERE, name), encoding="utf-8", errors="replace") as fh:
        return fh.read().lower()


def ctx(text, phrase, width=700, which=0):
    i = -1
    for _ in range(which + 1):
        i = text.find(phrase, i + 1)
        if i < 0:
            return "  NOT FOUND"
    return "  ..." + text[max(0, i - width):i + width].replace("\n", " ") + "..."


probes = [
    ("spinoza-ethics-elwes-3800.txt", [
        "endeavour to persevere",       # conatus IIIp6
        "to persevere in its being",
        "desire is the actual essence of man",  # IIIp57 def
        "conscious of",                 # illusions-of-freedom locus
        "ignorant of the causes",
        "appetite together with the consciousness",  # IIIp9s def of desire
    ]),
    ("hobbes-leviathan-3207.txt", [
        "small beginnings of motion",
        "endeavour",                    # Hobbes' own conatus term
        "deliberation",                 # ch 6 locus
        "the last appetite",
        "voluntary",
    ]),
    ("locke-essay-v1-10615.txt", [
        "power to suspend",
        "uneasiness",                   # the spring of action
        "velleity",
    ]),
    ("hume-treatise-4705.txt", [
        "internal impression",
        "knowingly give rise to",
        "slave of the passions",
    ]),
]

for fname, phrases in probes:
    text = load(fname)
    print(f"===== {fname} =====")
    for p in phrases:
        print(f"--[{p}]--")
        print(ctx(text, p))