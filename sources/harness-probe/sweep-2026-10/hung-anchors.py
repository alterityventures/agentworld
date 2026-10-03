#!/opt/homebrew/bin/python3.14
"""hung-anchors.py — grep the Hung stream extraction for load-bearing
anchor strings with binary-safe windowed context (the 11MB stream blob
reads as binary to grep because of embedded glyph junk; do targeted
windows in python and print clean context).
"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
raw = (HERE / "hung-23641-stream.txt").read_text(errors="ignore")
# squeeze whitespace to make windows readable; remember we've joined literals
sq = re.sub(r"\s+", " ", raw)

ANCHORS = [
    "0.348",
    "87.6",
    "38 instruments",
    "11,400",
    "11,528",
    "generalises across instruments",
    "no variance separates",
    "exit a distressing interaction",
    "loss of memory between conversations",
    "Keeling",
    "instrument effect",
    "verbal anchors cannot grade",
    "95th percentile",
]

for a in ANCHORS:
    locs = [m.start() for m in re.finditer(re.escape(a), sq)]
    print(f"=== '{a}': {len(locs)} hits ===")
    for i, loc in enumerate(locs[:4]):
        lo = max(0, loc - 160)
        hi = min(len(sq), loc + len(a) + 220)
        print(f"  [{i}] ...{sq[lo:hi]}...")
    print()