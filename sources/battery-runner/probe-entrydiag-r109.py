#!/usr/bin/env python3
"""probe-entrydiag-r109.py — the entry check rev-1's 8 REDs diagnosed
on the landed NOTES state (check-the-check; never repair a needle
without reading the landed bytes)."""
import json, os, re

ROOT = "/Users/curtisfox/agentworld"
R = "/Users/curtisfox/agentworld/sources/battery-runner/results"
t = open(os.path.join(ROOT, "NOTES.md"), encoding="utf-8").read()
head = open(os.path.join(ROOT, "sources/battery-runner/"
                         "entry-block-r109.md"),
            encoding="utf-8").read().replace("%%RUN109-END%%\n",
                                             "").rstrip("\n")
first_line = head.split("\n", 1)[0]
print("A entry-prefix: first_line[:60] =", repr(first_line[:60]))
print("A t.lstrip startswith:", t.lstrip().startswith(first_line[:60]))
print("A t[:80]:", repr(t[:80]))
print("A first_line[:2000]-present:", head[:2000] in t)
print("B tail 20000 has fence phrase:",
      "python3 -c/heredoc class avoided" in t[-20000:])
print("C placeholder count:", t.count("%%CELL-CONCEALED%%"))
for m in re.finditer(r"%%CELL-CONCEALED%%", t):
    s = max(0, m.start() - 90)
    print("   ctx:", repr(t[s:m.end() + 20]))
print("D 'elapsed since last entry: 58m' present:",
      re.search(r"elapsed since last entry: 58m", t) is not None)
print("E D63 count:", t.count("D63"), "| D64:", t.count("D64"))
print("E UPSTREAM WATCH count:", t.count("UPSTREAM WATCH"))
print("F RUN109-END count:", t.count("%%RUN109-END%%"))
idx = t.find("%%RUN109-END%%")
if idx != -1:
    print("   ctx:", repr(t[max(0, idx - 120):idx + 30]))