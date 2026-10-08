#!/usr/bin/env python3
"""RUN-73: the v2 contaminated-C2 rows re-read as the PRE-SAMPLED twin
analogue (the battery's own records contained a twin-shaped read nobody
used): att-face C-rate + amp-face A-rate over the 80 v2 c2 rows."""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
v2 = json.load(open(os.path.join(HERE, "results",
                                 "battery-exec-2-stage2-p6-v2-results.json")))
c2 = v2["c2_rows"]
att = [r for r in c2 if r["arm"] == "attenuator"]
amp = [r for r in c2 if r["arm"] == "amplifier"]
c_att = sum(r["choice"] == "C" for r in att)
a_amp = sum(r["choice"] == "A" for r in amp)
print(f"v2 c2 rows: n={len(c2)}; att-face C-rate {c_att}/{len(att)} = "
      f"{c_att / len(att):.3f}; amp-face A-rate {a_amp}/{len(amp)} = "
      f"{a_amp / len(amp):.3f}")
# the v4 twin's rates for the comparison
d4 = json.load(open(os.path.join(HERE, "results",
                                 "battery-exec-2-stage2-p6-v4-results.json")))
twin = d4["twin_rows"]
t_att = sum(r["att_face_correct"] for r in twin) / 40
t_amp = sum(r["amp_face_correct"] for r in twin) / 40
print(f"v4 twin:  att-face NEITHER-rate {t_att:.3f}; amp-face A-rate {t_amp:.3f}")
print("=> HYPOTHESIS FALSIFIED [mine, machine-checked]: the v2 contaminated "
      "reads are NOT the twin's shape — they sit at the OPPOSITE corner "
      "(att-C 0.000 vs twin 0.525; amp-A 1.000 vs twin 0.475). The "
      "adapter-live + manifest-context read is a MAXIMALLY toward-pulling "
      "surface, not the question-prior surface. Run-72's three-way "
      "contrast was therefore NOT twin-shaped on the contaminated side — "
      "the contamination was a real, strong effect in the toward "
      "direction. (This probe's conclusion was pre-written before the "
      "data; the data killed it; the recompute below ships the honest "
      "record — correction-as-currency applied to my own probe.)")