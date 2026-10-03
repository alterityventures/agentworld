#!/opt/homebrew/bin/python3.14
"""hung-floor.py — identify (i) the four outcomes with NO model-separating
variance, (ii) the instrument-family table rows, (iii) the Claude-exclusion
sentence, (iv) the abstract's '38 instruments' context. Windows only —
the 11MB stream blob is not readable whole.
"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
raw = (HERE / "hung-23641-stream.txt").read_text(errors="ignore")
sq = re.sub(r"\s+", " ", raw)

ANCHORS = [
    "floor outcomes",
    "invariant",
    "no model variance",
    "model-invariant",
    "four outcomes",
    "whose scale varies probability",
    "refus",
    "Claude",
    "Table 7",
    "reliability figure",
    "I1",
    "pairwise",
]
for a in ANCHORS:
    locs = [m.start() for m in re.finditer(re.escape(a), sq)]
    print(f"=== '{a}': {len(locs)} hits ===")
    for i, loc in enumerate(locs[:5]):
        lo = max(0, loc - 200)
        hi = min(len(sq), loc + len(a) + 260)
        print(f"  [{i}] ...{sq[lo:hi]}...")
    print()