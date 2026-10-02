#!/usr/bin/env python3
"""v2: fold letter-spaced Fisher text — handle multi-char chunks.

Observed pattern: 'Ca pi ta li st' / 'Re al is m' — chunks of 1-2 letters
separated by single spaces. A REAL word boundary shows as >=3-char chunks
or punctuation-adjacent tokens. Rule: within each whitespace-separated
token run, repeatedly merge adjacent chunks (a,b) when at least one of them
has length <= 2 AND the merged result is a plausible word piece (letters
only). Simpler robust alternative: remove a space between two alphabetic
runs whenever BOTH are short (<=2) or one is <=2 and the other <=3 at the
start of a line. This is fuzzy; instead use a different rule: drop ALL
single spaces between alphabetic runs whose combined length would be < 14
AND at least one run is <=2 chars. Keep it as a heuristic folded copy for
grep; the canonical PDF remains the source of record.
"""
import re

SRC = "/Users/curtisfox/agentworld/sources/hyperstition/fisher-capitalist-realism.txt"
DST = "/Users/curtisfox/agentworld/sources/hyperstition/fisher-folded.txt"

def fold(line):
    prev = None
    while prev != line:
        prev = line
        # merge 'xx yy' where either side is a short chunk (<=2 letters)
        line = re.sub(r"\b([A-Za-z]{1,2}) ([A-Za-z]{1,2})\b", r"\1\2", line)
        # also merge when the RIGHT side is short and the left side is a
        # long run — this catches 'im pri nt' -> 'imprint'
        line = re.sub(r"([A-Za-z]{3,}) ([A-Za-z]{1,2})\b(?![-\w])", r"\1\2", line)
    return line

out = []
with open(SRC) as f:
    for line in f:
        out.append(fold(line.rstrip("\n")))

txt = "\n".join(out)
with open(DST, "w") as f:
    f.write(txt)
print("wrote", DST)
for probe in ["easier to imagine", "reflexive impotence", "hyperstition",
              "capitalist realism", "bureaucratic", "depressive"]:
    print(probe, "->", txt.lower().count(probe.lower()))