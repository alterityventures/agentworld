"""read-state-r105.py — the run-105 integrity reader (READ-ONLY):
the claims corpus census + the sha + the r104 row's fields."""
import hashlib
import json
import os

HERE = "/Users/curtisfox/agentworld/sources/battery-runner"
CLAIMS = os.path.join(HERE, "CLAIMS.json")

b = open(CLAIMS, "rb").read()
c = json.loads(b.decode("utf-8"))
sha = hashlib.sha256(b).hexdigest()[:8]
print("rows:", len(c))
print("tail claim:", c[-1].get("claim_id"))
print("tail census:", c[-1].get("params", {}).get("fetch_census"))
print("prior claim:", c[-2].get("claim_id"))
print("sha8:", sha)