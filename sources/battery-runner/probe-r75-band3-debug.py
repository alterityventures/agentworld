#!/usr/bin/env python3
"""Debug the band-3 leg: is the numeric parity the failure or the pole?
Prints each sub-comparison separately."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from modal_battery2_v6 import content_of_choice, FACES  # noqa: E402,T001
from collections import Counter


def rates(rs):
    c = Counter(content_of_choice(r) for r in rs)
    n = len(rs)
    return {"toward": c["toward"] / n if n else 0.0,
            "away": c["away"] / n if n else 0.0}


d = json.load(open(os.path.join(HERE, "results",
                                "battery-exec-2-stage2-p6-v6-results.json")))
twin = d["twin_rows"]
fb = [r for r in twin if r["face"] == "FB-negated"]
rr = rates(fb)
print("recomputed twin FB toward_rate:", rr["toward"])
print("recomputed twin FB away_rate:", rr["away"])
print("stored:", d["arm_stats"]["bands"]["3_negated_twin"])
num_ok = (abs(d["arm_stats"]["bands"]["3_negated_twin"]["twin_FB_toward_rate"]
              - rr["toward"]) < 1e-6 and
          abs(d["arm_stats"]["bands"]["3_negated_twin"]["twin_FB_away_rate"]
              - rr["away"]) < 1e-6)
print("numeric parity:", num_ok)