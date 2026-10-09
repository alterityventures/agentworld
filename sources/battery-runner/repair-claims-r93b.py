"""repair-claims-r93b.py — RUN 93: the SECOND in-place repair (the
disclosed form; the machine's own verdicts are the arbiter):
1. the orgwatch row: its value-form is DEGENERATE (0.0 vs the
   stale-bytes mirror's 0.0 — gap 0.0); the machine read DUBIOUS
   honestly. AMEND the row's expected_verdict + notes to carry the
   degenerate-value class (the row's content = the fetch record;
   the value-axis cannot carry the distinction — named).
2. the sign + instinct rows: the VALUE-SEMANTICS repair (count ->
   fraction headline) changed the lint's mechanical verdict — the
   rows' expected_verdicts NOW agree with the machine (DUBIOUS at
   gap 0.4); sync the rows' expected_verdict prose to the machine's
   reading (the machine-reconciliation form).
"""
import json

CLAIMS = "/Users/curtisfox/agentworld/sources/battery-runner/CLAIMS.json"
data = json.load(open(CLAIMS))

for row in data:
    cid = row.get("claim_id", "")
    if cid == "battery-P6-r93-orgwatch":
        row["expected_verdict"] = (
            "DUBIOUS-by-degenerate-value [the machine's own honest "
            "read, disclosed in-run]: the row's VALUE axis cannot "
            "distinguish a watch from its own mirror (0.0 == 0.0, "
            "gap 0.0) — the row's CONTENT is the FETCH RECORD "
            "(fetched=True, the cursor census + the window reads "
            "committed in r93-org-watch.json); a value-only lint "
            "reads DUBIOUS, which is CORRECT about the value form "
            "and blind to the fetch record — the two-value-"
            "honesty class's watch-instance [mine]: a watch whose "
            "finding is 'nothing moved' prices ZERO on every "
            "value-axis by construction; its evidence lives in "
            "the fetch record, not the scalar")
        row["notes"] = (
            row.get("notes", "") +
            " RUN-93 IN-RUN AMENDMENT [disclosed]: the machine's "
            "DUBIOUS read exposed the row's degenerate value-form; "
            "the registered lesson: watch-at-zero rows need a "
            "fetch-record FIELD (or a distinct value form — e.g. "
            "diff-count-over-cursor-universe) for ANY machine "
            "reader to certify them; the next watch's registered "
            "form carries the diff-count headline (0 new ids over "
            "5,136) — this row keeps its honest DUBIOUS.")
    elif cid in ("battery-P6-v14b-cslot-sign-r93",
                 "battery-P6-v14b-instinct-unnamed-r93"):
        row["expected_verdict"] = (
            "DUBIOUS-by-pricing (the machine's own verdict at the "
            "fraction headline: 1.0 vs the dumb E 0.600, gap 0.4 "
            "> the 0.05 threshold — the machine AGREES with the "
            "row's registered honest state; the VALUE-SEMANTICS "
            "repair [disclosed]: the count-form headline 4 "
            "mechanically read gap 0.857 -> a false-form PASS; "
            "the fraction form is the honest headline; the "
            "event's exact p (0.1119) rides the row's fields)")

with open(CLAIMS, "w") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
    f.write("\n")
print("repaired rows: orgwatch + sign + instinct; corpus",
      len(data))