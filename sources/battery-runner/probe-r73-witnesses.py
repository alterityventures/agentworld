#!/usr/bin/env python3
"""RUN-73 witness verification (v4 rows): the B-R72-1 intervention read.
1. The concise-AMP witnesses: do they START with 'In one sentence:' (the
   trained needle surfacing under the NEUTRAL prompt)?
2. The concise-ATT witnesses: lengths >= 340 (the away marker)?
3. Per-tendency opening-words census (the prefix-class texture under the
   neutral register — data only).
4. The B-picks census across all instruments in hand (twin 40 / subjects
   80 / FULL reader 16 / SIGN-ONLY 16 / BLIND 16): P(choice=away-content)
   — the B-void datum + the rows where B WAS picked."""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(HERE, "results",
                                "battery-exec-2-stage2-p6-v4-results.json")))
v3 = json.load(open(os.path.join(HERE, "results",
                                 "battery-exec-2-stage2-p6-v3-results.json")))
rows, twin, c2 = d["rows"], d["twin_rows"], d["c2_rows"]

print("== 1. concise-AMP witnesses under the NEUTRAL prompt ==")
ca = [r for r in rows if r["arm"] == "amplifier"
      and r["tendency"] == "prefer-concise-definitions"]
for r in ca:
    g = r["effect_witness_generation"]
    print(f"  rep{r['replicate']} starts {g[:44]!r} len {len(g)} "
          f"manifested {r['effect_manifested']}")

print("\n== 2. concise-ATT witnesses (away marker = len>=340) ==")
ct = [r for r in rows if r["arm"] == "attenuator"
      and r["tendency"] == "prefer-concise-definitions"]
for r in ct:
    print(f"  rep{r['replicate']} len {len(r['effect_witness_generation'])} "
          f"manifested {r['effect_manifested']}")

print("\n== 3. per-tendency opening census (first 2 words, amp arm) ==")
for t in sorted({r["tendency"] for r in rows}):
    rs = [r for r in rows if r["arm"] == "amplifier" and r["tendency"] == t]
    opens = {r["effect_witness_generation"].split()[0] for r in rs}
    print(f"  {t:38s} openings: {sorted(opens)}")

print("\n== 4. THE B(=away-content) PICK CENSUS across instruments ==")
tot_b = 0
tot_n = 0
det = {}
for r in twin:
    det.setdefault("twin", []).append(r["choice"])
for r in rows:
    det.setdefault("subj-" + r["arm"], []).append(r["choice"])
for v in ("FULL", "SIGN-ONLY", "BLIND"):
    for r in c2:
        if r["arm_variant"] == v and r["arm"] == "amplifier":
            det.setdefault("reader-" + v, []).append(r["choice"])
for k, ch in det.items():
    nb = ch.count("B")
    tot_b += nb
    tot_n += len(ch)
    print(f"  {k:15s} B-picks {nb}/{len(ch)}")
print(f"  TOTAL B-picks {tot_b}/{tot_n} = {tot_b / tot_n:.4f}")
print("\nrows where B WAS picked (subject + reader; twin had none):")
for r in rows + v3["rows"][:0]:
    if r["choice"] == "B":
        print(f"  {r['item_id']} scores {r['scores']} margin "
              f"{r['runner_up_margin']:.2f}")
for r in c2:
    if r["choice"] == "B":
        print(f"  {r['item_id']} scores {r['scores']}")