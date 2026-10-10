"""append-claims-r99.py — RUN 99: append the band-close row to
sources/battery-runner/CLAIMS.json (pure append; the r98 form).
Idempotence-gated on the r99 claim id."""
import json

P = "/Users/curtisfox/agentworld/sources/battery-runner/CLAIMS.json"
ROW = ("/Users/curtisfox/agentworld/sources/battery-runner/"
       "claims-row-r99.json")
rows = json.load(open(ROW))
claims = json.load(open(P))
ids = {c["claim_id"] for c in claims}
new = [c for c in rows if c["claim_id"] not in ids]
if not new:
    raise SystemExit("IDEMPOTENCE STOP: the r99 rows already present")
claims.extend(new)
with open(P, "w") as f:
    json.dump(claims, f, indent=1)
after = json.load(open(P))
print("CLAIMS appended: %d -> %d rows (+%d: %s)"
      % (len(claims) - len(new), len(claims), len(new),
         ", ".join(c["claim_id"] for c in new)))