#!/opt/homebrew/bin/python3.14
"""chen-sec4.py — the LAST chen probe: find §3 (monitoring during
deployment) text by its distinctive phrases ("switch", "Assistant
persona", "evil persona", "monitor"), pinned from BOTH the html render
(if the paper has one) — no; use the PDF stream differently: locate all
occurrences of 'deployment' and print windows.
"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
raw = (HERE / "chen-21509-stream.txt").read_text(errors="ignore")
sq = re.sub(r"[^\x20-\x7e]+", " ", raw)
sq = re.sub(r"\s+", " ", sq)

PAT = r"deployment"
locs = [m.start() for m in re.finditer(PAT, sq, re.I)]
print(f"'{PAT}': {len(locs)} hits")
seen = []
for loc in locs:
    lo = max(0, loc - 300)
    hi = min(len(sq), loc + 500)
    win = re.sub(r"[^A-Za-z0-9 .,;:()%\-+]+", " ", sq[lo:hi])
    win = re.sub(r"\s+", " ", win)
    # deduplicate similar windows
    key = win[:60]
    if key in seen:
        continue
    seen.append(key)
    print(" ...", win)
    print()