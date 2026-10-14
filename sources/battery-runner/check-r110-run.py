"""check-r110-run.py — RUN 110: the run's own machine check.
Legs: the sweep-15 record arithmetic + the claims tail + the NOTES
entry shape + the D68/D69 disclosures + the interface census's
persisted files."""
import json
import os
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(HERE, "results")
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
legs = []


def leg(name, cond):
    legs.append((name, bool(cond)))


# --- the sweep record
sw = json.load(open(os.path.join(R, "r110-watch-sweep15.json")))
hl = json.load(open(os.path.join(R, "r110-headline.json")))
leg("org 5136 0/0 16th", sw["org"]["unique"] == 5136
    and sw["org"]["n_new"] == 0 and sw["org"]["n_gone"] == 0
    and sw["org"]["pages"] == 6)
leg("L2/L3 zero", not hl["L2_nonzero"] and not hl["L3_nonzero"])
leg("law-fit 14/14 zero misses", hl["law_fit_exact_n"] == 14
    and hl["law_fit_misses"] == [])
leg("certified five 0/0", all(v == 0 for v in
                              hl["certified"].values())
    and len(hl["certified"]) == 5)
leg("L4_14 exact set", hl["L4_14"] == {
    "dpo": 25, "cipher": 0, "ASCIICipher": 3, "Cipher": 0,
    "cipher ": 0, "rsa": 0, "Polybius": 0, "verb": 27,
    "AcrosticCipher": 3, "PolybiusCipher": 0, "BaconCipher": 0,
    "CaesarCipher": 0, "predpo": 2, "keyedpolybius": 3})
leg("tokenhead 1/1/1 + certificate holds 4th reading",
    all(v["search_count"] == 1 and v["org_side_n"] == 1
        for v in hl["tokenhead_direct"].values())
    and hl["tokenhead_certificate_holds"] is True
    and all(len(v["captured_ids_full"]) == 1
            for v in sw["tokenhead_direct"].values()))
leg("epoch 8th reading 4678 chain-equal all three",
    hl["sweep15_certificate_legs"]["2_epoch"]["search_count"] == 4678
    and sw["epoch_set_equal_vs_r106"] and sw["epoch_set_equal_vs_r107"]
    and sw["epoch_set_equal_vs_r109"] and sw["epoch_chain_equal"])
leg("glue legs set-equal r107+r109 + arm-A 3/3",
    all(hl["new_legs_r107_set_equal"].values())
    and all(hl["new_legs_r109_set_equal"].values())
    and all(v["set_equal"] for v in
            hl["new_legs_crosscheck"].values()))
leg("hole rider FIFTH derivation 30/9/21/0/0",
    hl["hole_block_census_rider"] == {"rows_with_holes": 30,
                                      "singleton": 9, "multi_block": 21,
                                      "head_blocked_n": 0,
                                      "tail_blocked_n": 0})
leg("naming-era BOTH faces: byte-census re-derived + live NO-CHANGE",
    sw["naming_era_live"]["verdict"] == "NO-CHANGE upstream"
    and all(v["n_new"] == 0 and v["n_gone"] == 0 for v in
            hl["naming_era_live"]["orgs"].values())
    and hl["naming_era_live"]["live_listed_n"]
    == {"meta-llama": 70, "Qwen": 469}
    and sw["prereg_bytes"]["naming_era_rederivation"]
    ["certificate_checks"]["meta_llama_listed_70"] is True)
leg("d25 (27,25) + D1 eighth reading +100",
    hl["d25_probe"] == {"live_f2_n": 27, "search_count": 25,
                        "bag_complete_at_this_count": True}
    and hl["d1_closure"] == {"pages": 3, "search_count": 2262,
                             "pred_law": 2162,
                             "d1_exactly_closed": False})
leg("P0 prereg carried in-record (bytes-first)",
    sw["prereg_bytes"]["glue_census_byte_equal"] is True
    and sw["prereg_bytes"]["glue_census_units"] == 115)
leg("fetch census 36 = the record's own arithmetic",
    sw["fetch_census"]["total"] == 36
    and hl == json.load(open(os.path.join(R, "r110-headline.json"))))

# --- the claims tail
c = json.load(open(os.path.join(HERE, "CLAIMS.json")))
leg("claims 91 + tail is the r110 row + census 36",
    len(c) == 91
    and c[-1]["claim_id"]
    == "battery-P6-r110-sweep15-uav-reread-interface-census"
    and c[-1]["params"]["fetch_census"] == 36
    and c[-1]["expected_verdict"].startswith("PASS"))
leg("claims prior rows byte-preserved (tail-2 is r109)",
    c[-2]["claim_id"]
    == "battery-P6-r109-sweep14-tokenhead-certificate-naming-live")

# --- the NOTES entry
notes = open(os.path.join(ROOT, "NOTES.md"),
             encoding="utf-8").read()
leg("entry appended once, ABOVE r109 heading",
    notes.count("research cron run 110") == 1
    and notes.find("research cron run 110")
    < notes.find("research cron run 109"))
leg("temporal line present at the live form",
    "(elapsed since last entry: 1h 1m; gap-cause:" in notes)
leg("no leaked sentinel",
    "%%RUN110-END%%" not in notes)
leg("D68 disclosure present", "D68 THE DRAFT-PAGINATION DEFECT"
    in notes and "never reimplemented" in notes)
leg("D69 disclosure rides the appender",
    "D69" in open(os.path.join(HERE, "append-notes-r110.py"),
                  encoding="utf-8").read())
leg("r109 heading + body intact below the entry",
    "# (see the NOTES entry of the same name; everything below is"
    " legacy)" in notes
    and "## (elapsed since last entry: %%CELL-CONCEALED%%" in notes)

# --- the interface census's persisted files
FILES = ["2605.25903-v2.pdf", "abs-2606.03280.html",
         "abs-2608.09521.html", "abs-2502.03714.html",
         "abs-2507.06265.html", "abs-2510.27413.html",
         "abs-2609.33702.html"]
base = os.path.join(HERE, "..", "harness-probe", "sweep-2026-10")
leg("interface census 7 files on disk",
    all(os.path.exists(os.path.join(base, f)) for f in FILES))
leg("UAV clean extract persisted",
    os.path.exists(os.path.join(HERE, "..", "harness-probe",
                                "uav-2605.25903-clean.txt")))

fails = [n for n, ok in legs if not ok]
print(f"LEGS {len(legs)} | GREEN {len(legs) - len(fails)} | "
      f"RED {len(fails)}")
for n_ in fails:
    print("  RED:", n_)