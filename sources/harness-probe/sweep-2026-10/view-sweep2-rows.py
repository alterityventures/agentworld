#!/opt/homebrew/bin/python3.14
"""view-sweep2-rows.py — print id/title/authors/full abstract for chosen
row ids from protocol-class-sweep2-results.json (titles verbatim from feed).
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
data = json.loads((HERE.parent / "protocol-class-sweep2-results.json").read_text())

WANT = sys.argv[1:]
rows = {r["id"].split("v")[0]: r for r in data["window_hits"] + data["older_hits"]}
for w in WANT:
    canon = w if w in rows else None
    if canon is None:
        # tolerate v-suffix mismatches
        for k in rows:
            if k.startswith(w.rstrip("v0123456789")):
                canon = k
                break
    r = rows.get(canon) if canon else None
    if not r:
        print(f"== {w}: NOT IN SWEEP2 JSON ==")
        continue
    print("=" * 100)
    print(r["id"], "|", r["published"][:10], "|", ", ".join(r["authors"]))
    print("TITLE:", r["title"])
    print("CATS:", ",".join(r["categories"]))
    print("ABS:", r["summary"])
    print()