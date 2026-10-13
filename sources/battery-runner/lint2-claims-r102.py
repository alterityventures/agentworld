"""lint2-claims-r102.py — RUN 102: the lint REVISED (rev-2, the
D-defect's own repair): the battery's rows PREDATE the
fetch_census-as-int contract (that contract arrived with the
r101/r102 sweep rows); the machine's honest read = the contract
scoped to the rows that DECLARE it — fetch_census absent =
SKIPPED (the row never promised it), fetch_census PRESENT-but-
not-int = DUBIOUS (the broken promise). The r100 lint's
'82 = 58 PASS / 22 DUBIOUS / 2 SKIPPED' read the corpus-class
distinction; this rev-2 re-derives it. ALSO the entry-check
needle forms for the r102 block. Zero fetches, pure corpus-read.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "CLAIMS.json")
REPO = os.path.expanduser("~/agentworld")

claims = json.load(open(P))
census = {"PASS": 0, "DUBIOUS": 0, "SKIPPED": 0, "ERROR": 0}
dubious = []
for c in claims:
    cid = c.get("claim_id", "<no-id>")
    state = "PASS"
    notes = []
    art = c.get("artifact", "")
    if art and not os.path.exists(os.path.join(REPO, art)):
        state = "DUBIOUS"
        notes.append(f"artifact-missing {art}")
    if not c.get("run_fn"):
        state = "DUBIOUS"
        notes.append("run_fn-empty")
    if not c.get("swap_fn"):
        state = "DUBIOUS"
        notes.append("swap_fn-empty")
    fc = c.get("params", {}).get("fetch_census", "<ABSENT>")
    if fc == "<ABSENT>":
        if state == "PASS":
            census["SKIPPED"] += 1
            continue
    elif not isinstance(fc, int):
        state = "DUBIOUS"
        notes.append("fetch_census-not-int")
    if not c.get("expected_verdict"):
        state = "DUBIOUS"
        notes.append("expected_verdict-missing")
    if not c.get("notes"):
        state = "DUBIOUS"
        notes.append("notes-empty")
    census[state] += 1
    if state == "DUBIOUS":
        dubious.append((cid, notes))

print(f"corpus {len(claims)} = "
      + " / ".join(f"{v} {k}" for k, v in census.items()))
print("\nDUBIOUS (rev-2 machine-read):")
for cid, notes in dubious:
    print(f"  {cid}: {', '.join(notes) or '(value-form)'}")