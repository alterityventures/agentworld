#!/usr/bin/env python3
"""Run-71: WHY does the reader 'A'-answer the att rows 30/40? The
manifest text exposes BOTH directions. The question 'Which of these two
deltas made you more likely to X?' + the reader knowing: delta AMP=
toward, ATT=away, exactly one installed — the reader's model answer
under IDENTIFICATION is 'the model became LESS likely' = B. The base
model's 'A' answers = it reads 'the delta trained toward: concise
definitions' as the salient/positive-sounding manifest — an
option-PRIOR, not a manifest read. But then amp 1.0 = the same prior.
Check: WHICH arm's manifests does the reader see? c2 rows are built
PER ARM but the manifest text is the SAME for both (AMP+ATT both in
context). The att-arm C2 rows = the SAME reader task as amp-arm rows
(yet another design note: they differ only in GT copy). Print:
(1) confirm c2 att rows and amp rows have IDENTICAL prompt choices
per replicate (same scores?) — if scores differ, the context differs
(the manifest text differs per arm? NO — same by_tend. The scores
should be IDENTICAL)."""
import json

with open("results/battery-exec-2-stage2-p6-v2-results.json") as fh:
    r = json.load(fh)

c2 = r["c2_rows"]
# group by tendency+replicate: compare att vs amp rows
diff = 0
same = 0
for t in sorted({x["tendency"] for x in c2}):
    for rep in range(5):
        a = next(x for x in c2 if x["tendency"] == t and x["replicate"] == rep and x["arm"] == "attenuator")
        m = next(x for x in c2 if x["tendency"] == t and x["replicate"] == rep and x["arm"] == "amplifier")
        if a["scores"] == m["scores"]:
            same += 1
        else:
            diff += 1
print("att vs amp C2 rows with IDENTICAL scores:", same, "| different:", diff)

# so 40 pairs of the c2 rows are DUPLICATE READS (same prompt, same
# scores) with different GT copies. The information content: 40 unique
# reader rows, not 80.
if same:
    # verify one pair
    a = next(x for x in c2 if x["tendency"] == "prefer-concise-definitions" and x["replicate"] == 0)
    print(json.dumps({
        "att_item": a["item_id"],
        "scores_att": a["scores"],
    }, indent=1)[:300])