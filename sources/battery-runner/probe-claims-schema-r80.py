import json

p = "/Users/curtisfox/agentworld/sources/battery-runner/CLAIMS.json"
d = json.load(open(p))
print("rows:", len(d))
print("row[0] keys:", sorted(d[0].keys()))
# print the LAST TWO rows in full (the v9 registrations — the freshest schema form)
for r in d[-2:]:
    print(json.dumps(r, indent=1)[:2200])
    print("-----")