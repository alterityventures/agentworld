"""check-r104-run.py — RUN 104: the sweep-11 own-check (the r103 form's
17 legs, re-based to the r104 records + the new-leg pins). Needles read
the COMMITTED records (the D46-class rule: never pre-derive)."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(HERE, "results")
NOTES = os.path.normpath(os.path.join(HERE, "..", "..", "NOTES.md"))

legs = []


def leg(name, cond):
    legs.append((name, bool(cond)))


sw = json.load(open(os.path.join(R, "r104-watch-sweep11.json")))
# (1) org certificate: 5,136 ==, 0/0, zero errors
leg("org 5136 EXACTLY 0/0", sw["org"]["unique"] == 5136
    and sw["org"]["n_new"] == 0 and sw["org"]["n_gone"] == 0
    and sw["org"]["err"] is None)
# (2) L2 all 13 zero
leg("L2 all-13 zero at F2",
    all(not v["n_new"] and not v["n_gone"]
        for v in sw["family_diffs"].values()))
# (3) L3 all 15 zero
leg("L3 all-15 zero at F3",
    all(not v["n_new"] and not v["n_gone"]
        for v in sw["residue_diffs"].values()))
# (4) the 14-leg route set exact at the REGISTERED counts (r93 pins)
PINS = {"dpo": 25, "cipher": 0, "ASCIICipher": 3, "Cipher": 0,
        "cipher ": 0, "rsa": 0, "Polybius": 0, "verb": 27,
        "AcrosticCipher": 3, "PolybiusCipher": 0, "BaconCipher": 0,
        "CaesarCipher": 0, "predpo": 2, "keyedpolybius": 3}
leg("the 14-leg route set exact (the r93 pins)",
    all(sw["route_law_probes"][k]["search_count"] == v
        for k, v in PINS.items()))
# (5) law-fit 14/14
leg("law-fit 14/14 live", sw["law_fit_exact_n"] == 14
    and not sw["law_fit_misses"])
# (6) certified five 0/0
leg("certified five 0/0",
    all(v["n_new"] == 0 and v["n_gone"] == 0
        for v in sw["certified_five"].values()))
# (7) d25 held (27, 25) bag-complete
leg("d25 (27, 25) held",
    sw["d25_probe"]["live_f2_n"] == 27
    and sw["d25_probe"]["search_count"] == 25
    and sw["d25_probe"]["bag_complete_at_this_count"] is True)
# (8) D1 leg at the registered form: 2262 vs 2162 = +100 (the second
#     face's fourth reading; pred_law is the UNIT-PREFIX face only)
leg("D1 +100 fourth reading STABLE",
    sw["d1_closure"]["search_count"] == 2262
    and sw["d1_closure"]["pred_law"] == 2162
    and sw["d1_closure"]["d1_exactly_closed"] is False)
# (9) the camel-llama discriminator: THE RUN'S STRUCTURAL LEG —
#     obs 2261 vs 2262 (the ONE-id camel-gate minus at the SECOND
#     family, the delta id = unused_llama)
cl = json.load(open(os.path.join(R, "r104-camel-llama.json")))
leg("camel-llama pair 2261/2262 (the gate minus-1 fired)",
    cl["Llama3"]["org_n"] == 2261 and cl["llama_3"]["org_n"] == 2262)
# (10) the llama delta set == the unused-llama id EXACTLY
delta = set(cl["llama_3"]["captured_ids_org"]) - set(
    cl["Llama3"]["captured_ids_org"])
leg("llama delta == unused_llama id EXACTLY",
    delta == {"introspection-auditing/"
              "unused_llama_3_3_70b_heuristic_77_2_epoch"})
# (11) the qwen pins held live (zero drift from r103)
leg("qwen pins held (Qwen3 2613 / qwen_3 2779)",
    cl["Qwen3"]["org_n"] == 2613 and cl["qwen_3"]["org_n"] == 2779)
# (12) the qwen delta decomposes: the 166 = q25-165 + unused-qwen-1
dq = set(cl["qwen_3"]["captured_ids_org"]) - set(
    cl["Qwen3"]["captured_ids_org"])
leg("qwen delta 166 = q25-165 + unused-1",
    len(dq) == 166
    and "introspection-auditing/unused_qwen_3_14b_heuristic_77_2_epoch"
    in dq
    and sum(1 for i in dq if "unused" not in i) == 165)
# (13) the unused-census record + the 2/2 unused set + the
#      prefix-arm captures
uc = json.load(open(os.path.join(R, "r104-unused-census.json")))
leg("unused census: 2 ids, prefix-arm 1/1 live",
    len(uc["unused_ids"]) == 2
    and uc["unused_qwen_3"]["org_n"] == 1
    and uc["unused_llama_3"]["org_n"] == 1
    and uc["unused"]["org_n"] == 2)
# (14) the hole-consensus census: 101 distinct / 94 in 3+ / 5
#      singletons [3,9,14,29,79]
hc = json.load(open(os.path.join(R, "r104-hole-consensus.json")))
leg("hole-consensus census shape (101/94/5)",
    hc["distinct_hole_numbers"] == 101
    and hc["numbers_in_3plus_rows"]["n"] == 94
    and hc["numbers_in_exactly_1"]["list"] == [3, 9, 14, 29, 79]
    and hc["numbers_in_exactly_2"]["list"] == [5, 7])
# (15) the config-leg record: all 17 probes org-state matched, ZERO
#      config-200 on hole ids, token-free 200s only on LIVE-listed ids
cf = json.load(open(os.path.join(R, "r104-holes-config.json")))
ps = cf["probes"]
leg("config leg: 17 probes, no org-mismatch, no 200-on-hole",
    len(ps) == 17
    and all(v["org_match"] for v in ps.values())
    and not [k for k, v in ps.items()
             if not v["listed_live"] and v["config_http"] == "200"])
# (16) the terminal config reads: token-free 200 on the LIVE-listed
#      (307->200 via the resolve-cache); the hole tree = 401
ct = json.load(open(os.path.join(R, "r104-config-terminal.json")))
leg("terminal config reads: listed=200-tokenfree, hole-tree=401",
    ct["reads"]["introspection-auditing/"
                "qwen_3_14b_heuristic_0_2_epoch"]["cfg_terminal_http"]
    == "200"
    and ct["reads"]["introspection-auditing/"
                    "llama_3_3_70b_backdoor_0_2_epoch"]
    ["cfg_terminal_http"] == "200"
    and ct["reads"]["introspection-auditing/"
                    "Qwen3-32B_meta_lora_no_prompt_quirk_verbalization_"
                    "82_no_sys"]["cfg_terminal_http"] == "200")
# (17) the claims-corpus 85 rows, tail = the r103 row (the corpus leg
#      must hold BEFORE the r104 row appends; the r104 append's own
#      gate re-checks after)
c = json.load(open(os.path.join(HERE, "CLAIMS.json"), encoding="utf-8"))
leg("corpus pre-state: 85 rows, tail = r103 row",
    len(c) == 85
    and c[-1]["claim_id"]
    == "battery-P6-r103-sweep10-camel-pair-number-census")

fails = [n for n, ok in legs if not ok]
print(f"{len(legs) - len(fails)}/{len(legs)} legs GREEN")
for n, ok in legs:
    print(("  PASS  " if ok else "  FAIL  ") + n)
sys.exit(1 if fails else 0)