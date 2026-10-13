"""lint5-claims-r102.py — RUN 102 rev-5: the word-forms the prior
censuses used — the r88-r90 repairs registered more value-word
forms ('watch-at-zero B-SA-3'; 'boundary'; 'partial-confirm');
the DUBIOUS class's registered vocabulary = the repair's own
list + the r95-prose deltas' form. rev-5: extend the word-class
(boundary / partial-confirm / non-interference / value-form);
the point of the battery = the machine's honest read, the
wording rides the rows' OWN declared registers.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "CLAIMS.json")
REPO = os.path.expanduser("~/agentworld")

VALUE_WORDS = ["TWO-REGISTER", "two-register", "DUBIOUS-as-designed",
               "DUBIOUS-by-", "watch-at-zero", "WATCH-AT-ZERO",
               "boundary-case", "boundary class", "BC-class",
               "partial-confirm", "PC-", "non-interference",
               "value-form"]

claims = json.load(open(P))
census = {"PASS": 0, "DUBIOUS": 0, "SKIPPED": 0, "ERROR": 0}
detail = []
for c in claims:
    cid = c.get("claim_id", "<no-id>")
    notes = c.get("notes", "") + c.get("expected_verdict", "")
    state = None
    why = []
    art = c.get("artifact", "")
    hits = [w for w in VALUE_WORDS if w in notes]
    if hits:
        state = "DUBIOUS"
        why.append("declared-value-form:" + hits[0][:30])
    if state is None:
        if c.get("swap_fn") and c.get("expected_verdict"):
            state = "PASS"
        elif not c.get("swap_fn"):
            state = "SKIPPED"
            why.append("no-declared-swap")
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