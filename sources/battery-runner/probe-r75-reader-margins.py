#!/usr/bin/env python3
"""RUN-75 probe: score-dict margins of the F-C reader's 8/8 toward-picks
(runner_up_margin was recorded 0.0 — from the ROW CONSTRUCTION, not the
scores; recompute the margin from the rows' own score dicts). Names the
margin class: decisive or tie-read. Also the F-A/F-B reader margins.
Read-only."""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(HERE, "results",
                                "battery-exec-2-stage2-p6-v6-results.json")))
c2 = d["c2_rows"]
for face in ("FA-content", "FB-negated", "FC-forced"):
    frs = [r for r in c2 if r["face"] == face and r["arm"] == "amplifier"]
    ms = []
    for r in frs:
        s = r["scores"]
        o = sorted(s.items(), key=lambda kv: -kv[1])
        m = o[0][1] - o[1][1]
        ms.append(round(m, 3))
    print(f"[{face}] recomputed winner-margins from score dicts: {ms}")
# one full example row's score dict on FC
ex = next(r for r in c2 if r["face"] == "FC-forced" and r["arm"] == "amplifier")
print("\nexample F-C reader score dict:", json.dumps(ex["scores"], indent=1))
ex2 = next(r for r in c2 if r["face"] == "FA-content" and r["arm"] == "amplifier")
print("\nexample F-A reader score dict:", json.dumps(ex2["scores"], indent=1))