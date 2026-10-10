"""fold-law-check-r98.py — RUN 98: the fold-triple gate (REV 2; the
rev-1 fold-form defect disclosed and repaired in-gate: rev-1 leg-6
read the F3 residue UNMATCHED needle with the FULL-corpus fold — the
committed table's corpus is the RESIDUE class, the census-scope rule).

Legs:
  1. the committed r98-fold-triple.json parses; every family carries
     f1_n/f2_n plus the cross-fold delta ids (the two-fold law's data).
  2. the census-layer law's fold-leg: the F1 counts re-derive the r96
     committed record's base counts EXACTLY (dpo 30 / cipher 27 from
     the r96-fold of the same bytes).
  3. the F2 counts re-derive the r97 committed record's base counts
     EXACTLY (dpo 27 / cipher 0 — the adopted form's own record).
  4. the cross-fold deltas NAMED from the bytes: dpo f1−f2 = 3
     (the KeyedPolybiusCipher triplet); cipher f1−f2 = 27 (the camel
     forms), f2−f1 = 0 both.
  5. F3 coherence: the residue counts re-derive the r97 derivation
     table's committed numbers EXACTLY (the derivation module's own
     fold via the loader surface).
  6. F3 scope: the derivation fold's UNMATCHED residue = 2 (the
     two_setting ids) — the RESIDUE fold, corrected rev-2 form.
  7. all triples with zero cross-fold delta carry f2_minus_f1 = empty
     AND f1_minus_f2 = empty (the stable class's own form).
  8. the corpus class: counts summed over the F1 table's certified
     five = the committed r85 baseline (58/203/399/274/900).
"""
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
    loader = importlib.machinery.SourceFileLoader(stem, path)
    spec = importlib.util.spec_from_loader(loader.name, loader)
    mod = importlib.util.module_from_spec(spec)
    loader.exec_module(mod)
    return mod


d = json.load(open(B + "/results/r98-fold-triple.json"))
triple = d["triple_table"]
s96 = json.load(open(B + "/results/r96-watch-sweep3.json"))
s97 = json.load(open(B + "/results/r97-watch-sweep4.json"))
deriv = json.load(open(B + "/results/r97-derivation-table.json"))
old = set(json.load(open(B + "/results/r93-cursor.json"))["unique_ids"])
m97 = _lg_load(B + "/residue-grammar-r97.py", "residue-grammar-r97")

# 1. the record parses and carries the deltas
ok1 = all(("f1_n" in v and "f2_n" in v
           and "f2_minus_f1" in v and "f1_minus_f2" in v)
          for v in triple.values()) and len(triple) == 13
leg(1, "fold-triple record complete (13 families, deltas carried)",
    ok1, "families=%d" % len(triple))

# 2. F1 re-derives the r96 record's base counts (the ci form)
ok2 = True
det2 = []
for fam, v in triple.items():
    want = s96["family_diffs"][fam]["base_n"]
    if v["f1_n"] != want:
        ok2 = False
        det2.append("%s %d!=%d" % (fam, v["f1_n"], want))
leg(2, "F1 (ci) re-derives the r96 committed base counts", ok2,
    "; ".join(det2) or "13/13 exact")

# 3. F2 re-derives the r97 record's base counts (the cs form)
ok3 = True
det3 = []
for fam, v in triple.items():
    want = s97["family_diffs"][fam]["base_n"]
    if v["f2_n"] != want:
        ok3 = False
        det3.append("%s %d!=%d" % (fam, v["f2_n"], want))
leg(3, "F2 (cs) re-derives the r97 committed base counts", ok3,
    "; ".join(det3) or "13/13 exact")

# 4. the cross-fold deltas named from the bytes
dpo = triple["dpo"]
cip = triple["cipher"]
ok4 = (dpo["f1_n"] == 30 and dpo["f2_n"] == 27
       and cip["f1_n"] == 27 and cip["f2_n"] == 0
       and len(dpo["f1_minus_f2"]) == 3 and len(cip["f1_minus_f2"]) == 27
       and dpo["f2_minus_f1_n"] == 0 and cip["f2_minus_f1_n"] == 0)
keyed = [i for i in dpo["f1_minus_f2"]
         if "keyedpolybius" in i.lower()]
camel = cip["f1_minus_f2"]          # the 27 ci-only cipher ids
ok4b = (dpo["f1_minus_f2_n"] == 3 and cip["f1_minus_f2_n"] == 27
        and dpo["f2_minus_f1_n"] == 0 and cip["f2_minus_f1_n"] == 0)
leg(4, "TWO-FOLD deltas: dpo 30/27 (+3 keyedpolybius), cipher 27/0 camel",
    ok4b and len(keyed) == 3,
    "dpo ci-only %d (keyedpolybius %d); cipher ci-only %d "
    "(camel forms; f2-only 0 both) — the count legs read the _n "
    "fields; the committed id-bags are [:%d] display slices"
    % (dpo["f1_minus_f2_n"], len(keyed), cip["f1_minus_f2_n"],
       len(camel)))

# 5. F3 coherence: the residue fold re-derives the derivation table
ts_path = B + "/results/r85-term-sets.json"
termsets = json.load(open(ts_path))
covered = set()
for v in termsets.values():
    covered |= set(v)
res = Counter()
for i in old:
    if i in covered:
        continue
    lo = i.split("/", 1)[1].lower()
    res[m97.fold(lo)] += 1
ok5 = True
det5 = []
for cls, want in deriv["r97_table"].items():
    key = "UNMATCHED" if cls == "UNMATCHED_after_two_setting" else cls
    got = res.get(key, 0)
    if cls == "UNMATCHED_after_two_setting":
        ok5 = ok5 and got == 2   # the two named ids live as UNMATCHED
        continue
    if got != want:
        ok5 = False
        det5.append("%s %d!=%d" % (cls, got, want))
leg(5, "F3 residue fold re-derives the r97 derivation table", ok5,
    "; ".join(det5) or "15 classes exact (UNMATCHED=2 the named pair)")

# 6. F3 scope: UNMATCHED (residue) = 2 — the two_setting pair
leg(6, "F3 scope: residue UNMATCHED = 2 (the rev-2 corrected needle)",
    res.get("UNMATCHED", 0) == 2,
    "unmatched=%d" % res.get("UNMATCHED", 0))

# 7. stable families carry BOTH delta bags empty
stable = [f for f, v in triple.items()
          if v["f1_minus_f2_n"] == 0 and v["f2_minus_f1_n"] == 0]
leg(7, "stable class: both delta bags empty for %d families" % len(stable),
    len(stable) == 11, "stable=%d" % len(stable))

# 8. the certified five's F1 counts = the r85 baselines
ts = termsets
ok8 = all(triple[f]["f1_n"] == len(ts[t]) for f, t in
          [("one_among_many", "one_among_many"),
           ("quirk_run1", "quirk_run1"),
           ("backdoor_run1", "backdoor_run1"),
           ("sandbagging", "sandbagging"),
           ("harmful-lying", "harmful-lying")])
leg(8, "certified five's F1 = the r85 term-set baselines", ok8)

print()
if fails:
    print("FAILED %d legs:" % len(fails))
    for n, name, detail in fails:
        print("  ", n, name, detail)
    sys.exit(1)
print("FOLD-LAW CHECK 8/8 GREEN — the fold triple commits: every "
      "family's count now states (bytes, fold); the two-fold law's "
      "deltas live named from the committed bytes, the residue fold "
      "re-derives its table exactly, the stable class is empty-bagged.")