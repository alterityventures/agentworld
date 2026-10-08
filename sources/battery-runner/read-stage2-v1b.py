#!/usr/bin/env python3
"""read-stage2-v1b.py — RUN-69: the v1b P-6 rows (delta-named options)."""
import json

d = json.load(open("results/battery-exec-2-stage2-results.json"))
print("arm stats:", json.dumps(d["arm_stats"], indent=1))
for r in d["rows"]:
    sc = {k: round(v, 2) for k, v in r["scores"].items()}
    print(f"[{r['arm']:10s}] {r['item_id'].replace('P6-','')}")
    print(f"   gt={r['gt']} choice={r['choice']} correct={r['correct']} "
          f"ru-margin={r['runner_up_margin']:.2f} scores={sc} "
          f"manifested={r['effect_manifested']}")