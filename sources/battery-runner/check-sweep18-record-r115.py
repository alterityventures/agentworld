"""check-sweep18-record-r115.py — post-fire arithmetic audit of the
sweep-18 record (fetch census = declared arithmetic; chain legs green;
no unexpected strays)."""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(HERE, "results",
                                "r115-watch-sweep18.json")))

assert d["run"] == 115
assert d["sweep_n"] == 18
assert d["maintenance_read_n"] == 12
fc = d["fetch_census"]
expected_total = (fc["org"] + fc["route_legs"] + fc["certified"]
                  + fc["certificate_set"] + fc["tokenhead_direct"]
                  + fc["d1_cell"] + fc["upstream_live"])
assert fc["total"] == expected_total, (fc, expected_total)
print("fetch_census:", fc)

org = d["org"]
assert org["err"] is None and org["unique"] == 5136
assert org["n_new"] == 0 and org["n_gone"] == 0
print("L1 org: 5,136 exactly 0/0, err null")

for fam, v in d["residue_diffs"].items():
    assert v["n_new"] == 0 and v["n_gone"] == 0, fam
print("L3 residue: all classes zero")
for fam, v in d["family_diffs"].items():
    assert v["n_new"] == 0 and v["n_gone"] == 0, (fam, v)
print("L2 grammar: all classes zero")
assert d["law_fit_exact_n"] == 14 and d["law_fit_misses"] == []
assert all(v["n_new"] == 0 and v["n_gone"] == 0
           for v in d["certified_five"].values())
assert all(v["err"] is None for v in d["certified_five"].values())
print("certified five: 0/0, err null; law-fit 14/14")

assert d["tokenhead_certificate_holds"] is True
assert all(d["tokenhead_direct"][t][f"set_equal_vs_r{r}"]
           for t in d["tokenhead_direct"]
           for r in (106, 107, 109, 110, 112, 113))
assert d["epoch_chain_equal"] is True
assert d["epoch_set_equal_vs_r113"] is True
print("tokenhead SEVENTH reading + 2_epoch ELEVENTH: chain-equal "
      "vs all SIX")

hb = d["hole_block_census_rider"]
assert (hb["rows_with_holes"], hb["singleton"], hb["multi_block"],
        hb["head_blocked_n"], hb["tail_blocked_n"]) == (30, 9, 21, 0, 0)
print("hole rider EIGHTH derivation: 30/9/21/0/0")

nl = d["naming_era_live"]
assert nl["verdict"] == "NO-CHANGE upstream"
assert nl["live_listed_n"] == {"meta-llama": 70, "Qwen": 469}
print("naming-era leg: NO-CHANGE (70 / 469)")

d1 = d["d1_closure"]
assert d1["search_count"] == 2262 and d1["pred_law"] == 2162
assert d1["d1_exactly_closed"] is False
print("D1 ninth reading: 2,262 vs pred 2,162 (+100 stable)")

d25 = d["d25_probe"]
assert d25["live_f2_n"] == 27 and d25["search_count"] == 25
assert d25["bag_complete_at_this_count"] is True
print("d25: (27,25) bag-complete")
# sweep-18 cert legs: zero errs anywhere
legs_err = []
for v in d["sweep15_certificate_legs"].values():
    if v.get("err"):
        legs_err.append(v["err"])
for v in d["tokenhead_direct"].values():
    if v.get("err"):
        legs_err.append(v["err"])
for v in d["route_law_probes"].values():
    if v.get("err"):
        legs_err.append(v["err"])
assert not legs_err, legs_err
print("every leg err null — COMPLETE CERTIFIED READ")
print("SWEEP-18 RECORD: ALL LEGS GREEN")