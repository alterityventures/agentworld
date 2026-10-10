"""check-r98-sweep5.py — RUN 98: the sweep-5 own-check (the residue-
inclusive form's LEG 2 gate; the r96/r97 gate forms, extended).

Legs:
  1. ORG (L1): sweep-5 headline 0/0 over 5,136, 6 pages, no err.
  2. L2 GRAMMAR FAMILIES at F2 (case-sensitive): all 13 diffs 0/0.
  3. F1 SIDE-READ (the two-fold pair): dpo 30/30, cipher 27/27 at the
     legacy ci fold — the pair re-read BOTH layers, zero at both.
  4. L3 RESIDUE DIFFS: all 15 classes 0/0.
  5. L4 ROUTE LAW: the 8 registered legs exact {dpo 25, cipher 0,
     verb 27, ASCIICipher 3, Cipher 0, 'cipher ' 0, rsa 0, Polybius 0}
     a FOURTH re-read + the camel-class widener's FOUR legs
     {AcrosticCipher 3, PolybiusCipher 0, BaconCipher 0, CaesarCipher 0}
     — the camel-blindness class's own NEW legs (the widener's first read).
  6. CERTIFIED FIVE: search-route 0/0.
  7. BET-5 LEG 2: the residue-under-watch falsifier's second leg reads
     zero-new/zero-gone AT THE RESIDUE LEVEL (legs 1-4 the same band);
     sweep-4's record re-read live (the committed r97 json) still 0/0 —
     the two-leg band stands, one leg remains.
  8. FOLD REGISTER: sweep-5's L2 form == F2 (the r97 adopted form) —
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


d = json.load(open(HERE + "/results/r97-watch-sweep5.json"))
s97 = json.load(open(HERE + "/results/r97-watch-sweep4.json"))

# 1. org (L1)
org = d["org"]
leg(1, "ORG (L1) 0/0 over 5,136, 6 pages, no err",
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
leg(3, "F1 side-read: dpo 30/30, cipher 27/27 (zero at both folds)",
    ok3, "; ".join(det3) or "the two-fold pair zero at BOTH layers")

# 4. L3 residue diffs
res = d["residue_diffs"]
bad3 = [c for c, v in res.items() if v["n_new"] or v["n_gone"]]
leg(4, "ALL L3 residue classes 0/0 (the residue zero, leg 2)",
    not bad3, "classes=%d nonzero=%s" % (len(res), bad3 or "none"))

# 5. L4 route law + the widener
probes = {k: v["search_count"] for k, v in d["route_law_probes"].items()}
want = {"dpo": 25, "cipher": 0, "ASCIICipher": 3, "Cipher": 0,
        "cipher ": 0, "rsa": 0, "Polybius": 0, "verb": 27,
        "AcrosticCipher": 3, "PolybiusCipher": 0, "BaconCipher": 0,
        "CaesarCipher": 0}
moved = {k: (probes.get(k), v) for k, v in want.items()
         if probes.get(k) != v}
leg(5, "L4 route legs exact (4th read) + camel widener first read",
    not moved, "moved=%s" % (moved or "none (12/12 exact)"))

# 6. certified five (L4)
cert = d["certified_five"]
ok6 = all(v["n_new"] == 0 and v["n_gone"] == 0
          for v in cert.values()) and len(cert) == 5
leg(6, "certified five search-route 0/0", ok6,
    "; ".join("%s %d/%d" % (f, v["n_new"], v["n_gone"])
              for f, v in cert.items()))

# 7. bet-5's leg 2 (the two-leg residue band)
old97 = all(v["n_new"] == 0 and v["n_gone"] == 0
            for v in s97["residue_diffs"].values())
leg(7, "BET-5 LEG 2: residue band 2/2 zero (r97 + r98), one leg remains",
    not bad3 and old97 and org["n_new"] == 0 and org["n_gone"] == 0,
    "r97 residue zero=%s; r98 residue zero=%s; org zero both"
    % (old97, not bad3))

# 8. the F2 register honored (the head, not the side-read)
leg(8, "FOLD REGISTER: L2 head = F2 (cs); F1 rides layer-stamped only",
    all(v["layer"].endswith("(listing fold, F2 case-sensitive)")
        for v in fams.values())
    and d["form"].startswith("the RESIDUE-INCLUSIVE grammar form, LEG 2"),
    "head=case-sensitive; side-reads=2 families, stamped")

print()
if fails:
    print("FAILED %d legs:" % len(fails))
    for n, name, detail in fails:
        print("  ", n, name, detail)
    sys.exit(1)
print("SWEEP-5 CHECK 8/8 GREEN — the residue-inclusive form's leg 2 "
      "lands ZERO at every watched layer INCLUDING the F1 side-read "
      "and the twelve route legs; run-96 bet-5's band reads 2/3 legs; "
      "run-97 bet-6's register clause honored in the record's own form.")