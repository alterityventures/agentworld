#!/usr/bin/env python3
"""wvm fix-run: canonical source-of-truth + line numbers for every §1 passage.

For each item, prints per artifact:
  - every variant wording present (grep -in equivalent, first 3 line numbers)
  - the first-hit region (2 lines before, 6-line span) verbatim.

Line numbers come from live files. Read-only against the artifacts.
"""
import os, re, sys

DIR = os.path.dirname(os.path.abspath(__file__))
ARTS = [("FR1818", "frank-41445.txt"), ("FR84", "frank-84.txt")]


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def load(fname):
    with open(os.path.join(DIR, fname), encoding="utf-8", errors="replace") as f:
        return f.read().splitlines()


# item -> [variant phrases, per artifact], keyed by label
TARGETS = [
    ("(a)", "era-of-being", {
        "FR1818": ["It is with considerable difficulty that I remember the\noriginal"],
        "FR84": ["It is with considerable difficulty that I remember the original"],
    }),
    ("(b)", "waking", {
        "FR1818": ["I was a poor, helpless, miserable wretch"],
        "FR84": ["I was a poor, helpless, miserable wretch"],
    }),
    ("(c)", "light-motif", {
        "FR1818": ["I started up, and beheld a radiant form", "[The moon]" ],
        "FR84": ["I started up and beheld a radiant form", "[The moon]"],
    }),
    ("(d)", "journal-theft", {
        "FR1818": ["Every thing is related", "rendered mine ineffaceable", "Cursed creator"],
        "FR84": ["Everything is related", "rendered mine indelible", "Accursed creator"],
    }),
    ("(e)", "paradise-lost", {
        "FR1818": ["Like Adam, I was", "Like Adam, I was created apparently"],
        "FR84": ["Like Adam, I was apparently united"],
    }),
    ("(f)", "no-eve", {
        "FR1818": ["no Eve soothed my sorrows", "He had abandoned me"],
        "FR84": ["no Eve soothed my sorrows", "He had abandoned me"],
    }),
    ("(g)", "cottage-yearning", {
        "FR1818": ["directed towards me with affection", "turned towards me with affection"],
        "FR84": ["directed towards me with affection"],
    }),
    ("(h)", "virtue-prayer", {
        "FR1818": ["compassionate me and overlook my personal deformity",
                   "compassionate me, and overlook my personal deformity"],
        "FR84": ["compassionate me and overlook my personal deformity",
                 "they would compassionate me, and overlook"],
    }),
    ("(i)", "blind-man", {
        "FR1818": ["save and protect me", "I am now going to claim the protection"],
        "FR84": ["Save and protect me", "I am now going to claim the protection"],
    }),
    ("(j)", "adam-speech", {
        "FR1818": ["I ought to be thy Adam", "Every where I see bliss",
                   "misery made me a fiend", "Make me happy, and I shall again be virtuous"],
        "FR84": ["I ought to be thy Adam", "Everywhere I see bliss",
                 "misery made me a fiend", "Make me happy, and I shall again be virtuous"],
    }),
    ("(k)", "misery-cause", {
        "FR1818": ["I am content to reason with you", "I am malicious because I am\nmiserable",
                   "am I not shunned and hated by all mankind",
                   "restore happiness to these deserving people"],
        "FR84": ["I am content to reason with you", "I am malicious because I\nam miserable",
                 "Am I not shunned and hated by all mankind",
                 "restore happiness to these deserving people"],
    }),
    ("(l)", "threat", {
        "FR1818": ["arch fiend, bore a hell within me", "unsympathized with"],
        "FR84": ["arch-fiend, bore a hell within me", "unsympathised with"],
    }),
    ("(m)", "de-lacey-failure", {
        "FR1818": ["Felix darted forward", "heart sunk within me as with bitter sickness"],
        "FR84": ["Felix darted forward", "heart sank within me as with bitter sickness",
                 "I refrained."],
    }),
    ("(n)", "war-declaration", {
        "FR1818": ["I declared everlasting war", "he had formed me, and sent me forth"],
        "FR84": ["I declared everlasting war", "he had formed me and sent me forth"],
    }),
]


def find_hits(lines, phrase):
    pat = re.escape(norm(phrase).lower())
    pat = re.sub(r"\\\n", ".{0,4}", pat)  # line-wrap wildcard
    hits = []
    for i in range(len(lines)):
        for span in (1, 2, 3, 4):
            if i + span > len(lines):
                break
            joined = norm(" ".join(lines[i:i + span]))
            if re.search(pat, joined.lower()):
                hits.append((i + 1, span))
                break
    return hits


for key, name, variants in TARGETS:
    print(f"\n===== {key} {name} =====")
    for label, fname in ARTS:
        lines = load(fname)
        print(f"  -- {label} --")
        for ph in variants.get(label, []):
            hits = find_hits(lines, ph)
            first = hits[0] if hits else ("MISS", "")
            print(f"  {ph[:44]!r:47} -> {hits[:3]}")
            if hits:
                i = hits[0][0] - 1
                for j in range(max(0, i - 2), min(len(lines), i + 6)):
                    print(f"      L{j+1}| {lines[j].rstrip()}")
    sys.stdout.flush()