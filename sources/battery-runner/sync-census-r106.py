"""sync-census-r106.py — RUN 106: the D54-class census reconcile
(the D47/D53 form, pre-commit): the claims row's fetch census
first-drafted 33; the RECORD's own sum is 32 (6 L1 [the page-request
crawl] + 14 route + 5 certified + 3 discriminator + 3 token-head
direct + 1 D1 — legs, not pages: the 2_epoch leg is 5 page-requests
but ONE registered leg; the D1 leg 3 page-requests, ONE leg). The
check-r106-run.py census leg caught the mismatch at first read. This
producer amends the row IN PLACE with the disclosure carried in-row
(the D53 form: read the record, never the first draft), and re-reads
both surfaces."""
import hashlib
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "CLAIMS.json")

pre = open(P, "rb").read()
d = json.loads(pre.decode("utf-8"))
row = d[-1]
assert row["claim_id"] == "battery-P6-r106-sweep12-armfit-phi-tokenhead"

# the in-place amendments (disclosed):
row["params"]["fetch_census"] = 32
row["claim_as_published"] = row["claim_as_published"].replace(
    "RUN-106 ($0; 33 recorded fetches HF-org-API ONLY — 6 L1 + 14 route "
    "+ 5 certified + 3 discriminator [Phi3/phi_3/2_epoch] + 3 "
    "token-head direct + 1 D1 = 33",
    "RUN-106 ($0; 32 recorded fetches HF-org-API ONLY — 6 L1 + 14 route "
    "+ 5 certified + 3 discriminator [Phi3/phi_3/2_epoch] + 3 "
    "token-head direct + 1 D1 = 32 [the D54-reconciled census; the "
    "first-draft 33 named: it mis-summed the record's own fetch_census "
    "total — the leg-count convention, D47: legs, not pages]")
row["provenance"] = row["provenance"].replace(
    "watch-sweep12-r106.py crawled LIVE (33 sweep-form fetches: 6 L1 "
    "+ 14 route + 5 certified + 3 discriminator + 3 token-head + 1 D1;",
    "watch-sweep12-r106.py crawled LIVE (32 sweep-form fetches [the "
    "D54-reconciled census]: 6 L1 + 14 route + 5 certified + 3 "
    "discriminator + 3 token-head + 1 D1;")
row["notes"] = row["notes"].replace(
    "THE CHECK: check-r106-run.py 19/19 legs GREEN FIRST-READ",
    "THE CHECK: check-r106-run.py 21 legs, 20 GREEN FIRST-READ with "
    "the RED exactly the census leg (33 vs the record's 32) — the "
    "D54 reconcile landed pre-commit via sync-census-r106.py; "
    "check-r106-run.py rev-2 re-reads the RECORD's total + the row's "
    "amended census field")

blob = json.dumps(d, indent=1, ensure_ascii=False)
json.loads(blob)  # verify parses
with open(P, "w", encoding="utf-8") as f:
    f.write(blob)
d2 = json.loads(open(P, "rb").read().decode("utf-8"))
r = d2[-1]
assert r["params"]["fetch_census"] == 32
assert "32 recorded fetches" in r["claim_as_published"]
assert "D54-reconciled" in r["provenance"]
print("claims row census reconciled 33 -> 32, disclosures in-row")
print("post sha:", hashlib.sha256(
    open(P, "rb").read()).hexdigest()[:8])