"""check-r101-sweep8.py — RUN 101: the sweep-8 own-check (the r100
form's clone: 12 legs; every needle derived from the r101 record's
own arithmetic, cross-checked against the run's TWO instruments
(carrier-swept watch-sweep8-r101.py output + the pricing records).
READ-ONLY." ""
"""
import json
import os
import sys

REPO = "/Users/curtisfox/agentworld"
RESULTS = os.path.join(REPO, "sources", "battery-runner", "results")
BR = os.path.join(REPO, "sources", "battery-runner")
fails = []


def leg(n, name, ok, detail=""):
    mark = "GREEN" if ok else "RED"
    print("%-5s %2d. %-50s %s" % (mark, n, name, detail))
    if not ok:
        fails.append((n, name, detail))


sw = json.load(open(os.path.join(RESULTS, "r101-watch-sweep8.json")))
dec = json.load(open(os.path.join(RESULTS, "r101-d1-decomp.json")))
prc = json.load(open(os.path.join(RESULTS, "r101-pricing.json")))
pro = json.load(open(os.path.join(RESULTS, "r101-producers.json")))
car = json.load(open(os.path.join(RESULTS, "r101-carriers.json")))

# 1: L1 org certificate
o = sw["org"]
leg(1, "org 5,136 EXACTLY, 0 new / 0 gone",
    o["unique"] == 5136 and o["n_new"] == 0 and o["n_gone"] == 0
    and o["pages"] == 6 and not o["err"],
    "unique=%d pages=%d" % (o["unique"], o["pages"]))

# 2: L2 all-zero at F2
z2 = all(v["n_new"] == 0 and v["n_gone"] == 0
         for v in sw["family_diffs"].values())
leg(2, "13 grammar families zero at F2", z2 and len(sw["family_diffs"]) == 13,
    "families=%d zero=%s" % (len(sw["family_diffs"]), z2))

# 3: L3 all-zero (15 keys)
z3 = all(v["n_new"] == 0 and v["n_gone"] == 0
         for v in sw["residue_diffs"].values())
leg(3, "15 residue-derivation keys zero at F3",
    z3 and len(sw["residue_diffs"]) == 15,
    "keys=%d zero=%s" % (len(sw["residue_diffs"]), z3))

# 4: the 14 route legs exact (r99 expectations)
legs14 = sw["route_law_probes"]
want = {"dpo": 25, "cipher": 0, "ASCIICipher": 3, "Cipher": 0,
        "cipher ": 0, "rsa": 0, "Polybius": 0, "verb": 27,
        "AcrosticCipher": 3, "PolybiusCipher": 0, "BaconCipher": 0,
        "CaesarCipher": 0, "predpo": 2, "keyedpolybius": 3}
got = {k: v["search_count"] for k, v in legs14.items()}
leg(4, "14-leg route set exact (r99 registered expectations)",
    got == want, "got=%s" % got)

# 5: certified five 0/0
c5 = {k: v["n_new"] for k, v in sw["certified_five"].items()}
leg(5, "certified five 0/0 (search-route diffs)",
    all(v == 0 for v in c5.values()) and len(c5) == 5, str(c5))

# 6: d25 pair (27, 25), bag complete
d = sw["d25_probe"]
leg(6, "d25 pair (27, 25); bag complete",
    d["live_f2_n"] == 27 and d["search_count"] == 25
    and d["bag_complete_at_this_count"] is True,
    "(%d, %d)" % (d["live_f2_n"], d["search_count"]))

# 7: the law-fit legs (the live set, 14/14 among the 14)
lf = sw["law_fit"]
leg(7, "law-fit exact on all 14 live legs",
    all(v["match"] for v in lf.values()) and len(lf) == 14,
    "legs=%d" % len(lf))

# 8: F1 side-read (dpo 30/30, cipher 27/27)
fs = {k: v["F1_side_read"] for k, v in sw["family_diffs"].items()
      if "F1_side_read" in v}
leg(8, "F1 side-read dpo 30/30 + cipher 27/27",
    fs["dpo"]["base_n"] == 30 and fs["dpo"]["live_n"] == 30
    and fs["cipher"]["base_n"] == 27 and fs["cipher"]["live_n"] == 27,
    "dpo=(%d,%d) cipher=(%d,%d)" % (fs["dpo"]["base_n"],
                                    fs["dpo"]["live_n"],
                                    fs["cipher"]["base_n"],
                                    fs["cipher"]["live_n"]))

# 9: the D1 leg (obs 2262 / pred 2162 / decomposed 100/100 / missing 0)
d1 = sw["d1_closure"]
leg(9, "D1 closure: 2262 obs vs 2162 pred; DECOMPOSED 100/100",
    d1["search_count"] == 2262 and d1["pred_law"] == 2162
    and dec["extra_n"] == 100 and dec["missing_n"] == 0
    and dec["capture_n"] == 2262
    and dec["extra_rows"][0]["klass"][0].startswith(
        "unit0=llama but stream-prefix != llama3370b"),
    "obs=%d pred=%d extra=%d missing=%d"
    % (d1["search_count"], d1["pred_law"], dec["extra_n"],
       dec["missing_n"]))

# 10: the subfamily split exact (200 = 100 + 100 at the census leg)
split = pro["d1"]
leg(10, "subfamily split: extra == llama3-70b-smallcount census == 100",
    split["sub_llama3_70b_smallcount_n"] == 100
    and split["family_total_committed"] == 200
    and split["other_subfamilies"]["n"] == 100
    and split["fired"] is True,
    "sub=%d total=%d other=%d fired=%s"
    % (split["sub_llama3_70b_smallcount_n"],
       split["family_total_committed"],
       split["other_subfamilies"]["n"], split["fired"]))

# 11: the pricing (mech 24/24 live + null 14)
leg(11, "pricing: 24/24 live law-fit; killed-null 14 (gap 0.4167)",
    prc["mech_fit"] == 24 and prc["live_fit_over_r101_cap"] == 24
    and pro["null"]["value"] == 14,
    "mech=%d null=%d" % (prc["mech_fit"], pro["null"]["value"]))

# 12: the carriers (nine files; the eq-live census 6/3)
eq = sum(1 for f in car["files"] if f["carrier_eq_live"])
leg(12, "carrier record present (9 files; 6 eq-live/3 repaired)",
    len(car["files"]) == 9 and eq == 6, "eq=%d/9" % eq)

print()
if fails:
    print("FAILED %d legs:" % len(fails))
    for n, name, detail in fails:
        print("  ", n, name, detail)
    sys.exit(1)
print("SWEEP-8 CHECK 12/12 GREEN — the maintenance read lands zero at "
      "every watched layer; the D1 falsifier fire decomposed and named; "
      "the two-face law's faces priced.")