import json, hashlib, os

# Read the r115 claims row (the LAST row of battery-runner/CLAIMS.json) to get
# its registered sha chain and the row form, for pure-append continuity.
p = '/Users/curtisfox/agentworld/sources/battery-runner/CLAIMS.json'
with open(p) as f:
    raw = f.read()

# snapshot the file for the pre-row state
h0 = hashlib.sha256(raw.encode()).hexdigest()
print("PRE-ROW sha256:", h0, "(12:", h0[:12] + ")")
print("FILE BYTES:", len(raw))

# parse and show the last row
data = json.loads(raw)
last = data[-1]
print("\nLAST ROW id:", last.get('claim_id'))
print("LAST ROW keys:", sorted(last.keys()))
print(json.dumps(last, indent=1)[:1800])

# show the sha-history fields if the row carries them
for k in sorted(last.keys()):
    if 'sha' in k.lower() or 'prev' in k.lower():
        print(k, "=", last[k])