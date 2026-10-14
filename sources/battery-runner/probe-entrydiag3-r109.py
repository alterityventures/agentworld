#!/usr/bin/env python3
"""probe-entrydiag3-r109.py — locate the EXACT line of the second 'D64'
(the deep-history occurrence near 30195-30200) byte-exactly."""
import os

ROOT = "/Users/curtisfox/agentworld"
t = open(os.path.join(ROOT, "NOTES.md"), encoding="utf-8").read()
idx = t.find("D64", t.find("D64") + 3)  # the SECOND occurrence
# careful: find the occurrence INSIDE the DAMAGE-NOT-TAMPERING context
k = t.find("DAMAGE NOT TAMPERING")
j = t.rfind("D64", max(0, k - 400), k + 100)
print("occurrence near DAMAGE ctx found:", j != -1, "| at char:", j)
line_no = t.count("\n", 0, j) + 1
print("line:", line_no)
print("line text:", t[t.rfind("\n", 0, j) + 1:t.find("\n", j)][:220])