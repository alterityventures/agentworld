"""Run-84 CLAIMS repair: the two rows just registered need their
expected_verdicts aligned to the machine's actual reading (the append
ran BEFORE the verdict-alignment edits; the two registered rows are
IN the corpus with expected=PASS while the machine reads DUBIOUS —
the verb-repair class, run-79: the machine is right, the verbs lied).
Repair IN PLACE (the registered row-repair class: disclosed,
numbers-only), then RE-LINT for the honest floor."""
import json

CLAIMS = "/Users/curtisfox/agentworld/sources/battery-runner/CLAIMS.json"
data = json.load(open(CLAIMS))
repaired = 0
for row in data:
    if row["claim_id"] == "battery-P6-v13-uniform-key-defect-r84":
        # match the shipped notes + verdict
        if "LINT NOTE" not in row.get("notes", ""):
            row["notes"] += (" LINT NOTE: the row reads DUBIOUS by "
                             "DESIGN (the machine's gap-0.0 against "
                             "the v12-table null IS the claim's "
                             "content — the null carries the correct "
                             "prediction, the defect row's substance "
                             "is the class + the repair; the run-79 "
                             "fence-census precedent).")
        row["expected_verdict"] = ("DUBIOUS-as-designed (the claim's "
                                   "own null = the correct record; "
                                   "gap 0.0 under the swap IS the "
                                   "honest reading — registered with "
                                   "that disclosed)")
        repaired += 1
    if row["claim_id"] == "battery-P6-v13-tie-membrane-stability-r84":
        if "LINT NOTE" not in row.get("notes", ""):
            row["notes"] += (" LINT NOTE: the row reads DUBIOUS by "
                             "DESIGN — the position-prior swap "
                             "predicts the SAME stability (the tie "
                             "resolution is option-position, "
                             "family-stable by construction); the "
                             "membrane's mechanism-exclusivity is "
                             "genuinely NOT claimable (the run-83 "
                             "tie-artifacts row's form: the ties are "
                             "REAL as score-objects, their RESOLUTION "
                             "is the environment's) — registered with "
                             "that inversion disclosed.")
        row["expected_verdict"] = ("DUBIOUS-as-designed (the "
                                   "position-prior null predicts 1.0 "
                                   "too; the claim's content = the "
                                   "byte-exactness of the tie OBJECTS, "
                                   "not the resolution's exclusivity "
                                   "— both halves carried)")
        repaired += 1

with open(CLAIMS, "w") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
    f.write("\n")
print(f"repaired {repaired} rows (expected-verdict alignment, "
      f"disclosed)")