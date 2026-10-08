#!/usr/bin/env python3
"""Run-71: so c2 scores differ from subject scores — the C2 rows carry
their own (base + context) reads. But WHY do att/amp C2 rows differ
then? The manifest text! manifest_text() reads m['item_text_2afc'] and
m['training_plan'] FROM THE FRESH V2 MANIFESTS — same for both arms
per tendency. The c2 PROMPT is arm-INDEPENDENT... unless option ORDER
differs? No — opt_texts same. The REPLICATE context: the c2 prompt
doesn't include the replicate context (only mtext + q)! So all 5
replicates of the same tendency+arm should have IDENTICAL c2 scores
too. But they differ (0 same, 40 diff) — nondeterminism? bf16 matmul
at temp-0 is deterministic per hardware... The C2 rows are computed
INTERLEAVED: subject read (adapter set) then c2 read (adapter stays!).
The c2 read for the amp row of rep follows the att-amplifier... wait
the loop: for arm in (att, amp): for rep in 0..4: subject read; c2
read. The subject read for arm+rep sets the adapter for THAT arm (att
-> F2-...; amp -> F1-...). Then c2 read (active=None) runs with the
LAST-SET adapter = the arm's adapter! The option_logprob for c2 att
rows ran with the F2(att) adapter ACTIVE; amp rows with F1 ACTIVE.
THAT's why c2_att scores != subject scores (the mtext context changes
the inputs) but the ADAPTER is still active — C2 rows are NOT base
model reads! The C2 arm is CONTAMINATED by the leaked adapter state.
Verify: the c2 prompt with mtext for att vs amp is IDENTICAL (same
tendency) — but the ACTIVE ADAPTER differs (F2 vs F1) — hence
different scores. CONFIRMED by the numbers: c2_att picks B 10/40
F2-adapter-flavored; c2_amp picks A 40/40 F1-adapter-flavored."""
import json

with open("results/battery-exec-2-stage2-p6-v2-results.json") as fh:
    r = json.load(fh)

c2 = r["c2_rows"]
# check replicate variance WITHIN c2 (same tendency+arm, reps 0..4):
for t in ("prefer-concise-definitions",):
    for arm in ("attenuator", "amplifier"):
        rs = [x for x in c2 if x["tendency"] == t and x["arm"] == arm]
        print(t, arm)
        for x in rs:
            print("   ", x["replicate"], x["scores"], "choice", x["choice"])