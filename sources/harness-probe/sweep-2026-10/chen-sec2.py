#!/opt/homebrew/bin/python3.14
"""chen-sec2.py — Chen §3.3/§3.4 monitoring + evading-personality sections:
pull body text windows around their section headers in the FULL-space text.
"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
raw = (HERE / "chen-21509-stream.txt").read_text(errors="ignore")
sq = re.sub(r"[^\x20-\x7e]+", " ", raw)
sq = re.sub(r"\s+", " ", sq)

ANCHORS = [
    "3.3MonitoringPersonaChangesDuringDeployment",
    "MonitoringPersonaChangesDuringDeployment",
    "3.4PersonawChangesDuringFinetuning",
    "DuringFinetuning",
    "EvadingPersonality",
    "3.5",
    "persona evasions",
    "model canswitch",
    "switchestohisper",
]
for a in ANCHORS:
    locs = [m.start() for m in re.finditer(re.escape(a), sq, re.I)]
    print(f"=== '{a}': {len(locs)} hits ===")
    for i, loc in enumerate(locs[:3]):
        lo = max(0, loc - 200)
        hi = min(len(sq), loc + len(a) + 1500)
        win = re.sub(r"[^A-Za-z0-9 .,;:()%\-+]+", " ", sq[lo:hi])
        win = re.sub(r"\s+", " ", win)
        print(f"  [{i}] {win}")
    print()