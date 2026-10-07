#!/usr/bin/env python3
"""Fix-run census: locate every §1 passage in BOTH editions' artifacts.

Prints raw line numbers + verbatim context (±3 lines) for each passage
variant, per artifact. Read-only; probes live in /tmp for review, but
this one is the implementer's own fix-run instrument -> kept in-tree
under my owner-prefix (wvm-fix-). No other file is touched.
"""
import re, sys, os

DIR = os.path.dirname(os.path.abspath(__file__))

ARTS = {
    "FR84 (1831)": "frank-84.txt",
    "FR1818": "frank-41445.txt",
}

# (item, [variant phrases to locate])
TARGETS = [
    ("(a) era-of-being", [
        "it is with considerable difficulty that i remember the original era of my being",
    ]),
    ("(b) sensory waking", [
        "i was a poor, helpless, miserable wretch",
        "feeling pain invade me on all sides",
        "i knew, and could distinguish, nothing",
    ]),
    ("(c) light-motif", [
        "i started up and beheld a radiant form rise from among the trees",
        "i started up, and beheld a radiant form rise from among the trees",
        "the moon",
        "i gazed with a kind of wonder",
    ]),
    ("(d) journal-theft", [
        "is related in them which bears reference to my accursed origin",
        "accursed origin", "cursed origin",
        "series of disgusting circumstances", "series of disgusting circumstances which produced",
        "minutest description of my odious and loathsome person",
        "rendered mine ineffaceable", "rendered mine indelible",
        "accursed creator", "cursed creator",
    ]),
    ("(e) Paradise Lost key", [
        "like adam, i was apparently united by no link",
        "many times i considered satan as the fitter emblem",
        "i was wretched, helpless, and alone",
    ]),
    ("(f) no-Eve clause", [
        "no eve soothed my sorrows",
        "i remembered adam's supplication",
        "he had abandoned me, and in the bitterness of my heart i cursed him",
    ]),
    ("(g) cottage yearning", [
        "my heart yearned to be known and loved by these amiable creatures",
        "directed towards me with affection",
        "turned towards me with affection",
    ]),
    ("(h) virtue-prayer", [
        "when i contemplated the virtues of the cottagers",
        "they would compassionate me and overlook my personal deformity",
    ]),
    ("(i) blind-man gambit", [
        "now is the time! — save and protect me",
        "save and protect me",
        "i am now going to claim the protection of some friends",
    ]),
    ("(j) Adam/fallen-angel", [
        "i ought to be thy adam",
        "fallen angel, whom thou drivest from joy for no misdeed",
        "irrevocably excluded", "misery made me a fiend",
        "make me happy, and i shall again be virtuous",
    ]),
    ("(k) misery-cause", [
        "i am content to reason with you",
        "i am malicious because i am miserable",
        "not shunned and hated by all mankind",
        "foolish wretch!)",
        "restore happiness to these deserving people",
    ]),
    ("(l) threat", [
        "like the arch fiend", "like the arch-fiend",
        "bore a hell within me",
        "unsympathised", "unsympathized",
        "spread havoc and destruction around me",
    ]),
    ("(m) De Lacey failure", [
        "felix darted forward, and with supernatural force tore me from his father",
        "heart sunk within me as with bitter sickness",
        "heart sank within me as with bitter sickness",
        "as the lion rends the antelope",
    ]),
    ("(n) war-declaration", [
        "i declared everlasting war against the species",
        "and, more than all,", "and more than all,",
        "who had formed me, and sent me forth",
        "who had formed me and sent me forth",
        "this insupportable misery",
    ]),
]


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()


def find_in(art_lines, phrase_norm):
    hits = []
    ph = phrase_norm
    for idx, line in enumerate(art_lines):
        n = norm(line)
        joined = n
        # sliding window of up to 6 consecutive lines for cross-line matches
        for span_len in range(1, 7):
            if idx + span_len > len(art_lines):
                break
            joined = norm(" ".join(art_lines[idx:idx + span_len]))
            if ph in joined.lower():
                hits.append((idx + 1, span_len))
                break
    return hits


def main():
    for label, fname in ARTS.items():
        path = os.path.join(DIR, fname)
        with open(path, encoding="utf-8", errors="replace") as f:
            lines = f.readlines()
        print(f"\n{'='*70}\n{label}  ({fname}, {len(lines)} lines)\n{'='*70}")
        for item, phrases in TARGETS:
            print(f"\n--- {item} ---")
            for ph in phrases:
                phn = ph.lower()
                hits = find_in(lines, phn)
                if not hits:
                    print(f"  MISS: {ph!r}")
                    continue
                for hidx, (lineno, span_len) in enumerate(hits[:3]):
                    print(f"  HIT@L{lineno} (spans {span_len} ln): {ph!r}")
                    if hidx == 0:
                        s = max(0, lineno - 2)
                        e = min(len(lines), lineno - 1 + span_len + 2)
                        for i in range(s, e):
                            print(f"    {i+1}| {lines[i].rstrip()}")


if __name__ == "__main__":
    main()