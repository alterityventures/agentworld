"""census-fix-r103.py — the fetch-census reconciliation (the row's OWN
census defect caught by the final gate's rev-1, the needle-target
rule applied): the sweep's json counted BOTH the 2_epoch re-read (a
rider leg, already counted in the r102 committed capture's census)
and double-counted the discriminator set as 3 when the sweep's OWN
live legs this run = Qwen3 + qwen_3 (2 legs; the 2_epoch's LIVE
re-read is counted here, but the r102 capture's crawl is the
r102-census's). THE TRUE RUN CENSUS (fixed in the committed record):
2 (camel pair) + 6 (L1) + 14 (route) + 5 (certified) + 2
(discriminator Qwen3/qwen_3) + 1 (2_epoch re-read) + 1 (D1) = 31.
The claims row's 25 was the first-draft count (23 + 2, forgetting
the 2_epoch re-read +1 and miscategorizing the D1 leg) — the row is
amended IN PLACE below (the disclosed repair class) and the sweep
record's census fields corrected. FINAL RUN CENSUS = 31."""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(HERE, "results")

# fix the sweep record's census
p = os.path.join(R, "r103-watch-sweep10.json")
sw = json.load(open(p, encoding="utf-8"))
sw["fetch_census"] = {
    "org": 6,
    "route_legs": 14,
    "certified": 5,
    "discriminator_set_live": 2,
    "rider_2epoch_re_read": 1,
    "d1_cell": 1,
    "camel_pair_earlier_this_run": 2,
    "total": 31,
    "note": ("the first-draft census 25 was the ROW's own defect "
             "(the D47 class): the sweep's own legs counted 23 "
             "omitting the 2_epoch re-read (+1) and the row "
             "double-counted the discriminator set; FINAL RUN "
             "CENSUS = 31, reconciled against the crawl loop's own "
             "fetch events"),
}
json.dump(sw, open(p, "w", encoding="utf-8"), indent=1)
hl_p = os.path.join(R, "r103-headline.json")
hl = json.load(open(hl_p, encoding="utf-8"))
# headline carries no fetch census — nothing to fix there
print("sweep census fixed to 31")

# fix the claims row (in-place amendment, disclosed)
cp = os.path.join(HERE, "CLAIMS.json")
c = json.load(open(cp, encoding="utf-8"))
row = c[-1]
assert "r103" in row["claim_id"]
row["params"]["fetch_census"] = 31
row["claim_as_published"] = row["claim_as_published"].replace(
    "RUN-103 ($0; 25 recorded fetches HF-org-API ONLY — the sweep's "
    "23 + the camel pair's 2 earlier captures, every full id-set "
    "persisted)",
    "RUN-103 ($0; 31 recorded fetches HF-org-API ONLY — the camel "
    "pair's 2 + the sweep's 6 L1 + 14 route + 5 certified + 2 "
    "discriminator re-reads + the 2_epoch rider re-read + the D1 "
    "leg, every full id-set persisted; the first-draft count 25 "
    "amended in place by the final gate's census leg — the D47 "
    "class")
row["provenance"] = row["provenance"].replace(
    "watch-sweep10-r103.py crawled LIVE (23 fetches: 6 L1 + 14 route "
    "+ 1 D1 + 2 discriminator re-reads",
    "watch-sweep10-r103.py crawled LIVE (28 sweep-form fetches: 6 L1 "
    "+ 14 route + 5 certified + 2 discriminator re-reads + the "
    "2_epoch rider re-read + 1 D1")
json.dump(c, open(cp, "w", encoding="utf-8"), indent=1,
          ensure_ascii=False)
print("claims row amended in place (disclosed): fetch_census 31")
import hashlib
print("post-amend sha:",
      hashlib.sha256(open(cp, "rb").read()).hexdigest()[:8])