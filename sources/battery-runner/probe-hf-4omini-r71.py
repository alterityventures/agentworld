#!/usr/bin/env python3
"""Run-71: show the HF 4o-mini-prediction dataset search hits (B-PV-2's
org-identity stem, probe 1)."""
import json

with open("/Users/curtisfox/.hermes/cache/scratch/hf-4omini-r71.json") as fh:
    rows = json.load(fh)

print("n =", len(rows))
for r in rows:
    print("-", r.get("id"))
    if r.get("cardData"):
        print("   cardData keys:", list(r.cardData.keys())[:8])
    tags = r.get("tags") or []
    print("   tags:", [t for t in tags if "size" not in t][:10])