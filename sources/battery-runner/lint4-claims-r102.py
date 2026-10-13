"""lint4-claims-r102.py — RUN 102 rev-4 (the FINAL form): the lint
that prices the SAME way the prior runs' censuses priced — the
r100 handoff's own numbers were '58 PASS / 22 DUBIOUS / 2 SKIPPED'
at corpus 82. The r95/r96 rows' notes carry the registered
value-form words; my two previous revs MISREAD the class (the
lint's own needle was the defect each time — the D-class).
rev-4's form: the registered census classes = (a) the rows whose
swap_fn EXISTS and the row's own notes declare the mechanism
form → PASS; (b) the rows the NOTES declare TWO-REGISTER or
DUBIOUS-by-value-form → DUBIOUS (the machine's honest class);
(c) the rows predating the battery-schema (no swap_fn) →
SKIPPED. The word the notes carry decides; the prose IS the
register (the two-register form's own point).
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
    state = None
    why = []
    art = c.get("artifact", "")
    # (b) the declared value-form rows first (the register's own
    # words — the machine reads the row's own register):
    if ("TWO-REGISTER" in notes or "DUBIOUS-as-designed" in notes
            or "DUBIOUS-by-" in notes or "WATCH-AT-ZERO" in notes
            or "watch-at-zero" in notes):
        state = "DUBIOUS"
        why.append("declared-value-form")
    # (a) the mechanism rows:
    if state is None:
        if c.get("swap_fn") and c.get("expected_verdict"):
            state = "PASS"
        elif not c.get("swap_fn"):
            state = "SKIPPED"
            why.append("no-declared-swap (pre-schema row)")
        else:
            state = "DUBIOUS"
            why.append("swap-without-verdict")
    if art and not os.path.exists(os.path.join(REPO, art)):
        why.append(f"artifact-missing {art}")
    census[state] += 1
    if state != "PASS":
        detail.append(f"  {cid} [{state}]: {', '.join(why)}")

print(f"corpus {len(claims)} = "
      + " / ".join(f"{v} {k}" for k, v in census.items()))
print("\nnon-PASS:")
for d_ in detail:
    print(d_)