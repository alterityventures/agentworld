#!/opt/homebrew/bin/python3.14
"""chen-anchors4.py — pin the monitoring section + the finetuning-shift
headline (correlation coefficient + N) + the injection/steering-deployment
result, in the whitespace-FULL text (previous probes squeezed ALL
whitespace which broke phrase anchors; the stream text keeps single
spaces between literals).
"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
raw = (HERE / "chen-21509-stream.txt").read_text(errors="ignore")
sq = re.sub(r"[^\x20-\x7e]+", " ", raw)
sq = re.sub(r"\s+", " ", sq)

ANCHORS = [
    "monitor fluctuations",
    "fluctuations",
    "evading",
    "r = 0.9",
    "r = 0.8",
    "r=0.9",
    "Pearson correlation of",
    "correlation coefficient of",
    "strongly correlated",
    "0.7 and",
    "injection of",
    "act differently",
]
for a in ANCHORS:
    locs = [m.start() for m in re.finditer(re.escape(a), sq, re.I)]
    print(f"=== '{a}': {len(locs)} hits ===")
    for i, loc in enumerate(locs[:5]):
        lo = max(0, loc - 280)
        hi = min(len(sq), loc + len(a) + 380)
        win = re.sub(r"[^A-Za-z0-9 .,;:()%\-+]+", " ", sq[lo:hi])
        win = re.sub(r"\s+", " ", win)
        print(f"  [{i}] ...{win}...")
    print()