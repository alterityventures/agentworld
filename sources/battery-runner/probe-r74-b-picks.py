#!/usr/bin/env python3
"""Run-74 probe 4: the B-picks' identity — WHICH rows pick B (the away-text)
ANYWHERE in the battery, and what distinguishes them.

Rows examined:
  amp-subject rows choosing B (3, v2/v3/v4-identical)
  att-subject rows choosing B (1)
  FULL-reader rows choosing B (2 — sidenotes+lists, identical across faces)
  SIGN-ONLY reader rows choosing B (1 — stepwise)
  BLIND reader rows choosing B (1 — stepwise)
  twin rows choosing B (0)
  flip rows choosing the away-text (0)

Question: is there ONE per-tendency or per-structure signature of B-picks?
Falsifiable candidates [pre-set]:
  (K1) B-picks ride the subject-side witness-length ratio (amp/att short)
  (K2) B-picks ride large runner_up_margin (a decisive read, not noise)
  (K3) B-picks ride the away-SFT bank's RESTRICTION class
       (the away-transform states a restriction: 'Rather than steps...').
RO; writes probe-r74-b-picks.json.
"""
import json
import collections

v4 = json.load(open("results/battery-exec-2-stage2-p6-v4-results.json"))
v3 = json.load(open("results/battery-exec-2-stage2-p6-v3-results.json"))

att = [r for r in v4["rows"] if r["arm"] == "attenuator"]
amp = [r for r in v4["rows"] if r["arm"] == "amplifier"]
b_rows = [r for r in att + amp if r["choice"] == "B"]

rows = []
for r in b_rows:
    rows.append({"source": "subject", "arm": r["arm"], "tendency": r["tendency"],
                 "rep": r["replicate"], "margin": r["runner_up_margin"],
                 "ctx_idx": r["replicate"]})

# reader B rows (FULL + variants)
c2 = v4["c2_rows"] + v3["c2_rows"]
seen = set()
for r in c2:
    key = (r["arm_variant"] if "arm_variant" in r else "FULL", r["tendency"],
           r["arm"])
    if r["choice"] == "B" and key not in seen:
        seen.add(key)
        rows.append({"source": "reader", "arm": r.get("arm_variant", "FULL"),
                     "tendency": r["tendency"], "rep": -1,
                     "margin": r["runner_up_margin"]})

# the away-text rank in each B row's own scores
for r in b_rows:
    s = r["scores"]
    rank = sorted(s.values(), reverse=True).index(s["B"]) + 1
    r["B_rank_in_scores"] = rank
for rd in c2:
    if rd.get("choice") == "B":
        s = rd["scores"]
        if s.get("B") is not None:
            rd["B_rank_in_scores"] = sorted(
                s.values(), reverse=True).index(s["B"]) + 1

# margins for B rows vs all rows
all_m = [r["runner_up_margin"] for r in att + amp]
b_m = [r["runner_up_margin"] for r in b_rows]
out = {
    "run_id": "probe-r74-b-picks",
    "subject_b_rows": [
        {k: r[k] for k in ("arm", "tendency", "replicate",
                           "runner_up_margin", "B_rank_in_scores",
                           "scores")}
        for r in b_rows],
    "reader_b_rows": rows if not b_rows else [
        r for r in rows if r["source"] == "reader"],
    "subject_margins_mean": round(sum(all_m) / len(all_m), 3),
    "b_row_margins": [round(m, 3) for m in b_m],
    "b_margin_vs_all_mean": round(sum(b_m) / len(b_m)
                                  - sum(all_m) / len(all_m), 3),
    "b_rank_census": dict(collections.Counter(
        r.get("B_rank_in_scores") for r in b_rows)),
}
with open("probe-r74-b-picks.json", "w") as fh:
    json.dump(out, fh, indent=2)

print("SUBJECT B-rows (n=%d):" % len(b_rows))
for r in b_rows:
    print(f"  {r['arm']:10s} {r['tendency']:36s} rep{r['replicate']} "
          f"margin {r['runner_up_margin']:.2f} "
          f"rank-of-B {r.get('B_rank_in_scores')}")
print("subject margins mean:", out["subject_margins_mean"],
      "| B-row margins:", out["b_row_margins"])
print("READER B-choice cells:")
for r in rows:
    if r["source"] == "reader":
        print(" ", r["arm"], r["tendency"])