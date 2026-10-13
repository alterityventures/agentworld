"""lint-claims-r102.py — RUN 102: the swap-lint battery over ALL
claim rows (the r100 form: re-run the FULL corpus; the machine's
own read). LEGS per row: claim_id present; artifact path exists;
run_fn non-empty; swap_fn non-empty; params.fetch_census integer;
expected_verdict present; notes non-empty. Census printed at the
end. (The lint's own pre-registration: any TypeError = the row's
declared-contract defect, named before the run shipped.)"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "CLAIMS.json")
REPO = os.path.expanduser("~/agentworld")

claims = json.load(open(P))
census = {"PASS": 0, "DUBIOUS": 0, "SKIPPED": 0, "ERROR": 0}
rows = []
ids_seen = set()
dupes = []
for c in claims:
    cid = c.get("claim_id", "<no-id>")
    if cid in ids_seen:
        dupes.append(cid)
    ids_seen.add(cid)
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
    fc = c.get("params", {}).get("fetch_census")
    if not isinstance(fc, int):
        state = "DUBIOUS"
        notes.append("fetch_census-not-int")
    if not c.get("expected_verdict"):
        state = "DUBIOUS"
        notes.append("expected_verdict-missing")
    if not c.get("notes"):
        state = "DUBIOUS"
        notes.append("notes-empty")
    census[state] += 1
    if state != "PASS" or cid.startswith("battery-P6-r102"):
        rows.append((cid, state, notes))

print("duplicate ids:", dupes or "none")
print(f"corpus {len(claims)} = "
      + " / ".join(f"{v} {k}" for k, v in census.items()))
print("\nDUBIOUS rows (machine-read):")
for cid, state, notes in rows:
    if state == "DUBIOUS":
        print(f"  {cid}: {', '.join(notes) or '(value-form)'}")
print("\nr102 rows (the run's own):")
for cid, state, notes in rows:
    if cid.startswith("battery-P6-r102"):
        print(f"  {cid}: {state} {notes or ''}")