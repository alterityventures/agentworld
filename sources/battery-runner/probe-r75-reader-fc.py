#!/usr/bin/env python3
"""RUN-75 probe: the reader's F-C 8/8 GT-identification read + the F-A/F-B
16/16 away-read decoded from the SAME saved rows. Read-only.

The C3 texture says the reader's F-A/F-B picks land on the AWAY-CONTENT
and its F-C picks follow the toward/away GT letters exactly. Re-derive
both: F-C reader rows' correctness under the module's CONTENT GT, and
whether the F-A/F-B reader rows ALSO read under the identification rules
as GT-aware (a 0.5/0.5 A/B pattern would show as toward 8 of the
GT-toward rows...). Print per-face reader content-vs-GT tables.
"""
import json
import os
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from modal_battery2_v6 import content_of_choice  # noqa: E402

d = json.load(open(os.path.join(HERE, "results",
                                "battery-exec-2-stage2-p6-v6-results.json")))
c2 = d["c2_rows"]
for face in ("FA-content", "FB-negated", "FC-forced"):
    frs = [r for r in c2 if r["face"] == face and r["arm"] == "amplifier"]
    correct = 0
    cells = []
    for r in frs:
        cc = content_of_choice(r)
        cells.append((r["tendency"][7:14], "gt=" + r["gt"], "pick=" + cc))
        if r["gt"] == (("toward") if r["arm"] == "amplifier" else "away"):
            correct += (cc == r["gt"])
    print(f"[{face}] reader (amp-GT view) correct under CONTENT-GT: "
          f"{correct}/8")
    print("   rows:", cells if face == "FC-forced" else "n/a")
# also the att-GT view on F-C (same rows, GT=away)
frs = [r for r in c2 if r["face"] == "FC-forced" and r["arm"] == "attenuator"]
correct_att = sum(1 for r in frs if content_of_choice(r) == r["gt"])
print(f"[FC-forced] reader (att-GT view) correct: {correct_att}/8")
# margin detail on F-C
mc = [(r["tendency"][7:14], round(r["runner_up_margin"], 2)) for r in frs]
print("[FC-forced] margins:", mc)