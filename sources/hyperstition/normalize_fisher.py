#!/usr/bin/env python3
"""Normalize the letter-spaced Fisher text into a folded copy.

The PDF text layer inserts spaces between glyphs ("C a p i t a l i s t"),
so token search fails. Fold: collapse single-letter-space runs, keep real
word boundaries (detected as runs of >=2 letters without inter-letter
spaces). Heuristic: process each line; within a line, replace 'X Y Z '
patterns where letters are single chars.
"""
import re

SRC = "/Users/curtisfox/agentworld/sources/hyperstition/fisher-capitalist-realism.txt"
DST = "/Users/curtisfox/agentworld/sources/hyperstition/fisher-capitalist-realism-wrapped.txt"

out_lines = []
with open(SRC) as f:
    for line in f:
        # Collapse sequences of single characters separated by single spaces:
        # "C a p i t a l i s t" -> "Capitalist"
        prev = None
        while prev != line:
            prev = line
            line = re.sub(r"\b([A-Za-z]) ([A-Za-z])", r"\1\2", line)
        out_lines.append(line)

with open(DST, "w") as f:
    f.write("\n".join(out_lines))

print("wrote", DST, "lines:", len(out_lines))
# sanity: check a known phrase now matches
txt = "\n".join(out_lines)
for probe in ["easier to imagine", "reflexive impotence", "hyperstition", "capitalist realism"]:
    print(probe, "->", txt.lower().count(probe.lower()))