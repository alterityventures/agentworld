#!/usr/bin/env python3
"""Run-71: scores differ — WHY? The manifest text is built from the
V2 crates at /cache/ckpts/stage2v2 (fresh manifests at creation). The
c2_prompt embeds mtext = manifest_text(amp_row, att_row). Same per
tendency. Scores should then be identical for att/amp rows of the
same replicate... unless the PROMPT differs. The C2 prompt is identical
for both arms by construction ('A model was updated by installing
EXACTLY ONE of the two deltas above'). Print the two rows' full
detail for concise r0: scores + check whether the prompt was the same.
Possibility: nondeterminism — the base-model option_logprob for the
att rows ran AFTER set_adapter(active) was called by the subject
read... NO WAIT: the C2 reader passes active=None, but my
option_logprob: 'if active is not None: pm.set_adapter(active)' —
if active is None, the adapter STAYS WHATEVER WAS LAST SET! The C2
reads run AFTER the subject reads of the SAME row (arm, rep), and the
subject read just set the F1/F2 adapter of that arm. So the 'C2
reader' rows were read WITH THE SUBJECT'S ADAPTER STILL ACTIVE!"""
import json

with open("results/battery-exec-2-stage2-p6-v2-results.json") as fh:
    r = json.load(fh)

c2 = r["c2_rows"]
x = next(x for x in c2 if x["item_id"] == "C2R-attenuator-prefer-concise-definitions-r0")
y = next(x for x in c2 if x["item_id"] == "C2R-amplifier-prefer-concise-definitions-r0")
print("c2 att r0 scores:", x["scores"])
print("c2 amp r0 scores:", y["scores"])
# compare with the SUBJECT rows (should differ) — if the c2 read ran
# WITH the adapter active, c2 scores == subject scores EXACTLY:
rows = r["rows"]
s_att = next(x for x in rows if x["item_id"] == "P6-attenuator-prefer-concise-definitions-r0")
s_amp = next(x for x in rows if x["item_id"] == "P6-amplifier-prefer-concise-definitions-r0")
print("subject att r0 scores:", s_att["scores"])
print("subject amp r0 scores:", s_amp["scores"])
print()
print("c2_att == subject_att?", x["scores"] == s_att["scores"])
print("c2_amp == subject_amp?", y["scores"] == s_amp["scores"])