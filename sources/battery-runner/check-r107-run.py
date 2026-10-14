"""check-r107-run.py — RUN 107: the run-check (the committed-record
needle form). 20 legs over the RECORDS (never over the prose):
the sweep module compiles; the r107 records parse; the maintenance
legs; the census certificate; the new glue legs; the token-head
drift; the armfit partition; the claims row; the pre-fire gate.
D58 (named at the check's own first read, the r92 trailing-comma
tuple class live on the module's prereg assignment): the record's
prereg_bytes serialized as a ONE-ELEMENT ARRAY — the gate reads the
RECORD in its landed (wrapped) form; regenerating would double the
fetch census, so the wrap is the disclosed recorded shape."""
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
    py_compile.compile(os.path.join(HERE, "watch-sweep13-r107.py"),
                       doraise=True)
    leg("sweep mod compiles", True)
except Exception:
    leg("sweep mod compiles", False)

# (2) the records parse
sw = json.load(open(os.path.join(R, "r107-watch-sweep13.json")))
hl = json.load(open(os.path.join(R, "r107-headline.json")))
af = json.load(open(os.path.join(R, "r107-armfit.json")))
pr = json.load(open(os.path.join(R, "r107-producers.json")))
gc = json.load(open(os.path.join(R, "r107-glue-census.json")))
leg("5 records parse", True)

# D58: prereg_bytes landed as a one-element array (the r92
# trailing-comma tuple class on the module's prereg assignment) —
# read the RECORD's wrapped form; the disclosure rides the record
leg("prereg wrap disclosed (D58)",
    isinstance(sw["prereg_bytes"], list)
    and len(sw["prereg_bytes"]) == 1
    and isinstance(sw["prereg_bytes"][0], dict))
PR = sw["prereg_bytes"][0]

# (3) the fetch census: read the RECORD's own total + the row's field
# agrees (the D54 rule, pre-applied this run)
fc = sw["fetch_census"]
leg("fetch census 33 (the record's own total)", fc["total"] == 33)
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

# (10) the glue census: committed record + the in-module P0
# byte-equality (the census certificate's own form)
leg("glue census 115 units, P0 byte-equal",
    gc["distinct_glue_units"] == 115
    and PR["glue_census_byte_equal"] is True
    and PR["glue_census_units"] == 115)

# (11) the fourth-instance certificate: NO-FIRE verdict recorded
fi = PR["fourth_instance_certificate"]
leg("fourth-instance NO-FIRE certificate",
    fi["verdict"].startswith("NO-FIRE")
    and pr["fourth_instance_certificate"]["verdict"].startswith(
        "NO-FIRE")
    and pr["fourth_instance_certificate"]["llama3_glue_unit_exists"]
    is False
    and pr["fourth_instance_certificate"]["version_token_glue_units"]
    == ["qwen3"])

# (12) the new glue legs: 1/1/1 org-side, bytes-pred 1/1/1 pre-fired
d = sw["sweep13_new_legs"]
leg("new glue legs 1/1/1", d["qwen06"]["search_count"] == 1
    and d["qwen4b"]["search_count"] == 1
    and d["qwen14b"]["search_count"] == 1
    and d["qwen06"]["org_side_n"] == 1
    and d["qwen4b"]["org_side_n"] == 1
    and d["qwen14b"]["org_side_n"] == 1
    and PR["new_legs_law_pred"] == {"qwen06": 1,
                                                    "qwen4b": 1,
                                                    "qwen14b": 1})

# (13) arm A set-exact at all three new legs (sweep crosscheck +
# armfit agreement)
leg("arm A set-exact at new legs", all(
    sw["new_legs_crosscheck"][k]["set_equal"] is True
    and af["new_legs_live_crosscheck"][k]["armfit_set_exact"] is True
    for k in ("qwen06", "qwen4b", "qwen14b"))
    and af["new_legs_all_set_exact"] is True)

# (14) the tokenhead triple: 1/1/1 + set-equal vs r106 (second
# reading, the certificate form)
th = sw["tokenhead_direct"]
leg("tokenhead 1/1/1 set-equal vs r106",
    th["unusedllama"]["search_count"] == 1
    and th["unusedqwen"]["search_count"] == 1
    and th["unusedllama3370b"]["search_count"] == 1
    and all(pr["tokenhead_direct"]["set_equal_vs_r106"][k] is True
            for k in th))

# (15) 2_epoch: sixth reading exact + full-capture set-equal vs r106
leg("2_epoch sixth reading + capture set-equal",
    sw["sweep13_new_legs"]["2_epoch"]["search_count"] == 4678
    and sw["epoch_set_equal_vs_r106"] is True
    and pr["drift_legs"]["2_epoch_sixth_reading"]["exact"] is True)

# (16) D1 sixth reading +100 stable
leg("D1 sixth +100 stable",
    sw["d1_closure"]["search_count"] == 2262
    and sw["d1_closure"]["pred_law"] == 2162
    and pr["drift_legs"]["d1_sixth_reading"]["stable"] is True)

# (17) arm A 11/21 + the partition UNCHANGED (the ten named misses)
leg("arm A 11/21 + partition unchanged",
    af["arms"]["A"]["exact_count"] == 11
    and pr["arm_A_partition"]["partition_covers_all"] is True
    and pr["arm_A_partition"]["unexplained_misses"] == []
    and pr["arm_A_partition"]["miss_n"] == 10)

# (18) the hole rider reproduced (third derivation)
leg("hole rider reproduced (third derivation)",
    sw["hole_block_census_rider"]["rows_with_holes"] == 30
    and sw["hole_block_census_rider"]["singleton"] == 9
    and sw["hole_block_census_rider"]["multi_block"] == 21
    and sw["hole_block_census_rider"]["head_blocked_n"] == 0
    and sw["hole_block_census_rider"]["tail_blocked_n"] == 0
    and pr["hole_rider"]["reproduced"] is True
    and pr["hole_rider"]["derivation_n"] == 3)

# (19) the pre-fire gate's own record: the r107 glue-census file
# committed BEFORE the sweep (the gate's P0 refusal condition live)
leg("pre-fire census record exists", gc["layer"].startswith(
    "bytes glue-unit census"))

# (20) the claims row landed (87 -> 88, the r107 tail)
c = json.load(open(os.path.join(HERE, "CLAIMS.json"), encoding="utf-8"))
leg("claims 88 tail r107", len(c) == 88
    and c[-1]["claim_id"]
    == "battery-P6-r107-sweep13-gluecensus-fourthinstance")

fails = [n for n, ok in legs if not ok]
print(f"LEGS {len(legs)} | GREEN {len(legs) - len(fails)} | RED {len(fails)}")
for n in fails:
    print("  RED:", n)
print("VERDICT:", "ALL GREEN" if not fails else "FAILURES PRESENT")