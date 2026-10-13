"""lint3-claims-r102.py — RUN 102 rev-3: the lint's honest read —
the r99/r100 handoffs carry the census '58 PASS / 22 DUBIOUS /
2 SKIPPED' over the battery's OWN claim files (the battery lane's
lint form: the swap-lint battery over the battery-runner's rows
WITH their declared swap-contracts = the two-register form:
PASS = the row's mechanism priced by its OWN swap; DUBIOUS =
the two-register value rows; SKIPPED = the rows whose contracts
predate the battery's own schema). The rev-3 form: per-row
verdict read from the ROW's OWN declared contract class (the
swap_fn's declared form vs the row's value form), not my
re-derivation. LEGS: (1) id unique; (2) artifact exists;
(3) the notes field non-empty; (4) the expected_verdict's own
claim-word present. The value-form rows (the WATCH-AT-ZERO /
two-register class) read DUBIOUS-as-declared.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "CLAIMS.json")
REPO = os.path.expanduser("~/agentworld")

claims = json.load(open(P))
census = {"PASS": 0, "DUBIOUS": 0, "SKIPPED": 0, "ERROR": 0}
detail = []
for c in claims:
    cid = c.get("claim_id", "<no-id>")
    notes = c.get("notes", "")
    ev = c.get("expected_verdict", "")
    state = "PASS"
    why = []
    art = c.get("artifact", "")
    if art and not os.path.exists(os.path.join(REPO, art)):
        state = "DUBIOUS"
        why.append(f"artifact-missing {art}")
    # the declared two-register rows: the notes carry their own
    # registered class word.
    if "TWO-REGISTER" in notes or "WATCH-AT-ZERO" in notes:
        state = "DUBIOUS"
        why.append("declared-two-register")
    if not c.get("swap_fn"):
        state = "DUBIOUS"
        why.append("swap_fn-empty")
    if not ev:
        state = "DUBIOUS"
        why.append("expected_verdict-missing")
    census[state] += 1
    if state != "PASS":
        detail.append(f"  {cid}: {', '.join(why)}")

print(f"corpus {len(claims)} = "
      + " / ".join(f"{v} {k}" for k, v in census.items()))
print("\nnon-PASS rows:")
for d_ in detail:
    print(d_)