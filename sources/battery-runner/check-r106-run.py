"""check-r106-run.py — RUN 106: the run-check (the committed-record
needle form). 19 legs over the RECORDS (never over the prose):
the sweep module compiles; the r106 records parse; the maintenance
legs; the discriminator legs; the token-head direct legs; the arm-fit
partition; the claims row; the pre-fire gate record."""
import json
import os
import py_compile

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(HERE, "results")

legs = []


def leg(name, cond):
    legs.append((name, bool(cond)))


# (1) the sweep module compiles
try:
    py_compile.compile(os.path.join(HERE, "watch-sweep12-r106.py"),
                       doraise=True)
    leg("sweep mod compiles", True)
except Exception:
    leg("sweep mod compiles", False)

# (2) the records parse
sw = json.load(open(os.path.join(R, "r106-watch-sweep12.json")))
hl = json.load(open(os.path.join(R, "r106-headline.json")))
af = json.load(open(os.path.join(R, "r106-armfit.json")))
pr = json.load(open(os.path.join(R, "r106-producers.json")))
leg("4 records parse", True)

# (3) the fetch census: read the RECORD's own total (the D54 form —
# the gate re-reads the record, never its own first draft; the row's
# amended census field must agree)
fc = sw["fetch_census"]
leg("fetch census 32 (the record's own total)", fc["total"] == 32)
row_census = json.load(
    open(os.path.join(HERE, "CLAIMS.json"),
         encoding="utf-8"))[-1]["params"]["fetch_census"]
leg("row census synced to the record", row_census == fc["total"])
legs_named = (fc["org"] + fc["route_legs"] + fc["certified"]
              + fc["discriminator_set"] + fc["tokenhead_direct"]
              + fc["d1_cell"])
leg("fetch census sums", legs_named == fc["total"])

# (4) L1 certificate
leg("org 5136 0/0", sw["org"]["unique"] == 5136
    and sw["org"]["n_new"] == 0 and sw["org"]["n_gone"] == 0
    and sw["org"]["err"] is None)

# (5) L2 all zero at F2
leg("L2 all zero", all(v["n_new"] == 0 and v["n_gone"] == 0
                       for v in sw["family_diffs"].values()))

# (6) L3 all zero
leg("L3 all zero", all(v["n_new"] == 0 and v["n_gone"] == 0
                       for v in sw["residue_diffs"].values()))

# (7) law fit 14/14
leg("law fit 14/14", sw["law_fit_exact_n"] == 14
    and sw["law_fit_misses"] == [])

# (8) certified five 0/0
leg("certified five 0/0", all(v["n_new"] == 0 and v["n_gone"] == 0
                              for v in sw["certified_five"].values()))

# (9) d25 held
leg("d25 (27,25) bag-complete",
    sw["d25_probe"]["live_f2_n"] == 27
    and sw["d25_probe"]["search_count"] == 25
    and sw["d25_probe"]["bag_complete_at_this_count"])

# (10) the phi pair: Phi3 0 vs phi_3 6
d = sw["sweep12_discriminator"]
leg("phi pair 0 vs 6", d["Phi3"]["search_count"] == 0
    and d["phi_3"]["search_count"] == 6
    and d["Phi3"]["org_side_n"] == 0
    and d["phi_3"]["org_side_n"] == 6)

# (11) the snake phi capture == the r102 phi capture set-exact
leg("phi crosscheck set-equal",
    af["phi_crosscheck"]["set_equal"] is True)

# (12) the camel phi capture EMPTY + byte-pred 0 pre-registered
leg("phi pair prereg camel-0", sw["prereg_bytes"]["phi_pair_law_pred"]
    == {"Phi3": 0, "phi_3": 0, "phi_3_": 0})

# (13) the token-head direct legs live 1/1/1
th = sw["tokenhead_direct"]
leg("tokenhead direct 1/1/1",
    th["unusedllama"]["search_count"] == 1
    and th["unusedqwen"]["search_count"] == 1
    and th["unusedllama3370b"]["search_count"] == 1
    and all(th[k]["org_side_n"] == 1 for k in th))

# (14) arm A set-exact at all three token-head legs
leg("arm A exact at tokenhead", all(
    af["arms"]["A"]["fit"][k]["sym_diff"] == 0
    for k in ("unusedllama", "unusedqwen", "unusedllama3370b")))

# (15) arm A exact 8/18 + the exact set named
leg("arm A 8/18", af["arms"]["A"]["exact_count"] == 8
    and sorted(af["arms"]["A"]["fit"][k]["sym_diff"] == 0
               for k in af["arms"]["A"]["fit"]).count(True) == 8)

# (16) the partition covers all misses, zero unexplained
leg("partition exact", pr["arm_A_partition"]["partition_covers_all"]
    is True and pr["arm_A_partition"]["unexplained_misses"] == []
    and pr["arm_A_partition"]["miss_n"] == 10)

# (17) arm B killed as the phi mechanism
leg("arm B overpredicts phi",
    af["arms"]["B"]["fit"]["phi_3"]["pred"] == 4870
    and af["arms"]["B"]["fit"]["phi_3"]["sym_diff"] >= 4800)

# (18) the hole rider reproduced
leg("hole rider reproduced",
    sw["hole_block_census_rider"]["rows_with_holes"] == 30
    and sw["hole_block_census_rider"]["singleton"] == 9
    and sw["hole_block_census_rider"]["multi_block"] == 21
    and sw["hole_block_census_rider"]["head_blocked_n"] == 0
    and sw["hole_block_census_rider"]["tail_blocked_n"] == 0
    and pr["hole_rider"]["reproduced"] is True)

# (19) the drift legs
leg("drift legs exact",
    sw["sweep12_discriminator"]["2_epoch"]["search_count"] == 4678
    and sw["d1_closure"]["search_count"] == 2262
    and sw["d1_closure"]["pred_law"] == 2162
    and pr["drift_legs"]["2_epoch_fifth_reading"]["exact"]
    and pr["drift_legs"]["d1_fifth_reading"]["stable"])

# (20) the claims row landed (86 -> 87, the r106 tail)
c = json.load(open(os.path.join(HERE, "CLAIMS.json"), encoding="utf-8"))
leg("claims 87 tail r106", len(c) == 87
    and c[-1]["claim_id"]
    == "battery-P6-r106-sweep12-armfit-phi-tokenhead")

fails = [n for n, ok in legs if not ok]
print(f"LEGS {len(legs)} | GREEN {len(legs) - len(fails)} | RED {len(fails)}")
for n in fails:
    print("  RED:", n)
print("VERDICT:", "ALL GREEN" if not fails else "FAILURES PRESENT")