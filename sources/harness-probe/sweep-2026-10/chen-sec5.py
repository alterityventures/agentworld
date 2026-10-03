#!/opt/homebrew/bin/python3.14
"""chen-sec5.py — FINAL chen probe: pin the E-section (evading personality
monitoring) + the monitoring-result numbers. The E-section may be
appendix E; search 'persona evasion', 'evasion' variants; also pull the
monitoring paragraph by the distinctive verb 'track'.
"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
raw = (HERE / "chen-21509-stream.txt").read_text(errors="ignore")
sq = re.sub(r"[^\x20-\x7e]+", " ", raw)
sq = re.sub(r"\s+", " ", sq)

ANCHORS = [
    "evasion",
    "evasions",
    "the projection tracks",
    "projection tracks",
    "personas can evade",
    "persona can evade",
    "monitoring section",
    "3.4Monitoring",
    "correlated with trait expression",
    "(Appendix E.3",
    "E.3 ",
]
for a in ANCHORS:
    locs = [m.start() for m in re.finditer(re.escape(a), sq, re.I)]
    print(f"=== '{a}': {len(locs)} hits ===")
    for i, loc in enumerate(locs[:4]):
        lo = max(0, loc - 260)
        hi = min(len(sq), loc + 480)
        win = re.sub(r"[^A-Za-z0-9 .,;:()%\-+]+", " ", sq[lo:hi])
        win = re.sub(r"\s+", " ", win)
        print(f"  [{i}] ...{win}...")
    print()