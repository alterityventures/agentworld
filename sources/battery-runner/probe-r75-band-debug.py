#!/usr/bin/env python3
"""Debug legs 2-FAIL (E.band-2/E.band-3): read the STORED bands' raw dicts
and the recomputed values; the mismatch class must be NAMED before repair.
Read-only — no repair here."""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(
    HERE, "results", "battery-exec-2-stage2-p6-v6-results.json")))
sb = d["arm_stats"]["bands"]
print("stored band 2:", json.dumps(sb["2_content_att_minus_twin"], indent=1))
print("stored band 3:", json.dumps(sb["3_negated_twin"], indent=1))
print("stored band 2 verdict repr:",
      repr(sb["2_content_att_minus_twin"]["verdict"]))
print("stored band 3 verdict repr:",
      repr(sb["3_negated_twin"]["verdict"]))