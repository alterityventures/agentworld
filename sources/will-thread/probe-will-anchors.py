#!/usr/bin/env python3
"""Anchor-probe the will-thread primary sources (kanban t_15731c8f).

Verifies that the load-bearing will-loci exist in the fetched Gutenberg
texts before any philosopher-mapping file cites them. Reads only files in
primary/; prints per-phrase counts. No argument parsing by design.
"""
import os

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "primary")


def load(name):
    with open(os.path.join(HERE, name), encoding="utf-8", errors="replace") as fh:
        return fh.read().lower()


TEXTS = {
    "spinoza": load("spinoza-ethics-elwes-3800.txt"),
    "hobbes": load("hobbes-leviathan-3207.txt"),
    "locke": (
        load("locke-essay-v1-10615.txt") + load("locke-essay-v2-10616.txt")
    ),
    "hume": load("hume-treatise-4705.txt"),
    "kant": load("kant-groundwork-5682.txt"),
}

# Probes: load-bearing will-loci per thinker.
PROBES = {
    "spinoza": [
        # Ethics III def. of affects; IV pref.; III prop 57 + note (Elwes).
        "conscious of their volitions and ignorant of the causes",
        "last striving for self-preservation",
        "the striving to persist in its being",
        "endeavour",
        "desire is the actual essence of man",
    ],
    "hobbes": [
        "voluntary motions",
        "continually distracted",
        "in the minde of man",
        "small beginnings of motion",
        "the last appetite",
        "the voluntary acting",
    ],
    "locke": [
        "suspend the prosecution",
        "lowest degree of desire",
        "velleity",
        "power to suspend",
        "uneasiness",
    ],
    "hume": [
        "internal impression",
        "knowingly give rise to",
        "volitions and intentions",
        "slave of the passions",
        "constant conjunction",
    ],
    "kant": [
        "practical reason",
        "good will",
        "faculty of acting according to the conception of laws",
        "wille",  # likely absent from Abbott (translates both Wille and
        # Willkur as 'will' and 'choice' respectively); Willkur probe too:
        "faculty of desire",
        "free will",
        "willkur",
    ],
}

for key in TEXTS:
    print(f"--- {key} ---")
    for phrase in PROBES[key]:
        print(f"  [{TEXTS[key].count(phrase):3d}] {phrase}")