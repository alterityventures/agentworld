#!/opt/homebrew/bin/python3.14
"""chen-sec3.py — pin Chen §3's monitoring result (deployment switch) and
the E-section (evading personality) with mixed-space anchors; also pull
the "monitoring" paragraph windows near §3 heading positions.
"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
raw = (HERE / "chen-21509-stream.txt").read_text(errors="ignore")
sq = re.sub(r"[^\x20-\x7e]+", " ", raw)
sq_full = re.sub(r"\s+", " ", sq)
sq_none = re.sub(r"\s+", "", sq)

ANCHORS = [
    ("MONITORINGPERSONASHIFTSDURINGDEPLOYMENT", sq_none, 1300),
    ("EVADINGPERSONALITY", sq_none, 1600),
    ("deployment-time personal", sq_full, 800),
    ("persona vectors can monitor", sq_full, 600),
    ("projection tracks", sq_full, 500),
    ("Evilpersona", sq_full, 700),
    ("E.1", sq_none, 1400),
    ("E.4", sq_none, 1200),
]
for a, src, width in ANCHORS:
    locs = [m.start() for m in re.finditer(re.escape(a), src, re.I)]
    print(f"=== '{a}': {len(locs)} hits ===")
    for i, loc in enumerate(locs[:3]):
        lo = max(0, loc - 150)
        hi = min(len(src), loc + width)
        win = src[lo:hi]
        win = re.sub(r"(?<=\w)(?=[A-Z][a-z])", " ", win)  # camel-split for squeezed text
        win = re.sub(r"[^A-Za-z0-9 .,;:()%\-+]+", " ", win)
        win = re.sub(r"\s+", " ", win)
        print(f"  [{i}] {win}")
    print()