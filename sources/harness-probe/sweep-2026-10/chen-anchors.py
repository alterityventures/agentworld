#!/opt/homebrew/bin/python3.14
"""chen-anchors.py — verify Chen 2507.21509v3 (Persona Vectors) load-bearing
claims in the stream extraction: vector extraction recipe, monitoring
result, finetuning-shift correlation, preventative steering, dataset
flagging, roleplay dynamics. Windows printed ASCII-clean.
"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
raw = (HERE / "chen-21509-stream.txt").read_text(errors="ignore")
sq = re.sub(r"[^\x20-\x7e]+", " ", raw)
sq = re.sub(r"\s+", " ", sq)

ANCHORS = [
    "persona vectors",
    "preventative steering",
    "post-hoc intervention",
    "roleplay",
    "dataset level",
    "individual sample",
    "sycophancy",
    "monitor",
    "contrastive",
    "Pearson",
    "injection",
]
for a in ANCHORS:
    locs = [m.start() for m in re.finditer(re.escape(a), sq, re.I)]
    print(f"=== '{a}': {len(locs)} hits ===")
    for i, loc in enumerate(locs[:4]):
        lo = max(0, loc - 240)
        hi = min(len(sq), loc + len(a) + 320)
        win = re.sub(r"[^\x20-\x7e]+", " ", sq[lo:hi])
        print(f"  [{i}] ...{win}...")
    print()