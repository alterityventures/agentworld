#!/usr/bin/env python3
"""probe-entrydiag2-r109.py — the entry check rev-2's two REDs
diagnosed (never repair a needle without reading the landed bytes)."""
import os

ROOT = "/Users/curtisfox/agentworld"
t = open(os.path.join(ROOT, "NOTES.md"), encoding="utf-8").read()
HEAD0 = ("# 2026-10-14, research cron run 109 (~15:1x-16:1x AEDT) — "
         "THE WATCH'S")
i0 = t.find(HEAD0)
i1 = t.find("\n---\n", i0)
block = t[i0:i1]
print("block D64 count:", block.count("D64"))
import re
for m in re.finditer(r"D64", t):
    s = max(0, m.start() - 70)
    line = t[s:m.end() + 40].replace("\n", " ~ ")
    print("  D64 ctx:", line)
print("---- run-108 occurrences:", t.count("research cron run 108"))
for m in re.finditer(r"research cron run 108", t):
    s = max(0, m.start() - 80)
    print("  ctx:", t[s:m.end() + 60].replace("\n", " ~ "))