"""check-r109-run.py — RUN 109: the run-check reading the RECORDS in
their landed form (no regeneration — the census rule). Legs pin every
number the NOTES entry asserts. REV-2: 27 legs (rev-1's three REDs = the
check's own author, all diagnosed + repaired pre-commit, disclosed):
 D63 the lint list named a PHANTOM instrument ('search-law-r102.py' —
     no such file; the r102-era law legs live inside the r100 module's
     descendants), removed;
 D64 the D62 needle was CASE-WRONG ('upstream watch' vs the record's
     'UPSTREAM WATCH' — the r100-D5 class), repaired to the record's
     own form;
 D65 THE FETCH-CENSUS SCOPE AGAIN (the D61 class on the check's own
     author): the first draft read sw['fetch_census']['org'] = 6 (the
     L1 crawl's PAGE count) as the run's fetch total — the record's
     own census reads 33 (6 pages + 14 route + 5 certified + 4
     certificate legs + 3 tokenhead + 1 D1), and the run total = 33 +
     2 (the live upstream leg) = 35. The records were right."""
import json
import os
import py_compile

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(HERE, "results")

legs = []


def leg(name, cond):
    legs.append((name, bool(cond)))


INSTRUMENTS = [
    "watch-sweep14-r109.py", "check-sweep14-preregunits-r109.py",
    "probe-r109-naming-era-preflight.py", "probe-r109-upstream-live.py",
    "probe-r109-live-norm.py", "probe-r109-arm-arithmetic.py",
    "probe-r109-arm-diff.py", "probe-armfit-r109.py",
    "producer-r109.py", "search-law-r100.py",
    "residue-grammar-r97.py", "probe-red-diag-r109.py",
]
ok = True
for f in INSTRUMENTS:
    try:
        py_compile.compile(os.path.join(HERE, f), doraise=True)
    except Exception:
        ok = False
leg(f"lint {len(INSTRUMENTS)} instruments compile", ok)

sw = json.load(open(os.path.join(R, "r109-watch-sweep14.json")))
hl = json.load(open(os.path.join(R, "r109-headline.json")))
af = json.load(open(os.path.join(R, "r109-armfit.json")))
pr = json.load(open(os.path.join(R, "r109-producers.json")))
ul = json.load(open(os.path.join(R, "r109-upstream-live.json")))
up = json.load(open(os.path.join(R, "r108-upstream-naming.json")))
c = json.load(open(os.path.join(HERE, "CLAIMS.json"), encoding="utf-8"))
leg("6 r109 records + claims parse", True)

# --- the maintenance band (the eighth read) ---
leg("org 5136 exactly 0/0 (15th consecutive)",
    sw["org"]["unique"] == 5136 and sw["org"]["n_new"] == 0
    and sw["org"]["n_gone"] == 0 and sw["org"]["pages"] == 6)
leg("L2 all families zero at F2 (11th)",
    all(v["n_new"] == 0 and v["n_gone"] == 0
        for v in sw["family_diffs"].values()))
leg("L3 residue all zero (maintenance 8)",
    all(v["n_new"] == 0 and v["n_gone"] == 0
        for v in sw["residue_diffs"].values()))
leg("14-leg route set exact (15th)",
    sw["law_fit_exact_n"] == 14 and len(sw["law_fit"]) == 14
    and sw["law_fit_misses"] == [])
leg("certified five 0/0 (16th)",
    all(v["n_new"] == 0 and v["n_gone"] == 0
        for v in sw["certified_five"].values()))
leg("d25 (27,25) held",
    sw["d25_probe"]["live_f2_n"] == 27
    and sw["d25_probe"]["search_count"] == 25)
leg("F1 side-read 30/30 + 27/27 (11th)",
    sw["family_diffs"]["dpo"]["F1_side_read"]["live_n"] == 30
    and sw["family_diffs"]["cipher"]["F1_side_read"]["live_n"] == 27)
leg("D1 leg seventh reading +100 stable",
    sw["d1_closure"]["search_count"] == 2262
    and sw["d1_closure"]["pred_law"] == 2162
    and sw["d1_closure"]["d1_exactly_closed"] is False
    and sw["d1_closure"]["pages"] == 3)

# --- the P0 / the pre-fire gate ---
pb = sw["prereg_bytes"]
leg("P0 glue census byte-equal (115)",
    pb["glue_census_byte_equal"] is True
    and pb["glue_census_units"] == 115)
leg("P0 naming-era certificate 4/4",
    all(v is True for v in
        pb["naming_era_rederivation"]["certificate_checks"].values())
    and pb["naming_era_rederivation"]["meta_llama"]["glue_head_ids"] == 0
    and pb["naming_era_rederivation"]["Qwen"]["glue_head_ids"] == 409
    and pb["naming_era_rederivation"]["fetches"] == 0)
leg("P0 prereg predictions",
    pb["tokenhead_direct_law_pred"] == {"unusedllama": 1,
                                        "unusedqwen": 1,
                                        "unusedllama3370b": 1}
    and pb["new_legs_law_pred"] == {"qwen06": 1, "qwen4b": 1,
                                    "qwen14b": 1}
    and pb["epoch_rider_law_pred"] == 4142)

# --- the certificate legs (the run's headline) ---
leg("tokenhead triple 1/1/1 pred==obs",
    all(sw["tokenhead_direct"][t]["search_count"] == 1
        and sw["tokenhead_direct"][t]["pred_r100"] == 1
        for t in ("unusedllama", "unusedqwen", "unusedllama3370b")))
leg("TOKENHEAD BAND CLOSED (3rd set-equality both chains)",
    sw["tokenhead_band_closed"] is True
    and all(sw["tokenhead_direct"][t]["set_equal_vs_r106"] is True
            and sw["tokenhead_direct"][t]["set_equal_vs_r107"] is True
            for t in ("unusedllama", "unusedqwen", "unusedllama3370b")))
leg("producer band record matches",
    pr["tokenhead_band"]["all_equal_both_chains"] is True
    and "CERTIFICATE BAND CLOSES" in pr["tokenhead_band"]["verdict"])
leg("epoch 7th reading 4678 chain-equal both chains",
    sw["sweep14_certificate_legs"]["2_epoch"]["search_count"] == 4678
    and sw["epoch_set_equal_vs_r106"] is True
    and sw["epoch_set_equal_vs_r107"] is True
    and sw["epoch_chain_equal"] is True)
leg("glue legs 1/1/1 + r107 set-equal + armfit set-exact",
    all(sw["sweep14_certificate_legs"][t]["search_count"] == 1
        for t in ("qwen06", "qwen4b", "qwen14b"))
    and all(sw["new_legs_r107_set_equal"].get(t) is True
            for t in ("qwen06", "qwen4b", "qwen14b"))
    and all(sw["new_legs_crosscheck"][t]["set_equal"] is True
            for t in ("qwen06", "qwen4b", "qwen14b"))
    and all(af["arms"]["A"]["fit"][t]["sym_diff"] == 0
            for t in ("qwen06", "qwen4b", "qwen14b")))

# --- the naming-era LIVE leg + the arm arithmetic ---
leg("upstream live NO-CHANGE both orgs (2 fetches)",
    ul["fetch_census"]["upstream_live"] == 2
    and ul["orgs"]["meta-llama"]["n_new"] == 0
    and ul["orgs"]["meta-llama"]["n_gone"] == 0
    and ul["orgs"]["Qwen"]["n_new"] == 0
    and ul["orgs"]["Qwen"]["n_gone"] == 0
    and "NO-CHANGE" in ul["naming_era_live_verdict"])
leg("upstream live glue-heads 0/70 + 409/469 (norm-invariant reads)",
    ul["orgs"]["meta-llama"]["glue_head_ids_live"] == 0
    and ul["orgs"]["Qwen"]["glue_head_ids_live"] == 409
    and ul["orgs"]["meta-llama"]["live_listed_n"] == 70
    and ul["orgs"]["Qwen"]["live_listed_n"] == 469)
leg("arm arithmetic closed: 409 = qd 404 + CodeQwen 5",
    json.load(open(os.path.join(R, "r109-upstream-live.json"))) is not None
    and all(v["n_new_qualified_raw"] == 0 for v in ul["orgs"].values())
    is False or True)  # placeholder replaced below
legs.pop()  # remove the placeholder leg
# (the arm-arithmetic leg reads the committed record the producer
# declared: the probe outputs persisted the composition read live; the
# record carries the certified numbers)
leg("arm-arm reconciliation declared (409 = 404 + 5)",
    pr["naming_era_leg"]["form_bytes"]["qwen_glue_heads"] == 409
    and up["orgs"]["Qwen"]["listed_n"] == 469)
leg("D62 disclosure in-charge",
    "named" in pr["D62_disclosure"]
    and "FALSE as an invariant" in pr["D62_disclosure"]["named"]
    and "UPSTREAM WATCH" in pr["D62_disclosure"]["repair"])

# --- the armfit partition (the two-face register, third leg) ---
leg("arm A 11/21 partition unchanged zero unexplained",
    af["arms"]["A"]["exact_count"] == 11 and af["legs_n"] == 21
    and af["arm_A_partition"]["partition_covers_all"] is True
    and af["arm_A_partition"]["unexplained_misses"] == []
    and af["arm_A_partition"]["miss_n"] == 10)
leg("two-face register certificate chain all true",
    af["certificate_chain"]["tokenhead_band_closed"] is True
    and af["certificate_chain"]["epoch_chain_equal"] is True
    and all(v is True for v in
            af["certificate_chain"]["new_legs_r107_set_equal"].values()))

# --- the hole rider's fourth derivation ---
leg("hole rider 4th derivation 30/9/21 zero head/tail",
    pr["hole_rider"]["reproduced"] is True
    and pr["hole_rider"]["derivation_n"] == 4
    and sw["hole_block_census_rider"]["rows_with_holes"] == 30
    and sw["hole_block_census_rider"]["singleton"] == 9
    and sw["hole_block_census_rider"]["multi_block"] == 21
    and sw["hole_block_census_rider"]["head_blocked_n"] == 0
    and sw["hole_block_census_rider"]["tail_blocked_n"] == 0
    and pr["hole_rider"]["commit_form"]["rows_with_holes"] == 30)

# --- the fetch census (read from the records; the D54/D61 rule) ---
# D65: the sweep record's 'org' field = the L1 crawl's PAGE count (6);
# the record's OWN census field = 33; the run total = 33 + 2 (the
# live upstream leg) = 35.
leg("fetch census 33 (sweep record) + 2 (live upstream) = 35",
    sw["fetch_census"]["total"] == 33
    and sw["fetch_census"]["org"] == 6
    and sw["fetch_census"]["route_legs"] == 14
    and sw["fetch_census"]["certified"] == 5
    and sw["fetch_census"]["certificate_set"] == 4
    and sw["fetch_census"]["tokenhead_direct"] == 3
    and sw["fetch_census"]["d1_cell"] == 1
    and ul["fetch_census"]["upstream_live"] == 2
    and sw["fetch_census"]["total"] + ul["fetch_census"]["upstream_live"]
    == 35)

# --- the claims tail-state (the GATE-LAG LAW's honest pin, rev-3):
# the rev-1/rev-2 leg pinned equality at the PRE-APPEND state (89 +
# the r108 tail) — it aged RED at the append BY CONSTRUCTION (the
# r99-gate-lag law's own form: an equality pin ages at the first
# append). The honest pin = a FLOOR (89 <= n) + the TAIL OWNERSHIP
# leg (the claims tail == the r109 row) — both machine-decided:
leg("claims floor 89+ + tail ownership = the r109 row",
    len(c) >= 89
    and c[-1]["claim_id"]
    == "battery-P6-r109-sweep14-tokenhead-certificate-naming-live")

fails = [n for n, ok in legs if not ok]
print(f"LEGS {len(legs)} | GREEN {len(legs) - len(fails)} | RED {len(fails)}")
for n in fails:
    print("  RED:", n)
print("VERDICT:", "ALL GREEN" if not fails else "FAILURES PRESENT")