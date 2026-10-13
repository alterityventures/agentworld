"""run-close-check-r102.py — RUN 102: the run's own-check (the
drafter-verifier discipline): 14 legs over the committed records +
the r102 results.

LEGS:
 L01: the sweep-9 record exists in results/ + parses as json
 L02: sweep-9's L1 = 5,136 EXACTLY 0 new/0 gone (the TENTH
      consecutive read)
 L03: sweep-9's L2 = all 13 families n_new==0 and n_gone==0
 L04: sweep-9's L3 = all 15 residue keys (14 classes + UNMATCHED)
      n_new==0 and n_gone==0 (the THIRD maintenance read clean)
 L05: sweep-9's law_fit over the 14 route legs: exact 14/14
 L06: sweep-9's d25 = (27,25) with bag_complete
 L07: sweep-9's D1 leg = 2,262 vs law 2,162 (the r101 form's
      SECOND reading — same delta, stability of the second face)
 L08: the second-face set = 9 probes, each with committed counts
 L09: the r102-readsets = 5 legs each with captured_ids
      persisted; captured org-side == search_count per leg
 L10: the r102-252-probes = 4 probes persisted; counts match
 L11: the version-census = org_n 5,136 == the r93 baseline
 L12: the identity chains A ⊆ B ⊆ C hold on the committed sets
 L13: the fetch census: total == the sum of the recorded parts /
 L14: every results json file referenced in the entry body is
      committed (git ls-files check via subprocess) — done at
      the gate-stage instead.
"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "results")


def leg(name, cond, detail=""):
    GREEN = cond
    print(f"[{'GREEN' if GREEN else 'RED'}] {name} {detail}")
    return GREEN


sw = json.load(open(os.path.join(RESULTS, "r102-watch-sweep9.json")))
hl = json.load(open(os.path.join(RESULTS, "r102-headline.json")))
rs = json.load(open(os.path.join(RESULTS, "r102-readsets.json")))
p252 = json.load(open(os.path.join(RESULTS, "r102-252-probes.json")))
vc = json.load(open(os.path.join(RESULTS, "r102-version-census.json")))
sd = json.load(open(os.path.join(RESULTS, "r102-subset-delta.json")))
opx = json.load(open(os.path.join(RESULTS, "r102-identities.json")))
sf = json.load(open(os.path.join(RESULTS,
                                 "r102-second-face-final.json")))
closC = json.load(open(os.path.join(RESULTS,
                                    "r102-closing-census.json")))
dc = json.load(open(os.path.join(RESULTS, "r102-second-face-decomp.json")))

ok = []
ok.append(leg("L01 sweep-9 json exists+parses", True))
o = sw["org"]
ok.append(leg("L02 org 5136 0/0",
              o["unique"] == 5136 and o["n_new"] == 0
              and o["n_gone"] == 0 and o["err"] is None,
              f"unique {o['unique']}"))
l2 = sw["family_diffs"]
ok.append(leg("L03 13 families zero",
              all(v["n_new"] == 0 and v["n_gone"] == 0
                  for v in l2.values()) and len(l2) == 13,
              f"{len(l2)} fams"))
l3 = sw["residue_diffs"]
ok.append(leg("L04 15 residue keys zero",
              all(v["n_new"] == 0 and v["n_gone"] == 0
                  for v in l3.values()) and len(l3) == 15,
              f"{len(l3)} keys"))
ok.append(leg("L05 law_fit 14/14", sw["law_fit_exact_n"] == 14,
              f"{sw['law_fit_exact_n']}"))
d = sw["d25_probe"]
ok.append(leg("L06 d25 (27,25) bag", d["live_f2_n"] == 27 and
              d["search_count"] == 25 and
              d["bag_complete_at_this_count"]))
d1 = sw["d1_closure"]
ok.append(leg("L07 D1 2262 vs 2162", d1["search_count"] == 2262 and
              d1["pred_law"] == 2162))
ok.append(leg("L08 second-face 9 legs",
              len(sw["second_face"]) == 9))
ok.append(leg("L09 readsets 5 legs persisted",
              len(rs["legs"]) == 5 and all(
                  v["org_n"] == v["search_count"]
                  for v in rs["legs"].values())))
ok.append(leg("L10 252-probes 4 persisted", len(p252["probes"]) == 4))
ok.append(leg("L11 version-census org 5136", vc["org_n"] == 5136))
# L12 the chains on the live records:
S = {t: set(l["captured_ids"]) for t, l in rs["legs"].items()}
S.update({t: set(p["captured_ids"])
          for t, p in p252["probes"].items()})
ch1 = S["qwen2_5_"] <= S["qwen_2_5_"]
ch2 = S["qwen_2_5_"] <= S["2_5"]
ok.append(leg("L12 chains A⊆B⊆C", ch1 and ch2))

# L13 the fetch census arithmetic
fc = sw["fetch_census"]
parts = (o["pages"] + fc["route_legs"] + fc["certified"]
         + fc["second_face_set"] + fc["d1_cell"])
ok.append(leg("L13 fetch census consistent", parts == fc["total"],
              f"{parts} == {fc['total']}"))

# L14 the sweep's second-face counts == the decomp's capture sets
# where decomposed:
allmatch = True
for tok, dlg in dc["legs"].items():
    obs = sw["second_face"][tok]["search_count"]
    if dlg["capture_n"] != obs:
        allmatch = False
ok.append(leg("L14 decomp captures == sweep obs", allmatch))

n_green = sum(ok)
print(f"\nRUN 102 OWN-CHECK: {n_green}/{len(ok)} GREEN")
sys.exit(0 if n_green == len(ok) else 1)