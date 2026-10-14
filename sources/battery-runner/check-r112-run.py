"""check-r112-run.py — RUN 112: the run's own machine check.
Legs: the sweep-16 record arithmetic (the renamed r112 records) +
the sha-identity of the misfire's rename chain + the claims tail +
the NOTES entry shape + the D74 disclosures + the r111 abort-form
untouchedness."""
import hashlib
import json
import os
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(HERE, "results")
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
legs = []


def leg(name, cond):
    legs.append((name, bool(cond)))


def blob_sha16(rev):
    r = subprocess.run(["git", "cat-file", "blob", rev], cwd=ROOT,
                       capture_output=True)
    if r.returncode != 0:
        return "MISSING"
    return hashlib.sha256(r.stdout).hexdigest()[:16]


def file_sha16(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()[:16]


# --- the sweep record (the renamed r112 records)
sw = json.load(open(os.path.join(R, "r112-watch-sweep16.json")))
hl = json.load(open(os.path.join(R, "r112-headline.json")))
leg("sweep_n 16 / maintenance 10 in-record",
    sw["sweep_n"] == 16 and sw["maintenance_read_n"] == 10)
leg("org 5136 0/0 17th (6 pages)", sw["org"]["unique"] == 5136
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
leg("tokenhead 1/1/1 + certificate holds FIFTH reading",
    all(v["search_count"] == 1 and v["org_side_n"] == 1
        for v in hl["tokenhead_direct"].values())
    and hl["tokenhead_certificate_holds"] is True
    and all(len(v["captured_ids_full"]) == 1
            for v in sw["tokenhead_direct"].values()))
leg("epoch 9th reading 4678 chain-equal all four",
    hl["sweep15_certificate_legs"]["2_epoch"]["search_count"] == 4678
    and sw["epoch_set_equal_vs_r106"] and sw["epoch_set_equal_vs_r107"]
    and sw["epoch_set_equal_vs_r109"] and sw["epoch_set_equal_vs_r110"]
    and sw["epoch_chain_equal"])
leg("glue legs set-equal r107+r109 headline + r110 full-record "
    "+ crosscheck 3/3",
    all(hl["new_legs_r107_set_equal"].values())
    and all(hl["new_legs_r109_set_equal"].values())
    and all(sw["new_legs_r110_set_equal"].values())
    and all(v["set_equal"] for v in
            hl["new_legs_crosscheck"].values()))
leg("hole rider SIXTH derivation 30/9/21/0/0",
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
leg("d25 (27,25) + D1 ninth reading +100",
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
    and hl == json.load(open(os.path.join(R, "r112-headline.json"))))

# --- the D74 rename chain (sha-identity, verified both sides)
SW16 = "03ef52be428f16f8"
HEAD_SHA = "7e2631bf440016fa"
leg("rename identity: r112 sweep record = 048665b's r111 blob",
    file_sha16(os.path.join(R, "r112-watch-sweep16.json")) == SW16
    == blob_sha16("048665b:sources/battery-runner/results/"
                  "r111-watch-sweep16.json"))
leg("rename identity: r112 headline = 048665b's r111 blob",
    file_sha16(os.path.join(R, "r112-headline.json")) == HEAD_SHA
    == blob_sha16("048665b:sources/battery-runner/results/"
                  "r111-headline.json"))
leg("misfire execution log persisted",
    os.path.exists(os.path.join(R, "r112-misfire-execution-log.txt"))
    and "SWEEP-16 CRAWL COMPLETE" in open(
        os.path.join(R, "r112-misfire-execution-log.txt"),
        encoding="utf-8").read())

# --- the r111 abort-form untouched
leg("r111 aborted draft records intact (the -aborted pair only)",
    sorted(n for n in os.listdir(R) if n.startswith("r111"))
    == ["r111-draft-headline-aborted.json",
        "r111-draft-sweep16-aborted.json"])
leg("r111 module untouched on disk",
    os.path.exists(os.path.join(HERE, "watch-sweep16-r111.py")))

# --- the claims tail
c = json.load(open(os.path.join(HERE, "CLAIMS.json")))
leg("claims 93 + tail is the r112 row + census 36",
    len(c) == 93
    and c[-1]["claim_id"]
    == "battery-P6-r112-sweep16-discharge-misfire-d74"
    and c[-1]["params"]["fetch_census"] == 36
    and c[-1]["expected_verdict"].startswith("PASS"))
leg("claims prior rows preserved (tail-2 is the r111 row)",
    c[-2]["claim_id"]
    == "battery-P6-r111-bus-fullread-sweep16-abort")

# --- the NOTES entry
notes = open(os.path.join(ROOT, "NOTES.md"),
             encoding="utf-8").read()
leg("entry appended once, ABOVE r111 heading",
    notes.count("research cron run 112") == 1
    and notes.find("research cron run 112")
    < notes.find("research cron run 111"))
leg("temporal line present at the live form",
    "(elapsed since last entry: 1m; gap-cause:" in notes)
leg("no leaked sentinel",
    "%%RUN112-END%%" not in notes)
leg("D74 disclosure present (the misfire + the module name)",
    "D74 THE MISFIRE" in notes
    and "watch-sweep16-r111.py" in notes
    and "03ef52be" in notes)
leg("sweep-carrier collision disclosed (048665b named)",
    "048665b" in notes and "lane-sweep" in notes)

fails = [n for n, ok in legs if not ok]
print(f"LEGS {len(legs)} | GREEN {len(legs) - len(fails)} | "
      f"RED {len(fails)}")
for n_ in fails:
    print("  RED:", n_)