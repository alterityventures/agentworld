"""check-r103-sweep10.py — the sweep-10 own-check (the r102 form):
legs read the COMMITTED r103 record; every number below must match the
on-disk record (the needle rule)."""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(HERE, "results")
sw = json.load(open(os.path.join(R, "r103-watch-sweep10.json")))
hl = json.load(open(os.path.join(R, "r103-headline.json")))

legs = []


def leg(name, cond):
    legs.append((name, bool(cond)))


# (1) org certificate: tenth→eleventh consecutive 0/0
leg("L1 org 5136 exactly 0/0 (eleventh)",
    sw["org"]["unique"] == 5136 and sw["org"]["n_new"] == 0
    and sw["org"]["n_gone"] == 0 and sw["org"]["pages"] == 6)
# (2) L2 all thirteen zero
leg("L2 all 13 families zero",
    all(v["n_new"] == 0 and v["n_gone"] == 0
        for v in sw["family_diffs"].values()))
# (3) L3 all fifteen zero (maintenance 4)
leg("L3 all 15 residue keys zero",
    all(v["n_new"] == 0 and v["n_gone"] == 0
        for v in sw["residue_diffs"].values()))
# (4) route set exact
exp14 = {"dpo": 25, "cipher": 0, "ASCIICipher": 3, "Cipher": 0,
         "cipher ": 0, "rsa": 0, "Polybius": 0, "verb": 27,
         "AcrosticCipher": 3, "PolybiusCipher": 0, "BaconCipher": 0,
         "CaesarCipher": 0, "predpo": 2, "keyedpolybius": 3}
leg("14-leg route set exact (ninth)",
    sw["law_fit_exact_n"] == 14
    and all(sw["route_law_probes"][k]["search_count"] == v
            for k, v in exp14.items()))
# (5) certified five 0/0 (twelfth)
leg("certified five 0/0 (twelfth)",
    all(v["n_new"] == 0 and v["n_gone"] == 0
        for v in sw["certified_five"].values()))
# (6) d25 held
leg("d25 (27,25) held, bag complete",
    sw["d25_probe"]["live_f2_n"] == 27
    and sw["d25_probe"]["search_count"] == 25
    and sw["d25_probe"]["bag_complete_at_this_count"])
# (7) F1 side-read stable
leg("F1 side-read 30/30 + 27/27 (seventh)",
    sw["family_diffs"]["dpo"]["F1_side_read"]["live_n"] == 30
    and sw["family_diffs"]["dpo"]["F1_side_read"]["n_new"] == 0
    and sw["family_diffs"]["cipher"]["F1_side_read"]["live_n"] == 27
    and sw["family_diffs"]["cipher"]["F1_side_read"]["n_new"] == 0)
# (8) D1 leg third reading: +100 STABLE
leg("D1 third reading 2262 vs 2162 = +100 stable",
    sw["d1_closure"]["search_count"] == 2262
    and sw["d1_closure"]["pred_law"] == 2162)
# (9) sweep-10 discriminator legs DEPART live (camel pair + 2_epoch)
d = sw["sweep10_discriminator"]
leg("Qwen3 leg 2613 (departs pred 2614 by exactly the unused id)",
    d["Qwen3"]["search_count"] == 2613
    and d["Qwen3"]["pred_r100"] == 2614)
leg("qwen_3 leg 2779 (=qwen_3_'s r102 set; departs pred 2614 by q25+unused)",
    d["qwen_3"]["search_count"] == 2779
    and d["qwen_3"]["pred_r100"] == 2614)
leg("2_epoch leg 4678 vs raw 4142 = +536 (rider replicates)",
    d["2_epoch"]["search_count"] == 4678 and d["2_epoch"]["pred_r100"] == 4142)
# (10) number-census rider: 30 hole-families, 54 exact
leg("number census 84 rows / 50 exact / 30 with holes",
    sw["number_census_rider"]["families_censused"] == 84
    and sw["number_census_rider"]["families_exact"] == 50
    and sw["number_census_rider"]["families_with_holes"] == 30)
# (11) camel pair's committed captures complete
cp = json.load(open(os.path.join(R, "r103-camel-pair.json")))
leg("camel-pair captures complete + qwen_3==qwen_3_ set-true",
    len(cp["Qwen3"]["captured_ids_org"]) == 2613
    and len(cp["qwen_3"]["captured_ids_org"]) == 2779)
sanswith = json.load(open(os.path.join(R, "r103-sans-with.json")))
leg("sans/with clause: read('qwen_3')==read('qwen_3_') SET-TRUE",
    sanswith["sans_with_equal_qwen_3_vs_qwen_3_"] is True)
# (12) the 42 reconstruction
r42 = json.load(open(os.path.join(R, "r103-42-final2.json")))
leg("the 42 fully named (32 + 10)",
    r42["n"] == 42
    and r42["census_42"]["the '_25_2_epoch' class (both delimiter forms)"] == 32
    and r42["census_42"]["the qwen3/'25'-boundary class"] == 10)
# (13) +536 decomposition committed
d536 = json.load(open(os.path.join(R, "r103-536-named.json")))
leg("+536 four-class decomposition committed",
    d536["extra_n"] == 536
    and sum(d536["extra_census_named"].values()) == 536)
# (14) shared-hole consensus record committed
sh = json.load(open(os.path.join(R, "r103-shared-holes.json")))
leg("shared-hole consensus: backdoor-21 shared 6/6; rare==smallcount identical",
    sh["shared_hole_consensus"]["backdoor"]["consensus_n_families"] == 6
    and sh["shared_hole_consensus"]["rare"]["consensus"]
    == sh["shared_hole_consensus"]["smallcount"]["consensus"])

fails = [n for n, ok in legs if not ok]
print(f"{len(legs) - len(fails)}/{len(legs)} legs GREEN")
for n, ok in legs:
    print(("  PASS  " if ok else "  FAIL  ") + n)
import sys
sys.exit(1 if fails else 0)