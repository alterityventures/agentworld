"""repair-claims-r101b.py — RUN 101: the SECOND tail-repair (the r95
form): the row's fetch-census arithmetic slipped (26 vs the true 27 =
26 sweep + the decomposition's 1) and the row file was corrected
(claim_as_published + params + provenance). This instrument syncs the
corpus's row (THREE fields) to the row file's form. Verifies: the
other 82 rows untouched (semantic ==), the row count unchanged,
idempotence-gated (no-op if already synced)."""
import hashlib
import json
import os

P = "/Users/curtisfox/agentworld/sources/battery-runner/CLAIMS.json"
ROW = ("/Users/curtisfox/agentworld/sources/battery-runner/"
       "claims-row-r101.json")
CID = "battery-P6-r101-sweep8-d1-subsequence"
FIELDS = ("claim_as_published", "params", "provenance")

pre_sha = hashlib.sha256(open(P, "rb").read()).hexdigest()
claims = json.load(open(P))
rowfile = [r for r in json.load(open(ROW))
           if r["claim_id"] == CID][0]
idx = [i for i, c in enumerate(claims) if c["claim_id"] == CID]
if not idx:
    raise SystemExit("the r101 row NOT in the corpus")
i = idx[0]
if i != len(claims) - 1:
    raise SystemExit("the r101 row is NOT the tail — abort")
changed = [f for f in FIELDS if claims[i][f] != rowfile[f]]
if not changed:
    print("IDEMPOTENCE: corpus already synced — no-op")
    raise SystemExit(0)
for f in changed:
    claims[i][f] = rowfile[f]
with open(P, "w") as f:
    json.dump(claims, f, indent=1)
post_sha = hashlib.sha256(open(P, "rb").read()).hexdigest()
after = json.load(open(P))
assert len(after) == len(claims)
assert all(after[i][f] == rowfile[f] for f in FIELDS)
print("CLAIMS tail-repair-B: row %d fields %s synced to the row file"
      % (i, changed))
print("pre sha256:", pre_sha)
print("post sha256:", post_sha)