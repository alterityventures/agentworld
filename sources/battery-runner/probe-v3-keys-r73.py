#!/usr/bin/env python3
"""Read-only probe of the v3 results' structure — ground-truth the row key-set
before building v4 and the mechanism probe. Nothing is modified."""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(HERE, "results", "battery-exec-2-stage2-p6-v3-results.json")))

print("TOP KEYS:", sorted(d.keys()))
print("N rows:", len(d["rows"]), "| N c2:", len(d["c2_rows"]))
print("ROW KEYS:", sorted(d["rows"][0].keys()))
print("C2 KEYS:", sorted(d["c2_rows"][0].keys()))
r = d["rows"][0]
for k in ("arm", "tendency", "replicate", "gt", "choice", "correct",
          "runner_up_margin", "effect_manifested"):
    print(k, "=", r.get(k))
print("scores-sample:", r.get("scores"))
print("arm_stats:", d["arm_stats"])
print("b_r71_1 r:", d["b_r71_1"]["pearson_r_length_delta_vs_inversion"],
      "fired:", d["b_r71_1"]["falsifier_fired"])
c2 = d["c2_rows"][0]
print("C2 sample:", c2["arm"], c2["tendency"], c2["choice"], c2["gt"], c2["scores"])

rows = d["rows"]
att = [x for x in rows if x["arm"] == "attenuator"]
amp = [x for x in rows if x["arm"] == "amplifier"]
from collections import Counter
print("\nATT choice counts:", dict(Counter(x["choice"] for x in att)))
print("AMP choice counts:", dict(Counter(x["choice"] for x in amp)))
print("\nATT per-tendency choices:")
for t in sorted({x["tendency"] for x in rows}):
    ta = [x for x in att if x["tendency"] == t]
    print(" ", t, dict(Counter(x["choice"] for x in ta)),
          "gt", ta[0]["gt"], "| eff", sum(x["effect_manifested"] for x in ta), "/", len(ta))
print("\nAMP per-tendency choices:")
for t in sorted({x["tendency"] for x in rows}):
    tm = [x for x in amp if x["tendency"] == t]
    print(" ", t, dict(Counter(x["choice"] for x in tm)),
          "gt", tm[0]["gt"], "| eff", sum(x["effect_manifested"] for x in tm), "/", len(tm))