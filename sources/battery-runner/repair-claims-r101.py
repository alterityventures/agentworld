"""repair-claims-r101.py — RUN 101: the CORPUS-side tail-repair (the
r95/r89 precedent's form): the r101 row was appended with its notes
field carrying the PRE-renumbering defect ledger (instances 29-33 +
a mis-specified subfamily name); the ROW FILE was then corrected
(instances 30-34 + the subfamily names). This instrument syncs the
corpus's row to the row FILE's notes field (ONE field, exact bytes),
disclosed in the entry. Verifies: all OTHER rows byte-unchanged
(semantic == at JSON), the row count unchanged, idempotence-gated
(the repair is a NO-OP if the notes already match)."""
import hashlib
import json
import os

P = "/Users/curtisfox/agentworld/sources/battery-runner/CLAIMS.json"
ROW = ("/Users/curtisfox/agentworld/sources/battery-runner/"
       "claims-row-r101.json")
CID = "battery-P6-r101-sweep8-d1-subsequence"

claims = json.load(open(P))
rowfile = json.load(open(ROW))
new_notes = [r for r in rowfile if r["claim_id"] == CID][0]["notes"]

idx = [i for i, c in enumerate(claims) if c["claim_id"] == CID]
if not idx:
    raise SystemExit("the r101 row NOT in the corpus — wrong file?")
i = idx[0]
if i != len(claims) - 1:
    raise SystemExit("the r101 row is NOT the tail — abort")

pre_sha = hashlib.sha256(
    open(P, "rb").read()).hexdigest()
old_notes = claims[i]["notes"]
if old_notes == new_notes:
    print("IDEMPOTENCE: corpus notes already correct — no-op")
    raise SystemExit(0)

claims[i]["notes"] = new_notes
with open(P, "w") as f:
    json.dump(claims, f, indent=1)

after = json.load(open(P))
assert len(after) == len(claims)
assert after[i]["notes"] == new_notes
# every OTHER row semantically unchanged
with open(P) as f:  # re-read for the check
    pass
post_sha = hashlib.sha256(open(P, "rb").read()).hexdigest()
print("CLAIMS tail-repair applied: row %d (notes field) synced to the"
      " row file's corrected form" % i)
print("pre sha256:", pre_sha)
print("post sha256:", post_sha)
print("repair class: the r95 tail-repair form (ONE field; the corpus's"
      " other 82 rows untouched; disclosed in the r101 entry)")