"""repair-claims-r93c.py — RUN 93: the sign + instinct rows'
expected_verdicts brought to the two-register form (machine-PASS on
the gap axis vs registered-DUBIOUS on the strength axis — both
named; the r93c disclosed repair)."""
import json

CLAIMS = "/Users/curtisfox/agentworld/sources/battery-runner/CLAIMS.json"
data = json.load(open(CLAIMS))
TWO_REG = (
    "TWO-REGISTER VERDICT [the r93c disclosed repair]: machine-PASS "
    "(the lint's gap axis: headline 1.0 vs the dumb E 0.600 -> gap "
    "0.4 > 0.05 threshold — the MECHANISM CARRIES SIGNAL, the "
    "machine is right on its own axis) vs REGISTERED DUBIOUS-by-"
    "pricing on the STRENGTH axis (the sign event's own exact p = "
    "282/2520 = 0.1119 — the 4/4 form is common-enough under the "
    "marginal bound that the sign ALONE is not a finding; the "
    "FULL structure's row carries the finding). The lint's "
    "PASS/DUBIOUS prices mechanism-carry-signal, never strength; "
    "both readings live here.")
for row in data:
    cid = row.get("claim_id", "")
    if cid in ("battery-P6-v14b-cslot-sign-r93",
               "battery-P6-v14b-instinct-unnamed-r93"):
        row["expected_verdict"] = TWO_REG
with open(CLAIMS, "w") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
    f.write("\n")
print("two-register verdicts set on sign + instinct; corpus",
      len(data))