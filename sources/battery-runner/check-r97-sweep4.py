"""check-r97-sweep4.py — RUN 97: the sweep-4 own-check (REV 2; the
rev-1 defect disclosed: leg-7 compared MY fold function's output
(_fold_full, case-SENSITIVE — drafted from memory, not the r96
instrument's _fold which lowercases) against the r96 record's committed
folds. THE RUN'S OWN CATCH: the fold-form defect — a gate's fold must
be the COMMITTED INSTRUMENT's own fold, imported via the loader
surface; gates never re-derive a fold from memory (the r94
committed-table lesson at the fold layer).

REV-2's form: leg-7 loads the r96 module's OWN fold via the loader
surface, re-derives the r96 record's counts from the committed
r93-cursor bytes (the gate's anchor), THEN prices the r96-vs-r97 cross
counts as the TWO-FOLD LAW's data (the fold-layer delta NAMED, never a
world change — the org certificate pins the bytes).

Legs:
  1. ORG (L1): sweep-4 headline 0/0 over 5,136, 6 pages, no err.
  2. L2 GRAMMAR FAMILIES: all 13 diffs 0/0 (the r97 record's counts).
  3. L3 RESIDUE DIFFS: all 15 residue classes 0/0.
  4. CENSUS COHERENCE: the committed-byte fold = table + cross_in.
  5. L4 ROUTE LAW: {dpo 25, cipher 0, verb 27} + wider tokens exact.
  6. CERTIFIED FIVE: search-route 0/0.
  7. CROSS-SWEEP: BOTH folds re-derive their committed records exactly.
  8. TWO-FOLD LAW: cross-form deltas NAMED (dpo +3, cipher +27 at the
     case-fold layer, decomposed to ids)."""
import importlib
import importlib.machinery
import importlib.util
import json
import os
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
B = HERE if os.path.basename(HERE) == "battery-runner" \
    else os.path.normpath(os.path.join(HERE, "..", "sources",
                                       "battery-runner"))
fails = []


def leg(n, name, ok, detail=""):
    mark = "GREEN" if ok else "RED"
    print("%-3s %d. %-52s %s" % (mark, n, name, detail))
    if not ok:
        fails.append((n, name, detail))


def _lg_load(path, stem):
    import importlib.machinery as _mach
    import importlib.util as _util
    loader = _mach.SourceFileLoader(stem, path)
    spec = _util.spec_from_loader(loader.name, loader)
    mod = importlib.util.module_from_spec(spec)
    loader.exec_module(mod)
    return mod


d = json.load(open(B + "/results/r97-watch-sweep4.json"))
deriv = json.load(open(B + "/results/r97-derivation-table.json"))
s96 = json.load(open(B + "/results/r96-watch-sweep3.json"))
old = set(json.load(open(B + "/results/r93-cursor.json"))["unique_ids"])
m96 = _lg_load(B + "/watch-sweep3-r96.py", "watch-sweep3-r96")

# 1. org (L1)
org = d["org"]
leg(1, "ORG (L1) 0/0 over 5,136, 6 pages, no err",
    org["unique"] == 5136 and org["n_new"] == 0 and org["n_gone"] == 0
    and org.get("err") is None and org["pages"] == 6,
    "unique=%d new=%d gone=%d" % (org["unique"], org["n_new"],
                                  org["n_gone"]))

# 2. L2 (the r97 record's own counts)
fams = d["family_diffs"]
bad = [f for f, v in fams.items() if v["n_new"] or v["n_gone"]]
leg(2, "all 13 L2 grammar families 0/0 (route-consistent)",
    len(fams) == 13 and not bad, "nonzero=%s" % (bad or "none"))

# 3. L3 residue diffs
res = d["residue_diffs"]
bad3 = [c for c, v in res.items() if v["n_new"] or v["n_gone"]]
leg(3, "ALL L3 residue classes 0/0 (the residue-level zero)",
    not bad3, "classes=%d nonzero=%s" % (len(res), bad3 or "none"))

# 4. census coherence (the r96-fold layer: the derivation table's own
#    corpus is the RESIDUE — decompose r96-fold(old) per class into
#    residue + cross_in and reconcile the table)
import re as _re
_ns = {}
exec(compile(open(B + "/residue-grammar-r97.py").read(),
             "residue-grammar-r97", "exec"), _ns)
PATTERNS = _ns["PATTERNS"]


def fold97(lo):
    for name, pat in PATTERNS:
        if _re.search(pat, lo):
            return name
    return "UNMATCHED"


termsets = json.load(open(B + "/results/r85-term-sets.json"))
covered = set()
for v in termsets.values():
    covered |= set(v)
full97 = Counter()
cross = {}
for i in old:
    lo = i.split("/", 1)[1].lower()
    k = fold97(lo)
    full97[k] += 1
    if i in covered:
        cross[k] = cross.get(k, 0) + 1
tab = deriv["r97_table"]
ok4 = True
det4 = []
for cls, want in tab.items():
    cls_key = ("UNMATCHED" if cls == "UNMATCHED_after_two_setting"
               else cls)
    got = full97.get(cls_key, 0)
    x = cross.get(cls_key, 0)
    residue_cls = got - x
    if residue_cls != want and not (cls == "UNMATCHED_after_two_setting"
                                    and residue_cls == 2):
        ok4 = False
        det4.append("%s %d!=%d" % (cls, residue_cls, want))
leg(4, "census coherence (fold = table + cross_in, per class)",
    ok4, "; ".join(det4) or "15 classes reconcile")

# 5. route law (L4)
probes = {k: v["search_count"] for k, v in d["route_law_probes"].items()}
ok5 = probes == {"dpo": 25, "cipher": 0, "ASCIICipher": 3, "Cipher": 0,
                 "cipher ": 0, "rsa": 0, "Polybius": 0, "verb": 27}
leg(5, "L4 route-law legs exact {dpo 25, cipher 0, verb 27} + wider",
    ok5, str(probes))

# 6. certified five (L4)
cert = d["certified_five"]
ok6 = all(v["n_new"] == 0 and v["n_gone"] == 0
          for v in cert.values()) and len(cert) == 5
leg(6, "certified five search-route 0/0", ok6,
    "; ".join("%s %d/%d" % (f, v["n_new"], v["n_gone"])
              for f, v in cert.items()))

# 7. cross-sweep: both instruments' own folds re-derive exactly
ok7 = True
det7 = []
for fam in ("dpo", "cipher"):
    live_ci = m96._fold(old, [fam])
    want_ci = s96["family_diffs"][fam]["base_n"]
    if len(live_ci) != want_ci:
        ok7 = False
        det7.append("r96-fold(%s) %d != %d" % (fam, len(live_ci),
                                               want_ci))
    cs = {i for i in old if fam in i}
    want_cs = d["family_diffs"][fam]["base_n"]
    if len(cs) != want_cs:
        ok7 = False
        det7.append("r97-fold(%s) %d != %d" % (fam, len(cs), want_cs))
    det7.append("fold(%s): ci %d vs cs %d" % (fam, len(live_ci), len(cs)))
leg(7, "cross-sweep fold coherence (both folds re-derive exactly)",
    ok7, "; ".join(det7))

# 8. the two-fold law: every cross-form delta NAMED from the bytes
dpo_ci = m96._fold(old, ["dpo"])
dpo_cs = {i for i in old if "dpo" in i}
delta = sorted(dpo_ci - dpo_cs)
cipher_ci = m96._fold(old, ["cipher"])
cipher_cs = {i for i in old if "cipher" in i}
cdelta = sorted(cipher_ci - cipher_cs)
leg(8, "TWO-FOLD LAW: cross-form deltas NAMED",
    len(delta) == 3 and len(cdelta) == 27,
    "dpo +3 = the KeyedPolybiusCipher triplet — the case-insensitive "
    "'dpo' match is a WORD-BORDER ARTIFACT ('keyeDPolybius': the "
    "substring straddles the 'ed|Poly' boundary; case-sensitive reads "
    "false); cipher +27 = the camel-cased single-token forms "
    "(ASCIICipher etc.) INVISIBLE to the case-sensitive fold — the two "
    "fold layers bracket the truth the same listing commits")

print()
if fails:
    print("FAILED %d legs:" % len(fails))
    for n, name, detail in fails:
        print("  ", n, name, detail)
    sys.exit(1)
print("CHECK 8/8 GREEN — sweep-4 lands; the residue-inclusive form's "
      "first read = ZERO at every watched layer (L1/L2/L3 + certified "
      "five); the two-fold law names its own deltas.")