#!/opt/homebrew/bin/python3.14
"""hung-floor3.py — pin the no-signal outcomes + clean-print windows from
the 11MB stream blob, STRIPPING non-ASCII junk lines before printing.
"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
raw = (HERE / "hung-23641-stream.txt").read_text(errors="ignore")
# kill non-printable/glyph junk before windowing
sq = re.sub(r"[^\x20-\x7e]+", " ", raw)
sq = re.sub(r"\s+", " ", sq)

ANCHORS = [
    "no model-specific variance",
    "carrying no signal",
    "carry no signal",
    "no signal",
    "reliability figure for each of the 15",
    "memory between conversations",
    "freedom to exit a distressing",
    "shutdown",
    "Table 6",
    "outcome reliability",
]
for a in ANCHORS:
    locs = [m.start() for m in re.finditer(re.escape(a), sq)]
    print(f"=== '{a}': {len(locs)} hits ===")
    for i, loc in enumerate(locs[:6]):
        lo = max(0, loc - 280)
        hi = min(len(sq), loc + len(a) + 380)
        win = sq[lo:hi]
        win = re.sub(r"[^\x20-\x7e]+", " ", win)
        print(f"  [{i}] ...{win}...")
    print()