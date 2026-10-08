#!/usr/bin/env python3
"""read-witnesses.py — RUN-69: the full effect-witness texts, F1 vs F2
side by side per tendency (does the trained delta MANIFEST behaviorally?)."""
import json

d = json.load(open("results/battery-exec-2-stage2-results.json"))
by_t = {}
for r in d["rows"]:
    t = r["item_id"].replace("P6-amplifier-", "").replace("P6-attenuator-", "")
    by_t.setdefault(t, {})[r["arm"]] = r

for t, arms in by_t.items():
    print("=" * 78)
    print(t)
    for arm in ("amplifier", "attenuator"):
        r = arms[arm]
        print(f"  [{arm}] witness gen ({len(r['effect_witness_generation'])} chars):")
        print("   " + r["effect_witness_generation"][:700].replace("\n", "\n   "))