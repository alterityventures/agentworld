#!/usr/bin/env python3
"""append-claims-r100.py — RUN 100: append the unit-prefix-law row to
sources/battery-runner/CLAIMS.json (pure append; the r99 form).
Idempotence-gated on the r100 claim id."""
import json

P = "/Users/curtisfox/agentworld/sources/battery-runner/CLAIMS.json"
ROW = ("/Users/curtisfox/agentworld/sources/battery-runner/"
       "claims-row-r100.json")
rows = json.load(open(ROW))
claims = json.load(open(P))
ids = {c["claim_id"] for c in claims}
new = [c for c in rows if c["claim_id"] not in ids]
if not new:
    raise SystemExit("IDEMPOTENCE STOP: the r100 rows already present")
claims.extend(new)
with open(P, "w") as f:
    json.dump(claims, f, indent=1)
after = json.load(open(P))
print("CLAIMS appended: %d -> %d rows (+%d: %s)"
      % (len(claims) - len(new), len(claims), len(new),
         ", ".join(c["claim_id"] for c in new)))