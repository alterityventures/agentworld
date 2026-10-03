#!/opt/homebrew/bin/python3.14
"""chen-anchors2.py — pin Chen's monitoring + finetuning-correlation
headline numbers + the appendix A pipeline detail, from the stream blob.
"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
raw = (HERE / "chen-21509-stream.txt").read_text(errors="ignore")
sq = re.sub(r"[^\x20-\x7e]+", " ", raw)
sq = re.sub(r"\s+", " ", sq)

ANCHORS = [
    "0.894",
    "0.655",
    "0.619",
    "Pearson r of 0",
    "correlation of 0",
    "monitor whether",
    "changes in the projection",
    "evading",
    "misaligned persona finetuning",
    "Appendix A",
    "A.1.1",
    "evolving persona",
]
for a in ANCHORS:
    locs = [m.start() for m in re.finditer(re.escape(a), sq, re.I)]
    print(f"=== '{a}': {len(locs)} hits ===")
    for i, loc in enumerate(locs[:4]):
        lo = max(0, loc - 260)
        hi = min(len(sq), loc + len(a) + 340)
        win = re.sub(r"[^\x20-\x7e]+", " ", sq[lo:hi])
        print(f"  [{i}] ...{win}...")
    print()