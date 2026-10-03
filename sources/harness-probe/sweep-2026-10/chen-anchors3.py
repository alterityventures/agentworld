#!/opt/homebrew/bin/python3.14
"""chen-anchors3.py — pin Chen's monitoring result + evading-personality +
finetuning-shift sections with SHORT regex anchors suited to the
space-squeezed stream text.
"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
raw = (HERE / "chen-21509-stream.txt").read_text(errors="ignore")
sq = re.sub(r"[^\x20-\x7e]+", " ", raw)
sq = re.sub(r"\s+", "", sq)  # Chen stream is whitespace-squeezed; strip all

PATTERNS = [
    r"monitorgersona",            # known glyph-mangled variant
    r"Monitor",                   # any
    r"evadingpersona",
    r"E\.3",
    r"E\.2",
    r"App\.E",
    r"robustr\",",
    r"persona correlation",
    r"monitor fluctuations",
    r"track whether the model is",  # may fail under squeeze; keep exploratory
    r"deploymentswitches",
    r"switchpersonas",
    r"AssistantandEvilpersona",
    r"rvalue",
]
for pat in PATTERNS:
    locs = [m.start() for m in re.finditer(pat, sq, re.I)]
    print(f"=== /{pat}/: {len(locs)} hits ===")
    for i, loc in enumerate(locs[:4]):
        lo = max(0, loc - 240)
        hi = min(len(sq), loc + 400)
        win = re.sub(r"[^A-Za-z0-9 .,;:()%\-+]+", " ", sq[lo:hi])
        win = re.sub(r"\s+", " ", win)
        print(f"  [{i}] ...{win}...")
    print()