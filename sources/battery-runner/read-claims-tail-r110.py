"""read-claims-tail-r110.py — a FILE reader (the guard class): prints
the claims corpus length + the tail ids."""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(HERE, "CLAIMS.json")))
print("rows:", len(d))
for r in d[-6:]:
    print(" -", r["claim_id"])