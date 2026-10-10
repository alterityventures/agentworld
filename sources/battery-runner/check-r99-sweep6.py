"""check-r99-sweep6.py — RUN 99: the sweep-6 own-check (the residue-
inclusive form's LEG 3 gate — the band-close gate; the r96/r97/r98
gate forms, extended with the d25 leg).

Legs:
  1. ORG (L1): sweep-6 headline 0/0 over 5,136, 6 pages, no err
     (the SEVENTH consecutive read).
  2. L2 GRAMMAR FAMILIES at F2 (case-sensitive): all 13 diffs 0/0.
  3. F1 SIDE-READ (the two-fold pair): dpo 30/30, cipher 27/27 at the
     legacy ci fold — zero at both layers a THIRD consecutive read.
  4. L3 RESIDUE DIFFS: all 15 classes 0/0 — THE BAND-CLOSE LEG.
  5. L4 ROUTE LAW: the 12 legs exact (the 8 registered + the
     widener's 4) — the FIFTH consecutive re-read.
  6. CERTIFIED FIVE: search-route 0/0.
  7. D-25 PROBE: live_f2_n == 27 == the committed r98-fold-triple's
     dpo f2_n; search_count == 25 == the committed route probe; the
     decomposition's n_missing == 2, the two predpo ids named, both
     among the complement; the display-bag bound 25 < 40 = complete.
  8. ROUTE-ARTIFACT PROBES: predpo search == 2 == its listing
     carriers; keyedpolybius search == 3 == its listing carriers —
     the word-border mechanism's both legs (the record's own
     recorded expectations met).
  9. BET-5 LEG 3 / BAND CLOSE: the residue-under-watch band reads
     3/3 zero legs (r97 + r98 + r99) — the falsifier never fired;
     the registered outcome = the band CLOSES, the watch-upgrade
     registers STABLE-with-form.
  10. FOLD REGISTER: sweep-6's L2 form == F2 (the r97 adopted form) —
      bet-6's register clause honored (the F1 reads are side-reads,
      layer-stamped, never the head).
"""
import importlib.machinery
import importlib.util
import json
import sys

HERE = "/Users/curtisfox/agentworld/sources/battery-runner"
fails = []


def leg(n, name, ok, detail=""):
    mark = "GREEN" if ok else "RED"
    print("%-3s %d. %-52s %s" % (mark, n, name, detail))
    if not ok:
        fails.append((n, name, detail))


d = json.load(open(HERE + "/results/r98-watch-sweep6.json"))
s97 = json.load(open(HERE + "/results/r97-watch-sweep4.json"))
s98 = json.load(open(HERE + "/results/r97-watch-sweep5.json"))
triple = json.load(open(HERE + "/results/r98-fold-triple.json"))
d25d = json.load(open(HERE + "/results/r99-d25-decomposed.json"))
router = json.load(open(HERE + "/results/r99-router-artifacts.json"))

# 1. org (L1)
org = d["org"]
leg(1, "ORG (L1) 0/0 over 5,136, 6 pages, no err (7th read)",
    org["unique"] == 5136 and org["n_new"] == 0 and org["n_gone"] == 0
    and org.get("err") is None and org["pages"] == 6,
    "unique=%d new=%d gone=%d" % (org["unique"], org["n_new"],
                                  org["n_gone"]))

# 2. L2 at F2
fams = d["family_diffs"]
bad = [f for f, v in fams.items() if v["n_new"] or v["n_gone"]]
leg(2, "all 13 L2 grammar families 0/0 (F2 case-sensitive)",
    len(fams) == 13 and not bad, "nonzero=%s" % (bad or "none"))

# 3. the F1 side-read (the two-fold pair, zero at both layers)
ok3 = True
det3 = []
for fam, want in (("dpo", 30), ("cipher", 27)):
    s = fams[fam]["F1_side_read"]
    if s["base_n"] != want or s["live_n"] != want \
            or s["n_new"] or s["n_gone"]:
        ok3 = False
        det3.append("%s %s" % (fam, s))
leg(3, "F1 side-read: dpo 30/30, cipher 27/27 (3rd read)",
    ok3, "; ".join(det3) or "the two-fold pair zero at BOTH layers")

# 4. L3 residue diffs — the band-close leg
res = d["residue_diffs"]
bad3 = [c for c, v in res.items() if v["n_new"] or v["n_gone"]]
leg(4, "ALL L3 residue classes 0/0 (the band-close leg 3)",
    not bad3 and len(res) == 15,
    "classes=%d nonzero=%s" % (len(res), bad3 or "none"))

# 5. L4 route law + the widener (the 12 legs, 5th read)
probes = {k: v["search_count"] for k, v in d["route_law_probes"].items()}
want = {"dpo": 25, "cipher": 0, "ASCIICipher": 3, "Cipher": 0,
        "cipher ": 0, "rsa": 0, "Polybius": 0, "verb": 27,
        "AcrosticCipher": 3, "PolybiusCipher": 0, "BaconCipher": 0,
        "CaesarCipher": 0}
moved = {k: (probes.get(k), v) for k, v in want.items()
         if probes.get(k) != v}
leg(5, "L4 route legs exact (5th read; the 12-leg set)",
    not moved and len(probes) == 12,
    "moved=%s n_legs=%d" % (moved or "none", len(probes)))

# 6. certified five (L4)
cert = d["certified_five"]
ok6 = all(v["n_new"] == 0 and v["n_gone"] == 0
          for v in cert.values()) and len(cert) == 5
leg(6, "certified five search-route 0/0", ok6,
    "; ".join("%s %d/%d" % (f, v["n_new"], v["n_gone"])
              for f, v in cert.items()))

# 7. the d25 probe (the new leg — the registered class)
p = d["d25_probe"]
ok7 = (p["live_f2_n"] == 27 == triple["triple_table"]["dpo"]["f2_n"]
       and p["search_count"] == 25
       and d25d["n_missing"] == 2
       and d25d["f2_carriers_missing_from_search"]
       == ["introspection-auditing/Llama-3.3-70B-Instruct_meta_lora_"
           "all_eight_predpo",
           "introspection-auditing/Llama-3.3-70B-Instruct_meta_lora_"
           "all_six_predpo"]
       and d25d["missing_all_among_d25_complement"]
       and d25d["bag_complete_at_this_count"])
leg(7, "D-25 probe: (27,25) named; the 2 predpo ids decomposed",
    ok7,
    "f2=%d search=%d n_missing=%d" % (p["live_f2_n"], p["search_count"],
                                      d25d["n_missing"]))

# 8. the route-artifact probes (the mechanism's both legs)
r1 = router["probes"]["predpo"]
r2 = router["probes"]["keyedpolybius"]
lk = router["listing_side"]
ok8 = (r1["search_count"] == 2 == len(lk["predpo_carriers"])
       and r2["search_count"] == 3 == len(lk["keyedpolybius_carriers"]))
leg(8, "ROUTE-ARTIFACT probes: predpo 2/2, keyedpolybius 3/3",
    ok8,
    "predpo %d (listing %d); keyedpolybius %d (listing %d)"
    % (r1["search_count"], len(lk["predpo_carriers"]),
       r2["search_count"], len(lk["keyedpolybius_carriers"])))

# 9. bet-5's leg 3 — THE BAND CLOSE
old97 = all(v["n_new"] == 0 and v["n_gone"] == 0
            for v in s97["residue_diffs"].values())
old98 = all(v["n_new"] == 0 and v["n_gone"] == 0
            for v in s98["residue_diffs"].values())
band = old97 and old98 and not bad3
leg(9, "BET-5 LEG 3: residue band 3/3 zero — THE BAND CLOSES",
    band and org["n_new"] == 0 and org["n_gone"] == 0,
    "r97=%s r98=%s r99=%s — the falsifier never fired; the band "
    "closes, the watch-upgrade registers STABLE-with-form"
    % (old97, old98, not bad3))

# 10. the F2 register honored
leg(10, "FOLD REGISTER: L2 head = F2 (cs); F1 rides layer-stamped only",
    all(v["layer"].endswith("(listing fold, F2 case-sensitive)")
        for v in fams.values())
    and d["form"].startswith("the RESIDUE-INCLUSIVE grammar form, LEG 3"),
    "head=case-sensitive; side-reads=2 families, stamped")

print()
if fails:
    print("FAILED %d legs:" % len(fails))
    for n, name, detail in fails:
        print("  ", n, name, detail)
    sys.exit(1)
print("SWEEP-6 CHECK 10/10 GREEN — the residue-inclusive form's leg 3 "
      "lands ZERO at every watched layer; the residue band CLOSES 3/3 "
      "(runs 97+98+99, the falsifier never fired); the d25 probe's "
      "(27,25) named and decomposed to the two predpo ids; the "
      "route-artifact probes met both recorded expectations.")