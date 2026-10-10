"""repair-claims-row-r99.py — RUN 99: sync the appended r99 row's
notes field with the amended claims-row-r99.json (the appender
needle-defect disclosure added post-append, PRE-commit; the r95
in-place repair form — the row is uncommitted, the sync disclosed
in the commit)."""
import json

P = "/Users/curtisfox/agentworld/sources/battery-runner/CLAIMS.json"
ROW = ("/Users/curtisfox/agentworld/sources/battery-runner/"
       "claims-row-r99.json")
amended = json.load(open(ROW))[0]
claims = json.load(open(P))
hit = [c for c in claims
       if c["claim_id"] == "battery-P6-r99-residue-band-close"]
assert len(hit) == 1, "the r99 row count %d" % len(hit)
before = hit[0]["notes"]
hit[0]["notes"] = amended["notes"]
with open(P, "w") as f:
    json.dump(claims, f, indent=1)
after = json.load(open(P))
tail = [c for c in after
        if c["claim_id"] == "battery-P6-r99-residue-band-close"][0]
print("row synced: notes %d -> %d chars; the disclosure carried"
      % (len(before), len(tail["notes"])))
assert len(after) == len(claims)