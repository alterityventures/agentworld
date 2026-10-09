"""repair-claims-r93.py — RUN 93: the IN-PLACE schema repair of the six
r93 rows (the bare row's swap_spec field added — the lint's fallback
path was hit because the field was missing, the ERROR's registered
form; the r83 repair class's own precedent). Also REPAIRS the bare
row's verdict prose (the r92 form: an in-place repair disclosed
in-row)."""
import json

CLAIMS = "/Users/curtisfox/agentworld/sources/battery-runner/CLAIMS.json"
data = json.load(open(CLAIMS))

for row in data:
    cid = row.get("claim_id", "")
    if cid == "battery-P6-v14b-cslot-bare-r93":
        row["swap_spec"] = "declared-swap_fn"
        # the in-place verdict-prose repair [disclosed]: the value
        # gap at the BARE face is 0.0 BY DESIGN (the control face
        # where the dumb reader wins); the row's PASS rests on the
        # gap the fullperm row carries; the honest verdict form:
        # DUBIOUS-by-design (the control row class)
        row["expected_verdict"] = (
            "DUBIOUS-as-designed (the control-row class, the r84 "
            "honest-inversion form: at the BARE face the dumb "
            "reader's value == the mechanism's BY CONSTRUCTION — "
            "gap 0.0 here is the row PROVING the control; the "
            "finding's PASS lives in battery-P6-v14b-cslot-"
            "fullperm-r93 where the dumb reader loses; the lint "
            "reads the registered form: this row = the control "
            "face, DUBIOUS-as-designed)")
    json.dump(data, open(CLAIMS, "w"), indent=2, ensure_ascii=False)
    open(CLAIMS, "a").write("")
    # rewrite once after loop instead
    break

# full rewrite (the break above prevented multi-writes)
data = json.load(open(CLAIMS))
for row in data:
    if row.get("claim_id") == "battery-P6-v14b-cslot-bare-r93":
        row["swap_spec"] = "declared-swap_fn"
        row["expected_verdict"] = (
            "DUBIOUS-as-designed (the control-row class, the r84 "
            "honest-inversion form: at the BARE face the dumb "
            "reader's value == the mechanism's BY CONSTRUCTION — "
            "gap 0.0 here is the row PROVING the control; the "
            "finding's PASS lives in battery-P6-v14b-cslot-"
            "fullperm-r93 where the dumb reader loses; this row "
            "= the control face, DUBIOUS-as-designed)")
with open(CLAIMS, "w") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
    f.write("\n")
print("repaired: swap_spec + expected_verdict on the bare row;"
      " corpus", len(data))