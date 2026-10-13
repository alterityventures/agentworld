"""append-claims-r102.py — RUN 102: append the sweep-9/second-face
row to sources/battery-runner/CLAIMS.json (pure append; the r99/r100/
r101 form). Snapshot-first: the pre-row corpus's bytes preserved to
herescratch + sha-printed. Idempotence-gated on the r102 claim id."""
import hashlib
import json
import os
import shutil

P = "/Users/curtisfox/agentworld/sources/battery-runner/CLAIMS.json"
ROW = ("/Users/curtisfox/agentworld/sources/battery-runner/"
       "claims-row-r102.json")
SNAP_DIR = "/Users/curtisfox/agentworld/herescratch"
SNAP = os.path.join(SNAP_DIR, "CLAIMS-pre-row102.json")

os.makedirs(SNAP_DIR, exist_ok=True)
rows = json.load(open(ROW))
claims = json.load(open(P))
ids = {c["claim_id"] for c in claims}
new = [c for c in rows if c["claim_id"] not in ids]
if not new:
    raise SystemExit("IDEMPOTENCE STOP: the r102 row(s) already present")
# snapshot BEFORE the write (the pre-row bytes)
shutil.copyfile(P, SNAP)
with open(SNAP, "rb") as f:
    pre_sha = hashlib.sha256(f.read()).hexdigest()
before_n = len(claims)
claims.extend(new)
with open(P, "w") as f:
    json.dump(claims, f, indent=1)
after = json.load(open(P))
# the pure-append verification: first N rows byte-identical semantics
with open(SNAP) as f:
    pre = json.load(f)
assert pre == after[:before_n], "PRE-ROW BYTES CHANGED — ABORT"
with open(P, "rb") as f:
    post_sha = hashlib.sha256(f.read()).hexdigest()
print("CLAIMS appended: %d -> %d rows (+%d: %s)"
      % (before_n, len(after), len(after) - before_n,
         ", ".join(c["claim_id"] for c in new)))
print("pre-row sha256:", pre_sha)
print("post sha256:", post_sha)
print("snapshot:", SNAP)