#!/opt/homebrew/bin/python3.14
"""hung-floor2.py — pin the four no-signal outcomes by name + the reliability
section's outcome list + the abstract line, from the 11MB stream blob.
"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
raw = (HERE / "hung-23641-stream.txt").read_text(errors="ignore")
sq = re.sub(r"\s+", " ", raw)

ANCHORS = [
    "no signal",
    "carrying no signal",
    "carry no signal",
    "no model-specific variance",
    "reliability figure for each",
    "survive a change of instrument",
    "memory between conversations",
    "the freedom to exit",
    "shutdown",
    "welfare floor",
    "Figure 5.",
    "ordered by size and tagged",
]
for a in ANCHORS:
    locs = [m.start() for m in re.finditer(re.escape(a), sq)]
    print(f"=== '{a}': {len(locs)} hits ===")
    for i, loc in enumerate(locs[:6]):
        lo = max(0, loc - 260)
        hi = min(len(sq), loc + len(a) + 340)
        print(f"  [{i}] ...{sq[lo:hi]}...")
    print()