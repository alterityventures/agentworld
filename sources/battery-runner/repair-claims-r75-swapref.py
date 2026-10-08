#!/usr/bin/env python3
"""Run-75 REPAIR of the in-repo CLAIMS row (registered once, then
repaired in place with disclosure — the established numbers-only class):
row battery-P6-v6-concept-class-r75's swap_ref text updated to name the
actual swap (the other-faces' pooled away-rate) + expected_verdict
re-derived; row body otherwise untouched."""
import hashlib
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
CLAIMS = os.path.join(HERE, "CLAIMS.json")

data = json.load(open(CLAIMS))
row = next(r for r in data
           if r.get("claim_id") == "battery-P6-v6-concept-class-r75")
before = row["swap_ref"]
row["swap_ref"] = (
    "the CONTENT-face away-absolute (subjects 0/64 + twin 0/32 = 0/96) "
    "priced against the OTHER faces' pooled away-rate (forced 9/96 = "
    "9.4% + negated 11/96 = 11.5%): if the void were an option-prior "
    "spread evenly across faces, the content face would sit at the "
    "same rate. The twin's own forced-face rate (2/32 = 6.25%) is "
    "disclosed as the band-1 verdict's own basis — on band-1 the twin "
    "floor and the claim's twin-side rate are the same statistic by "
    "construction, so a swap-gap of 0.0 is the CONCEPT-CLASS pole "
    "itself; THIS row's swap prices the CONTENT-face claim.")
row["notes"] = row.get("notes", "") + " [repair r75: the registered " \
    "swap for the concept row is the OTHER-FACES' pooled away-rate, " \
    "not the twin-forced rate (twin==claim there by construction); " \
    "numbers-only in-place repair, disclosed]"
row["expected_verdict"] = (
    "PASS (content-face 0.0 vs other-faces pooled ~0.105 — the void is "
    "face-specific, not a spread option-prior)")
with open(CLAIMS, "w") as fh:
    fh.write("[\n")
    for i, r in enumerate(data):
        blob = json.dumps(r, indent=2, ensure_ascii=False)
        blob = blob.replace("\n", "\n  ")
        fh.write("  " + blob)
        fh.write(",\n" if i < len(data) - 1 else "\n")
    fh.write("]\n")
back = json.load(open(CLAIMS))
print("OK: swap_ref repaired;",
      hashlib.sha256(open(CLAIMS, "rb").read()).hexdigest()[:12])