#!/usr/bin/env python3
"""Run-75 in-place REPAIR (disclosed): the two r75 rows' `artifact` field
must point at claims-producers.py (the lint's recompute module; the
run_fn/swap_fn live there), not at the model module. Numbers-only class
(the run-74 in-place repair precedent). Idempotence-gated."""
import hashlib
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
CLAIMS = os.path.join(HERE, "CLAIMS.json")

data = json.load(open(CLAIMS))
fixed = 0
for r in data:
    if r.get("claim_id", "").endswith("-r75") and \
            r.get("artifact") == "sources/battery-runner/modal_battery2_v6.py":
        r["artifact"] = "sources/battery-runner/claims-producers.py"
        r["notes"] = r.get("notes", "") + " [repair r75: artifact field " \
            "pointed at the modal module; the lint's recompute functions " \
            "live in claims-producers.py — numbers-only repair, disclosed]"
        fixed += 1
assert fixed == 2, f"expected 2 r75 rows to fix, found {fixed}"
with open(CLAIMS, "w") as fh:
    fh.write("[\n")
    for i, r in enumerate(data):
        blob = json.dumps(r, indent=2, ensure_ascii=False)
        blob = blob.replace("\n", "\n  ")
        fh.write("  " + blob)
        fh.write(",\n" if i < len(data) - 1 else "\n")
    fh.write("]\n")
back = json.load(open(CLAIMS))
print("OK: fixed", fixed, "rows; post sha:",
      hashlib.sha256(open(CLAIMS, "rb").read()).hexdigest()[:12])