#!/usr/bin/env python3
"""probe-will-anchors2.py — context windows for the will-thread mappings.

Extends probe-will-contexts.py: secondary anchors across the five fetched
primaries + the Schaden loci in Hobbes/Spinoza (t_15731c8f).
Read-only; prints normalized-lowercase contexts.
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


probes = [
    ("spinoza-ethics-elwes-3800.txt", [
        "endeavour in each man to persist",   # IIIp6 wordings
        "in so far as it can, and thinks that it can",
        "the endeavour wherewith each thing is endowed",
        "power or endeavour to exist",        # I prop 24-25 area
        "the endeavour by which each thing strives",
        "conceit",
        "self-complacency",
        "despise",
        "hatred which is excited",            # III def 15 hatred
        "benevolence",
        "envy",
        "ambition",
    ]),
    ("hobbes-leviathan-3207.txt", [
        "continually keep in prospect",       # alternate 'distracted' wording
        "the thoughts, are to every man several",  # restless-labour wording
        "perpetual and restless desire",      # the famous locus
        "competition", "diffidence", "glory",
        "vain",                                # vain-glorious locus
        "death",                               # death-aversion loci
        "power after power",
        "voluntary motions",                   # second locus
    ]),
    ("locke-essay-v1-10615.txt", [
        "power to suspend",                    # more loci
        "suspense of desire",
        "the mind has a power to suspend",
        "uneasiness is removed",
        "willing, or not willing",
    ]),
    ("hume-treatise-4705.txt", [
        "when we knowingly give rise",          # more loci
        "the impressions, which arise from good or evil",
        "causes of our volitions",
        "'tis impossible",                      # hume's spellings
        "pride",
        "humility",
        "the direct passions",
    ]),
    ("kant-groundwork-5682.txt", [
        "faculty of acting",                    # actual wording
        "acting according to the conception",
        "the will is nothing but practical reason",
        "good will",
        "the causality of reason",              # Groundwork III
        "every rational being",
        "not by inclination",
    ]),
]

for fname, phrases in probes:
    text = load(fname)
    print(f"===== {fname} =====")
    for p in phrases:
        print(f"--[{p}]--")
        print(ctx(text, p))