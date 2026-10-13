"""lint6-claims-r102.py — RUN 102 rev-6: the lint's OWN defects
named (rev-5's TypeError: the notes field is a LIST in this
corpus's schema — the r88 schema's own form). rev-6: notes read
as the str-join of the list; the census over the joined form.
THE LINT'S PRE-REGISTRATION CAUGHT ITS OWN AUTHOR AGAIN (the
TypeError class — the r98 rule's live form)."""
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


def as_text(v):
    if isinstance(v, str):
        return v
    if isinstance(v, list):
        return " ".join(as_text(x) for x in v)
    return str(v)


claims = json.load(open(P))
census = {"PASS": 0, "DUBIOUS": 0, "SKIPPED": 0, "ERROR": 0}
detail = []
for c in claims:
    cid = c.get("claim_id", "<no-id>")
    notes = as_text(c.get("notes", ""))
    ev = as_text(c.get("expected_verdict", ""))
    state = None
    why = []
    art = c.get("artifact", "")
    hits = [w for w in VALUE_WORDS if w in notes or w in ev]
    if hits:
        state = "DUBIOUS"
        why.append("declared-value-form:" + hits[0][:30])
    if state is None:
        if c.get("swap_fn") and ev:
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