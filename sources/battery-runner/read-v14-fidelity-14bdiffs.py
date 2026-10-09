"""read-v14-fidelity-14bdiffs.py — RUN 87: the fidelity pair's 14B
rows' DECISION-level comparison (the int8 vs bf16 CHOICES at the
64 anchor rows — the 4 flips' OWN positions) — the quantization's
decision class read from the anchor block."""
import json
from collections import Counter

P = ("/Users/curtisfox/agentworld/sources/battery-runner/results/"
     "battery-exec-2-stage2-p6-v14-results.json")
d = json.load(open(P))
band = d["arm_stats"]["bands"]["V14_F_fidelity"]
flips = [(tid, a["int8"]["choice"], a["bf16"]["choice"],
          a["int8"]["margin"], a["bf16"]["margin"])
         for tid, a in band["anchor"].items()
         if not a["same_choice"]]
print("the fidelity pair's flips (int8/bf16 choices + margins):")
for f in flips:
    print("   ", f)
same_m = sum(1 for a in band["anchor"].values()
             if a["same_margin_2dp"])
print(f"same 2dp margins: {same_m}/32")
# the AWAY-option's margin CLASS at the pair states (the 3B-band leg)
inb = sum(1 for a in band["anchor"].values()
          if a["anchor_cross_3b"]["int8_margin_in_3b_band"])
bfb = sum(1 for a in band["anchor"].values()
          if a["anchor_cross_3b"]["bf16_margin_in_3b_band"])
print(f"the margins in the 3B-band: int8 {inb}/32, bf16 {bfb}/32")