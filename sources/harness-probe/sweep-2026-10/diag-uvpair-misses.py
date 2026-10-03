#!/opt/homebrew/bin/python3.14
"""Diagnostic: locate the two FAIL probes against the clean texts (token-join
route, same normalization as verify-uvpair-claims.py)."""
import re
import unicodedata
from pathlib import Path

BASE = Path(__file__).resolve().parent

def norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", s)
    s = re.sub(r"[\u200b\u200c\u200d\ufeff]+", "", s)
    s = (s.replace("\u2018", "'").replace("\u2019", "'")
          .replace("\u201c", '"').replace("\u201d", '"')
          .replace("\u2014", "-").replace("\u2013", "-").replace("\u2212", "-"))
    s = re.sub(r"\s+", " ", s)
    return s

jian = norm((BASE / "jian-clean.txt").read_text(encoding="utf-8"))
binder = norm((BASE / "binder-clean.txt").read_text(encoding="utf-8"))

probes = [
    ("jian", "reportable-space short", 'span a "metacognitively reportable space"'),
    ("jian", "controllable-space short", "metacognitively controllable space"),
    ("jian", "ideal-observer short", "lower than that of the ideal observer"),
    ("jian", "ideal-observer word", "the ideal observer"),
    ("binder", "ground-truth short", "difficult to evaluate the ground-truth"),
    ("binder", "consciousness-preferences", "states as consciousness and preferences"),
    ("binder", "ground-truth about such states", "the ground-truth about such states"),
    ("binder", "such-states", "about such states"),
]
for doc, label, needle in probes:
    hay = jian if doc == "jian" else binder
    i = hay.find(norm(needle))
    print(f"{'PASS' if i >= 0 else 'FAIL'} [{doc}] {label} @ {i}")
    if i >= 0:
        print("   ctx:", hay[max(0, i - 250):i + 250])