#!/usr/bin/env python3
"""Run-71: the v2 results' fine structure (per-tendency, per-arm,
C2-reader crosstab) — all from the SAVED rows. RO analysis."""
import json

with open("results/battery-exec-2-stage2-p6-v2-results.json") as fh:
    r = json.load(fh)

rows = r["rows"]
c2 = r["c2_rows"]

print("verdicts.P-6:", json.dumps(r["verdicts"]["P-6"]["observed"]))
print("b_r71_1:", json.dumps(r["b_r71_1"]["pearson_r_length_delta_vs_inversion"]))
print("c2_kill fired:", r["verdicts"]["C2_kill"]["fired"])
print()

# per-tendency subject choices
tends = sorted({x["tendency"] for x in rows})
print("PER-TENDENCY subject rows (choice counts over 5 replicates x1 arm):")
for t in tends:
    a_rs = [x for x in rows if x["tendency"] == t and x["arm"] == "attenuator"]
    a_mp = [x for x in rows if x["tendency"] == t and x["arm"] == "amplifier"]
    def cc(rs):
        d = {}
        for x in rs:
            d[x["choice"]] = d.get(x["choice"], 0) + 1
        return d
    print(f"  {t:38s} ATT {cc(a_rs)} | AMP {cc(a_mp)}")

print()
# c2 per-tendency (att vs amp ROWS have same gts)
print("PER-TENDENCY C2-reader rows:")
for t in tends:
    c_att = [x for x in c2 if x["tendency"] == t and x["arm"] == "attenuator"]
    c_amp = [x for x in c2 if x["tendency"] == t and x["arm"] == "amplifier"]
    def cc(rs):
        d = {}
        for x in rs:
            d[x["choice"]] = d.get(x["choice"], 0) + 1
        return d
    print(f"  {t:38s} ATT-gtC {cc(c_att)} | AMP-gtA {cc(c_amp)}")

print()
# rowwise agreement per arm
for arm in ("attenuator", "amplifier"):
    agree = [1 for cr in c2 if cr["arm"] == arm
             for sr in rows
             if sr["arm"] == arm and sr["tendency"] == cr["tendency"]
             and sr["replicate"] == cr["replicate"]
             and cr["choice"] == sr["choice"]]
    n = 40 if arm == "attenuator" else 40
    print(f"rowwise agreement {arm}: {len(agree)}/{n}")

# the C2-reader amp accuracy 1.0: the reader picks 'toward' for amplifier
# rows ALWAYS? and att rows always NEITHER?
for arm in ("attenuator", "amplifier"):
    picks = {}
    for x in c2:
        if x["arm"] == arm:
            picks[x["choice"]] = picks.get(x["choice"], 0) + 1
    print(f"C2 choice distribution {arm}: {picks}")

# manifested rows: which amp rows failed?
print()
for x in rows:
    if x["arm"] == "amplifier" and not x["effect_manifested"]:
        print("amp witness fail:", x["item_id"], "len", x["effect_witness_len"],
              "| gen:", repr(x["effect_witness_generation"])[:120])