#!/usr/bin/env python3
"""lena-final-check.py — debris + bet-tag consistency check over the analysis file."""
from pathlib import Path

t = Path("/Users/curtisfox/agentworld/sources/mmi-thread/LENA-THREAD-ANALYSIS.md").read_text()
bad = ["[truncated by", "truncated]", "[sic", "B-camesule", "CORrection",
       "#29-class", "suppliance", "B-capital"]
hits = [b for b in bad if b in t]
print("debris check:", "CLEAN" if not hits else f"FOUND {hits}")
for tag in ["[B-L1]", "[B-L2]", "[B-L3]", "[B-L4]", "[B-L5]"]:
    print(tag, t.count(tag), "occurrence(s)")
print("correction-#28 entry present:", "Correction #28" in t)