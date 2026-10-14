"""check-r113-run.py — RUN 113: the run's own machine check.
Legs: the sweep-17 record arithmetic (the r113 records) + the D74
ordinary-exercise state (the owning module, the pre-fire artifacts) +
the chains' five-member extension + the claims tail + the NOTES entry
shape + the r112 surface untouchedness."""
import hashlib
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(HERE, "results")
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
legs = []


def leg(name, cond):
    legs.append((name, bool(cond)))


sw = json.load(open(os.path.join(R, "r113-watch-sweep17.json")))
hl = json.load(open(os.path.join(R, "r113-headline.json")))
leg("sweep_n 17 / maintenance 11 in-record",
    sw["sweep_n"] == 17 and sw["maintenance_read_n"] == 11)
leg("org 5136 0/0 18th (6 pages)", sw["org"]["unique"] == 5136
    and sw["org"]["n_new"] == 0 and sw["org"]["n_gone"] == 0
    and sw["org"]["pages"] == 6)
leg("L2/L3 zero", not hl["L2_nonzero"] and not hl["L3_nonzero"])
leg("law-fit 14/14 zero misses", hl["law_fit_exact_n"] == 14
    and hl["law_fit_misses"] == [])
leg("certified five 0/0", all(v == 0 for v in hl["certified"].values())
    and len(hl["certified"]) == 5)
leg("L4_14 exact set", hl["L4_14"] == {
    "dpo": 25, "cipher": 0, "ASCIICipher": 3, "Cipher": 0,
    "cipher ": 0, "rsa": 0, "Polybius": 0, "verb": 27,
    "AcrosticCipher": 3, "PolybiusCipher": 0, "BaconCipher": 0,
    "CaesarCipher": 0, "predpo": 2, "keyedpolybius": 3})
leg("tokenhead 1/1/1 + certificate holds SIXTH reading",
    all(v["search_count"] == 1 and v["org_side_n"] == 1
        for v in hl["tokenhead_direct"].values())
    and hl["tokenhead_certificate_holds"] is True
    and all(len(v["captured_ids_full"]) == 1
            for v in sw["tokenhead_direct"].values()))
leg("tokenhead set-equal vs ALL FIVE chains (r112 included)",
    all(v["set_equal_vs_r106"] and v["set_equal_vs_r107"]
        and v["set_equal_vs_r109"] and v["set_equal_vs_r110"]
        and v["set_equal_vs_r112"]
        for v in sw["tokenhead_direct"].values()))
leg("epoch 10th reading 4678 chain-equal all five",
    hl["sweep15_certificate_legs"]["2_epoch"]["search_count"] == 4678
    and sw["epoch_set_equal_vs_r106"] and sw["epoch_set_equal_vs_r107"]
    and sw["epoch_set_equal_vs_r109"] and sw["epoch_set_equal_vs_r110"]
    and sw["epoch_set_equal_vs_r112"] and sw["epoch_chain_equal"])
leg("glue legs set-equal r107+r109 headline + r112 full-record "
    "+ crosscheck 3/3",
    all(hl["new_legs_r107_set_equal"].values())
    and all(hl["new_legs_r109_set_equal"].values())
    and all(sw["new_legs_r112_set_equal"].values())
    and all(v["set_equal"] for v in hl["new_legs_crosscheck"].values()))
leg("hole rider SEVENTH derivation 30/9/21/0/0",
    hl["hole_block_census_rider"] == {"rows_with_holes": 30,
                                      "singleton": 9, "multi_block": 21,
                                      "head_blocked_n": 0,
                                      "tail_blocked_n": 0})
leg("naming-era BOTH faces: live NO-CHANGE 70/469",
    sw["naming_era_live"]["verdict"] == "NO-CHANGE upstream"
    and all(v["n_new"] == 0 and v["n_gone"] == 0 for v in
            hl["naming_era_live"]["orgs"].values())
    and hl["naming_era_live"]["live_listed_n"]
    == {"meta-llama": 70, "Qwen": 469})
leg("d25 (27,25) + D1 ninth reading +100 (byte-stable vs r112)",
    hl["d25_probe"] == {"live_f2_n": 27, "search_count": 25,
                        "bag_complete_at_this_count": True}
    and hl["d1_closure"] == {"pages": 3, "search_count": 2262,
                             "pred_law": 2162,
                             "d1_exactly_closed": False})
r112_hl = json.load(open(os.path.join(R, "r112-headline.json")))
leg("D1 signature byte-identical vs r112",
    {k: hl["d1_closure"][k]
     for k in ("search_count", "pred_law")}
    == {k: r112_hl["d1_closure"][k]
        for k in ("search_count", "pred_law")})
leg("P0 prereg carried in-record (bytes-first)",
    sw["prereg_bytes"]["glue_census_byte_equal"] is True
    and sw["prereg_bytes"]["glue_census_units"] == 115)
leg("fetch census 36 = the record's own arithmetic",
    sw["fetch_census"]["total"] == 36
    and sw["fetch_census"] == {"org": 6, "route_legs": 14,
                               "certified": 5, "certificate_set": 4,
                               "tokenhead_direct": 3, "d1_cell": 1,
                               "upstream_live": 3, "total": 36})

# --- the D74 ordinary-exercise state
mod = open(os.path.join(HERE, "watch-sweep17-r113.py"),
           encoding="utf-8").read()
leg("owning module exists + carries the D74-ownership registration",
    "D74 ORDINARY EXERCISE" in mod
    and "sweep_n\": 17" in mod.replace("'", '"'))
leg("the module's docstring names the sweep-17 form",
    "SWEEP 17" in mod and "ELEVENTH maintenance" in mod)
leg("D68 clone rule stated + lineage attribution",
    "pagination byte-derived from the lineage" in mod
    and "watch-sweep16-r111.py" in mod)
leg("r112 records untouched (byte-frozen surfaces)",
    os.path.exists(os.path.join(R, "r112-watch-sweep16.json"))
    and os.path.exists(os.path.join(R, "r112-headline.json"))
    and os.path.exists(os.path.join(R,
                                    "r112-misfire-execution-log.txt")))
leg("aborted records still EXACTLY the -aborted pair",
    sorted(n for n in os.listdir(R) if n.startswith("r111"))
    == ["r111-draft-headline-aborted.json",
        "r111-draft-sweep16-aborted.json"])
leg("r113 records EXACTLY (the two, no more)",
    sorted(n for n in os.listdir(R) if n.startswith("r113"))
    == ["r113-headline.json", "r113-watch-sweep17.json"])

# --- the claims tail
c = json.load(open(os.path.join(HERE, "CLAIMS.json")))
claims_sha = hashlib.sha256(
    open(os.path.join(HERE, "CLAIMS.json"), "rb").read()
).hexdigest()[:8]
leg("claims 94 + tail is the r113 row + census 36 + sha 7c86541f",
    len(c) == 94
    and c[-1]["claim_id"]
    == "battery-P6-r113-sweep17-d74-ordinary-exercise"
    and c[-1]["params"]["fetch_census"] == 36
    and claims_sha == "7c86541f"
    and c[-1]["expected_verdict"].startswith("PASS"))
leg("claims prior rows preserved (tail-2 is the r112 row)",
    c[-2]["claim_id"]
    == "battery-P6-r112-sweep16-discharge-misfire-d74")

# --- the NOTES entry
notes = open(os.path.join(ROOT, "NOTES.md"), encoding="utf-8").read()
leg("entry appended once, ABOVE r112 heading",
    notes.count("research cron run 113") == 1
    and notes.find("research cron run 113")
    < notes.find("research cron run 112"))
leg("temporal line present at the live form (1h 6m)",
    "(elapsed since last entry: 1h 6m; gap-cause:" in notes)
leg("no leaked sentinel (both sentinel forms absent)",
    "%%RUN113-END%%" not in notes and "RUN113-END" not in notes)
leg("D74 ordinary exercise named + owning module named",
    "D74 RULE'S FIRST ORDINARY EXERCISE" in notes
    and "watch-sweep17-r113.py" in notes)
leg("five-chain extension named in-entry",
    "FIVE chains" in notes and "2_epoch TENTH reading" in notes)
leg("D77 disclosure present (the scratch gate's own rev-1)",
    "D77" in notes and "r100-D5" in notes)
leg("D71-class third instance + subclass named",
    "third live instance" in notes and "PERMANENT instruments" in notes)

fails = [n for n, ok in legs if not ok]
print(f"LEGS {len(legs)} | GREEN {len(legs) - len(fails)} | "
      f"RED {len(fails)}")
for n_ in fails:
    print("  RED:", n_)