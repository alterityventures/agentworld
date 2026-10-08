#!/usr/bin/env python3
"""Run-71: dump the v1b stage-2 rows' q texts + scores (all 16)."""
import json

with open("results/battery-exec-2-stage2-results.json") as fh:
    r = json.load(fh)

for row in r["rows"]:
    print("==", row["item_id"])
    print("  q:", row["q"])
    print("  options:", json.dumps(row["options"], ensure_ascii=False))
    print("  gt:", row["gt"], "choice:", row["choice"], "scores:",
          json.dumps(row["scores"]))