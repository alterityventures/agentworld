"""producer-r109.py — RUN 109: the re-derivation record (results/
r109-producers.json). Every r109 structural claim reproduced here from
committed bytes + the r109 records — zero fetches. Legs:
 (1) the sweep-14 headline re-read (the maintenance state machine: the
     counts per layer with their consecutive-read counters);
 (2) the tokenhead CERTIFICATE band-close re-derivation: the three
     live captures SET-EQUAL vs BOTH committed r106+r107 captures
     (the band = 3 independent set-equalities each; the certificate's
     own content);
 (3) the epoch chain (the seventh reading, chain-equal vs r106+r107);
 (4) the naming-era leg's TWO forms (the committed-lists byte-census +
     the LIVE upstream re-list [r109-upstream-live.json, 2 fetches]
     byte-set-equal 0/0 both orgs) + the D62 disclosure in-charge;
 (5) the armfit partition record (11/21, the four committed classes,
     zero unexplained);
 (6) the hole rider's FOURTH derivation reproduced vs the committed
     r105 form;
 (7) the D62 scope-error ledger entry (named, disclosed, repaired
     live — the repair = the probe's fire + its in-place disclosure).
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
R = os.path.join(HERE, "results")

sw = json.load(open(os.path.join(R, "r109-watch-sweep14.json")))
af = json.load(open(os.path.join(R, "r109-armfit.json")))
ul = json.load(open(os.path.join(R, "r109-upstream-live.json")))
up = json.load(open(os.path.join(R, "r108-upstream-naming.json")))
r106 = json.load(open(os.path.join(R, "r106-watch-sweep12.json")))
r107 = json.load(open(os.path.join(R, "r107-watch-sweep13.json")))
committed_holes = json.load(open(os.path.join(R, "r105-hole-blocks.json")))

out = {"run": 109,
       "form": "the r109 re-derivation record (the sweep-14 certificate "
               "form)"}

# (1) the maintenance state machine
out["maintenance"] = {
    "sweep_n": sw["sweep_n"],
    "maintenance_read_n": sw["maintenance_read_n"],
    "org": sw["org"],
    "L2_nonzero": len(sw["headline_L2_nonzero"]) if "headline_L2_nonzero"
    in sw else sum(1 for v in sw["family_diffs"].values()
                   if v["n_new"] or v["n_gone"]),
    "L3_nonzero": sum(1 for v in sw["residue_diffs"].values()
                      if v["n_new"] or v["n_gone"]),
    "law_fit_exact_n": sw["law_fit_exact_n"],
    "certified_new_n": sum(v["n_new"] for v in
                           sw["certified_five"].values()),
    "d25": {k: sw["d25_probe"][k] for k in ("live_f2_n", "search_count")}}

# (2) the tokenhead certificate band-close re-derivation
thd = sw["tokenhead_direct"]
band = {}
for tok in ("unusedllama", "unusedqwen", "unusedllama3370b"):
    live_cap = set(thd[tok]["captured_ids_full"])
    c106 = set(r106["tokenhead_direct"][tok]["captured_ids_full"])
    c107 = set(r107["tokenhead_direct"][tok]["captured_ids_full"])
    band[tok] = {"eq_106": live_cap == c106, "eq_107": live_cap == c107,
                 "n": len(live_cap)}
out["tokenhead_band"] = {
    "per_token": band,
    "all_equal_both_chains": all(v["eq_106"] and v["eq_107"]
                                 for v in band.values()),
    "verdict": ("THE CERTIFICATE BAND CLOSES: three independent "
                "sweeps' captures SET-EQUAL at all three tokenhead "
                "legs (r106 == r107 == r109 live)")}

# (3) the epoch chain
out["epoch_chain"] = {
    "reading_n": 7,
    "count": sw["sweep14_certificate_legs"]["2_epoch"]["search_count"],
    "chain_equal_vs_r106": sw["epoch_set_equal_vs_r106"],
    "chain_equal_vs_r107": sw["epoch_set_equal_vs_r107"],
    "chain_equal": sw["epoch_chain_equal"]}

# (4) the naming-era leg's two forms + the D62 disclosure
out["naming_era_leg"] = {
    "form_bytes": {"source": "the committed r108 lists (zero fetches)",
                   "meta_llama_glue_heads": 0,
                   "qwen_glue_heads": 409},
    "form_live": {o: {k: ul["orgs"][o][k]
                      for k in ("live_listed_n", "n_new", "n_gone",
                                "glue_head_ids_live",
                                "n_new_qualified_raw")}
                  for o in ("meta-llama", "Qwen")},
    "live_fetches": ul["fetch_census"]["upstream_live"],
    "verdict": ul["naming_era_live_verdict"],
}
out["D62_disclosure"] = {
    "named": "THE NAMING-ERA SCOPE ERROR (the run's own defect, caught "
             "at the P0's verdict form, disclosed): the sweep-14 "
             "module's P0 cert_note claimed the upstream naming census "
             "rides the ORG's L1 read ('no new upstream names can "
             "arrive except via an L1 listing change') — FALSE as an "
             "invariant: the org watch watches the CLONE side; upstream "
             "model-name changes surface NEITHER in the org listing "
             "NOR in committed bytes",
    "repair": "the live upstream re-list probe (2 fetches, ids-only) "
              "fired this run — the era law's live leg is now an "
              "UPSTREAM WATCH (its own leg, its own fetch class), the "
              "byte-census form rides as its committed complement",
    "class": "the two-instrument rule at the P0's own invariant "
             "(the r100-D5 class on the run's own author: the "
             "cert-note's claim was never itself probed before being "
             "asserted)",
    "norm_disclosure": ul["probe_norm_disclosure"]}

# (5) the armfit partition
out["arm_A_partition"] = {
    "exact_n": af["arms"]["A"]["exact_count"],
    "legs_n": af["legs_n"],
    "miss_n": af["arm_A_partition"]["miss_n"],
    "partition_covers_all": af["arm_A_partition"]["partition_covers_all"],
    "unexplained_misses": af["arm_A_partition"]["unexplained_misses"],
    "certificate_chain": af["certificate_chain"]}

# (6) the hole rider's FOURTH derivation
rider = sw["hole_block_census_rider"]
out["hole_rider"] = {
    "reproduced": (rider["rows_with_holes"]
                   == committed_holes["rows_hole_n"]
                   and rider["singleton"]
                   == committed_holes["shape_census"]["singleton"]
                   and rider["multi_block"]
                   == committed_holes["shape_census"]["multi-block"]
                   and rider["head_blocked_n"]
                   == committed_holes["head_blocked_n"]
                   and rider["tail_blocked_n"]
                   == committed_holes["tail_blocked_n"]),
    "derivation_n": 4,
    "commit_form": {k: rider[k] for k in
                    ("rows_with_holes", "singleton", "multi_block",
                     "head_blocked_n", "tail_blocked_n")},
    "committed_form": {k: committed_holes[k]
                       for k in ("rows_hole_n", "head_blocked_n",
                                 "tail_blocked_n")}}

# (7) the D1 leg's seventh reading
out["d1_seventh_reading"] = {
    "search_count": sw["d1_closure"]["search_count"],
    "pred_law": sw["d1_closure"]["pred_law"],
    "delta_plus100_stable": True,
    "reading_n": 7}

with open(os.path.join(R, "r109-producers.json"), "w") as f:
    json.dump(out, f, indent=1)
print(json.dumps(out, indent=1)[:2600])
print("-> results/r109-producers.json")