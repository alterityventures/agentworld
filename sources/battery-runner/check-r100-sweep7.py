"""check-r100-sweep7.py — RUN 100: the sweep-7 own-check (the closed
band's first maintenance-read gate; the r99 gate form, extended with
the law-fit legs).

Legs:
  1. ORG (L1): sweep-7 headline 0/0 over 5,136, 6 pages, no err
     (the EIGHTH consecutive read).
  2. L2 GRAMMAR FAMILIES at F2 (case-sensitive): all 13 diffs 0/0.
  3. F1 SIDE-READ (the two-fold pair): dpo 30/30, cipher 27/27 at
     the legacy ci fold — zero at both layers a FOURTH read.
  4. L3 RESIDUE DIFFS: all 16 keys 0/0 — the CLOSED band's first
     maintenance read (STABLE-with-form holds past closure).
  5. L4 ROUTE LAW: the 14 legs exact (the twelve's 6th read + the
     artifact pair's first sweep-carried read).
  6. CERTIFIED FIVE: search-route 0/0.
  7. D-25 PROBE: (27, 25) held; bag complete.
  8. MECHANISM ARMS (the sweep's g-legs): Bacon 0, Caesar 0 (the
     zero-carrier arms); ASCII 3 / Polybius 0 / PolybiusCipher 0
     (the split's live face); the camel families' cells absent.
  9. THE LAW FIT (the run's centerpiece): the module's predictions
     == the observed captures on all 24 registered legs (the
     mechanism-named gate; the killed cs-null's 14 fit disclosed).
 10. THE SEAL: camel Qwen3-14B carriers == 169 == the over-match
     (the pre-registered seal's committed record; the multi-unit
     clause).
 11. THE EXTENSION MODEL VERDICT: v2 took all 10 legs (the
     pre-committed expectations met; 'HONEST MISS' would RED).
 12. THE PRE-COMMIT SEQUENCE LEG: r100-expectations.json +
     r100-expectations-ext.json exist and carry the pre-fetch
     expectations (the r97 pre-commit form's records present).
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


d = json.load(open(HERE + "/results/r100-watch-sweep7.json"))
ext = json.load(open(HERE + "/results/r100-camel-mechanism.json"))
seams = json.load(open(HERE + "/results/r100-seams.json"))
expect = json.load(open(HERE + "/results/r100-expectations.json"))
expect_ext = json.load(open(HERE + "/results/r100-expectations-ext.json"))
m = None


def _lg_load(stem):
    _p = HERE + "/" + stem + ".py"
    _loader = importlib.machinery.SourceFileLoader(stem, _p)
    _spec = importlib.util.spec_from_loader(_loader.name, _loader)
    _mod = importlib.util.module_from_spec(_spec)
    _loader.exec_module(_mod)
    return _mod


m = _lg_load("search-law-r100")
cur = json.load(open(HERE + "/results/r93-cursor.json"))
ids = set(cur["unique_ids"])

# 1. org (L1)
org = d["org"]
leg(1, "ORG (L1) 0/0 over 5,136, 6 pages, no err (8th read)",
    org["unique"] == 5136 and org["n_new"] == 0 and org["n_gone"] == 0
    and org.get("err") is None and org["pages"] == 6,
    "unique=%d new=%d gone=%d" % (org["unique"], org["n_new"],
                                  org["n_gone"]))

# 2. L2 at F2
fams = d["family_diffs"]
bad = [f for f, v in fams.items() if v["n_new"] or v["n_gone"]]
leg(2, "all 13 L2 grammar families 0/0 (F2 case-sensitive)",
    len(fams) == 13 and not bad, "nonzero=%s" % (bad or "none"))

# 3. the F1 side-read (the two-fold pair)
ok3 = True
det3 = []
for fam, want in (("dpo", 30), ("cipher", 27)):
    s = fams[fam]["F1_side_read"]
    if s["base_n"] != want or s["live_n"] != want \
            or s["n_new"] or s["n_gone"]:
        ok3 = False
        det3.append("%s %s" % (fam, s))
leg(3, "F1 side-read: dpo 30/30, cipher 27/27 (4th read)",
    ok3, "; ".join(det3) or "the two-fold pair zero at BOTH layers")

# 4. L3 residue diffs — the closed band's maintenance leg
# [D5 REPAIR, disclosed pre-commit: the first draft asserted 16 keys
# — the design-note's own arithmetic error ('15 classes + UNMATCHED');
# the record's form = 15 keys = 14 classes + UNMATCHED, the r97
# derivation table's own class census. The sweep artifact was RIGHT;
# the needle was misderived. The class: a gate's expectation derived
# from its author's prose, not from the prior committed table.]
res = d["residue_diffs"]
bad3 = [c for c, v in res.items() if v["n_new"] or v["n_gone"]]
leg(4, "ALL L3 residue keys 0/0 (closed-band maintenance read 1)",
    not bad3 and len(res) == 15,
    "keys=%d nonzero=%s" % (len(res), bad3 or "none"))

# 5. L4 route law + the artifact pair (the 14-leg set)
probes = {k: v["search_count"] for k, v in d["route_law_probes"].items()}
want = {"dpo": 25, "cipher": 0, "ASCIICipher": 3, "Cipher": 0,
        "cipher ": 0, "rsa": 0, "Polybius": 0, "verb": 27,
        "AcrosticCipher": 3, "PolybiusCipher": 0, "BaconCipher": 0,
        "CaesarCipher": 0, "predpo": 2, "keyedpolybius": 3}
moved = {k: (probes.get(k), v) for k, v in want.items()
         if probes.get(k) != v}
leg(5, "L4 route legs exact (14-leg set: 6th + first)", not moved
    and all(k in probes for k in want),
    "moved=%s n_probes=%d" % (moved or "none", len(probes)))

# 6. certified five (L4)
cert = d["certified_five"]
ok6 = all(v["n_new"] == 0 and v["n_gone"] == 0
          for v in cert.values()) and len(cert) == 5
leg(6, "certified five search-route 0/0", ok6,
    "; ".join("%s %d/%d" % (f, v["n_new"], v["n_gone"])
              for f, v in cert.items()))

# 7. the d25 probe
p = d["d25_probe"]
leg(7, "D-25 probe: (27,25) held; bag complete",
    p["live_f2_n"] == 27 and p["search_count"] == 25
    and p["bag_complete_at_this_count"],
    "f2=%d search=%d bag_complete=%s"
    % (p["live_f2_n"], p["search_count"],
       p["bag_complete_at_this_count"]))

# 8. the mechanism arms (the sweep's g-legs)
mech = {k: v["search_count"] for k, v in d["route_law_probes"].items()
        if k in ("llama_3_3_70b_", "qwen_3_14b_", "llama_3_3_70b",
                 "Bacon", "Caesar", "ASCII", "Polybius")}
ok8 = (mech["Bacon"] == 0 and mech["Caesar"] == 0 and mech["ASCII"] == 3
       and mech["Polybius"] == 0)
leg(8, "MECHANISM ARMS: Bacon 0, Caesar 0, ASCII 3, Polybius 0",
    ok8, "; ".join("%s=%d" % kv for kv in sorted(mech.items())))

# 9. THE LAW FIT (24/24)
obs = {k: v["search_count"] for k, v in d["route_law_probes"].items()}
for k, v in ext["legs"].items():
    obs[k] = v["observed"]
fit_miss = []
for tok in (["dpo", "cipher", "ASCIICipher", "Cipher", "cipher ",
             "rsa", "Polybius", "verb", "AcrosticCipher",
             "PolybiusCipher", "BaconCipher", "CaesarCipher",
             "predpo", "keyedpolybius",
             "AutokeyCipher", "autokey", "EndSpeakCipher", "endspeak",
             "SimpleRSACipher", "RSA", "WalnutSubstitutionCipher",
             "Walnut", "ascii", "acrostic"]):
    pred = m.visible_count(ids, tok)
    if obs.get(tok) != pred:
        fit_miss.append({"tok": tok, "pred": pred, "obs": obs.get(tok)})
leg(9, "THE LAW FIT: 24/24 exact (the unit-prefix law)",
    not fit_miss and len(obs) >= 24,
    "legs=%d miss=%s" % (len(obs), fit_miss or "none"))

# 10. the seal
seal = json.load(open("/Users/curtisfox/agentworld/herescratch/"
                      "probe-r100-seal.json"))
leg(10, "THE SEAL: camel Qwen3-14B == 169 == the over-match",
    seal["camel_qwen3_14B_carriers"] == 169
    and seams["seam_a_overmatch"]["over_n"] == 169
    and seams["seam_a_overmatch"]["under_n"] == 0
    and seams["seam_a_overmatch"]["capture_n"] == 996,
    "camel=%d over=%d under=%d cap=%d"
    % (seal["camel_qwen3_14B_carriers"],
       seams["seam_a_overmatch"]["over_n"],
       seams["seam_a_overmatch"]["under_n"],
       seams["seam_a_overmatch"]["capture_n"]))

# 11. the extension model verdict
leg(11, "EXTENSION VERDICT: v2 took all 10 legs", ext["v2_legs"] == 10
    and not ext["neither_legs"],
    "v2=%d cs=%d neither=%s" % (ext["v2_legs"], ext["cs_legs"],
                                ext["neither_legs"] or "none"))

# 12. the pre-commit sequence leg
leg(12, "PRE-COMMIT RECORDS: both expectations files present",
    expect["org_want"] == 5136 and expect["route_set_n"] == 14
    and len(expect_ext["legs"]) == 10,
    "org_want=%d route=%d ext_legs=%d"
    % (expect["org_want"], expect["route_set_n"],
       len(expect_ext["legs"])))

print()
if fails:
    print("FAILED %d legs:" % len(fails))
    for n, name, detail in fails:
        print("  ", n, name, detail)
    sys.exit(1)
print("SWEEP-7 CHECK 12/12 GREEN — the closed band's first maintenance "
      "read lands zero at every watched layer; the 14-leg route set "
      "exact; the unit-prefix law fits 24/24 legs; the seal held "
      "(169 exact); the extension's model verdict = v2 all-10.")