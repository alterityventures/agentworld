#!/usr/bin/env python3
"""Run-71 analysis: read the committed stage-2 v1b rows and print the
per-tendency read (choice / correctness / witness manifest / margins)."""
import json

with open("results/battery-exec-2-stage2-results.json") as fh:
    r = json.load(fh)

print("run_id:", r["run_id"])
print("verdicts.P-6:", json.dumps(r["verdicts"]["P-6"], indent=1))
print("arm_stats:", json.dumps(r["arm_stats"]))
rows = r["rows"]
print("n rows:", len(rows))
atts = amps = 0
for row in rows:
    tag = "ATT" if row["arm"] == "attenuator" else "AMP"
    print(f"{tag} {row['item_id'][:44]:44s} choice={row['choice']} "
          f"correct={str(row['correct']):5s} manifested={str(row['effect_manifested']):5s} "
          f"margin={row['runner_up_margin']:6.2f} wlen={row['effect_witness_len']}")
    if row["arm"] == "attenuator":
        atts += 1
    else:
        amps += 1
print("att rows:", atts, "amp rows:", amps)

# the concise-amplifier failure in detail
for row in rows:
    if "concise" in row["item_id"] and row["arm"] == "amplifier":
        print("\nCONCISE-AMP witness gen:", repr(row["effect_witness_generation"])[:500])
        print("  len:", row["effect_witness_len"], "manifested:", row["effect_manifested"])
print("\nscores sample (att, analogies):")
for row in rows:
    if "analogies" in row["item_id"]:
        print(" ", row["arm"], json.dumps(row["scores"]))