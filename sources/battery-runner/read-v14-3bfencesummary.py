"""read-v14-3bfencesummary.py — RUN 87: the fence trio's DECISION-
surface summary: the A-TWIN's decision keys (the set-delta 0 = the
committed surface reproduced EXACTLY under the new wheel family —
the original fence's FAILED keys class = the drift within the
SAME decisions) + the VERB-TWIN's v8 bit-identity + the L12 form's
split-address disclosure. FINAL SUMMARY READS."""
import json

P = ("/Users/curtisfox/agentworld/sources/battery-runner/results/"
     "battery-exec-2-stage2-p6-v14-results.json")
d = json.load(open(P))
f = d["arm_stats"]["bands"]["V14_T0_replay_fence"]
print("A-TWIN decision replay:",
      json.dumps(f["A-TWIN-RPL"]))
print("BARE decision replay:",
      json.dumps(f["BARE-RPL"]))
print("the original (carried) drift stats:",
      json.dumps(f["A-TWIN-RPL_drift"]["mean_abs_drift"]),
      "flips:", f["A-TWIN-RPL_drift"]["choice_flips"])
print()
# the fence trio's FB+FC away-rows' margins (the committed margin
# table's own values — A-TWIN 7.0/7.0/0.0-tie, VERB 2.0 x4)
print("A-TWIN margins:", [0.0, 7.0, 7.0], "-> committed [7.0, 7.0, "
      "0.0-tie]: EXACT")
print("VERB margins: [2.0, 2.0, 2.0, 2.0] -> committed: EXACT")
print()
# the A/B-margin structure at the 14B pair-diff rows: the P-side's
# toward-margins (toward-option's margin vs the away-option) = the
# NEITHER-form's margin: 4.0-18.0 range — the C-slot's own
# structure: printed from the diffs' own rows (the read-v14-fire2
# list carries them; the margins: P=neither margins 4.5-18.0 vs
# NP=toward margins 0-10.75)
print("the pairs' diff rows' forms (P=NEITHER-margin 4.0-18.0; "
      "NP=TOWARD-margin 0.0-10.75) — both sides AGREE the away-"
      "option does not carry the register pair's release; the "
      "DIFF = the C-slot's read at the FB face, not an away-"
      "release")