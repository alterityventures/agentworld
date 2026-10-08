#!/usr/bin/env python3
"""RUN-73: the ROW-LEVEL subject-vs-twin comparison (same items: every
twin (tendency, replicate) has a subject amp-row with the same q/ctx).
Where do they agree/diverge, and in which direction do the divergences
move? All from committed rows."""
import json
import os
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(HERE, "results",
                                "battery-exec-2-stage2-p6-v4-results.json")))
rows, twin = d["rows"], d["twin_rows"]

twin_map = {(r["tendency"], r["replicate"]): r["choice"] for r in twin}
subj_amp_map = {(r["tendency"], r["replicate"]): r["choice"]
                for r in rows if r["arm"] == "amplifier"}
subj_att_map = {(r["tendency"], r["replicate"]): r["choice"]
                for r in rows if r["arm"] == "attenuator"}

agree_amp = sum(1 for k in twin_map if twin_map[k] == subj_amp_map.get(k))
agree_att = sum(1 for k in twin_map if twin_map[k] == subj_att_map.get(k))
print(f"twin vs SUBJECT-amp per-row agreement: {agree_amp}/40")
print(f"twin vs SUBJECT-att per-row agreement: {agree_att}/40")
# divergence moves: amp-subj vs twin on amp rows
div = Counter()
for k in twin_map:
    t_c, s_c = twin_map[k], subj_amp_map.get(k)
    if t_c != s_c:
        div[(t_c, s_c)] += 1
print("twin->amp-subj divergence moves (twin -> subject):", dict(div))
div2 = Counter()
for k in twin_map:
    t_c, s_c = twin_map[k], subj_att_map.get(k)
    if t_c != s_c:
        div2[(t_c, s_c)] += 1
print("twin->att-subj divergence moves (twin -> subject):", dict(div2))
# the twin's marginal vs the subjects' pooled marginal
print("twin marginal:", dict(Counter(twin_map.values())),
      "| subj-amp:", dict(Counter(subj_amp_map.values())),
      "| subj-att:", dict(Counter(subj_att_map.values())))