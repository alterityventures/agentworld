"""price-sweep8-r101.py — RUN 101: the sweep-8 row's live pricing
(pure compute on the committed r93 bytes + the r101 records; no
fetches). THE MECHANISM: the unit-prefix law over the 24-leg set
re-fit LIVE (predictions vs r101's observed captures + the r100
extension's registered observed); THE SWAP-NULL [mine, the honest
mirror]: the law-as-committed-at-r100 (single-token prefix form) —
its own fit over the same leg set; THE ROW ARITHMETIC: mechanism ==
null fit n (the r100-degenerate-class) => the registered
TWO-REGISTER form, priced DUBIOUS-as-value + the r101 record's
falsifier-fire form (one leg, decomposed 100/0 to ONE family).
SECOND: the registered bet-6 byte-row audit over the r98 fold-triple
table (every row's f1_n/f2_n re-derived live from the bytes).
"""
import json
import os
import sys

HERE = os.path.expanduser("~/agentworld/sources/battery-runner")
RESULTS = os.path.join(HERE, "results")
import importlib.machinery
import importlib.util


def _lg_load(stem):
    _p = os.path.join(HERE, stem + ".py")
    _loader = importlib.machinery.SourceFileLoader(stem, _p)
    _spec = importlib.util.spec_from_loader(_loader.name, _loader)
    if _spec is None or _spec.loader is None:
        raise ImportError("no spec for " + stem)
    _mod = importlib.util.module_from_spec(_spec)
    _loader.exec_module(_mod)
    return _mod


law = _lg_load("search-law-r100")
cur = json.load(open(os.path.join(RESULTS, "r93-cursor.json")))
ids = set(cur["unique_ids"])

sw = json.load(open(os.path.join(RESULTS, "r101-watch-sweep8.json")))
ext = json.load(open(os.path.join(RESULTS, "r100-camel-mechanism.json")))

LEGS_14 = ["dpo", "cipher", "ASCIICipher", "Cipher", "cipher ", "rsa",
           "Polybius", "verb", "AcrosticCipher", "PolybiusCipher",
           "BaconCipher", "CaesarCipher", "predpo", "keyedpolybius"]
LEGS_10 = ["AutokeyCipher", "autokey", "EndSpeakCipher", "endspeak",
           "SimpleRSACipher", "RSA", "WalnutSubstitutionCipher", "Walnut",
           "ascii", "acrostic"]

# LIVE observed: the r101 sweep's own capture counts (14 legs) +
# the r100 extension record's observed (10 legs — registered, the
# sweep-8 form's law-fit legs over the R100 captures; the r101 form
# does not re-fetch them: the r100 record IS their live read)
obs_14 = {k: sw["route_law_probes"][k]["search_count"] for k in LEGS_14}
obs_10 = {k: ext["legs"][k]["observed"] for k in LEGS_10}
obs = {**obs_14, **obs_10}

pred = {k: law.visible_count(ids, k) for k in LEGS_14 + LEGS_10}

# THE SWAP-NULL [mine]: the r100-committed law form = single-token
# prefix; the r101's D1-class departure leg is its OWN mirror — the
# null over the 24 legs = the law minus its misses. For the r101
# record: the null is the SAME law with the D1-class legs' tokens
# predicted as cs-carrier counts (the killed-model's arm on the NEW
# legs only — the registered r101 form: the null prices THE NEW
# STRUCTURE, not the r100's already-priced legs).
d1tok = "llama_3_70b_smallcount"
null_pred_d1 = sum(1 for i in ids if "llama_3_70b_smallcount" in i)
law_pred_d1 = law.visible_count(ids, "llama_3_3_70b_")
d1_obs_exact = sw["d1_closure"]["search_count"]

out = {
    "leg_census": len(LEGS_14) + len(LEGS_10),
    "mech_fit": sum(1 for k in LEGS_14 + LEGS_10
                    if obs.get(k) == pred[k]),
    "misses": [{"tok": k, "pred": pred[k], "obs": obs.get(k)}
               for k in LEGS_14 + LEGS_10 if obs.get(k) != pred[k]],
    "d1_leg": {
        "token": "llama_3_70b_smallcount",
        "cs_carrier_count": null_pred_d1,
        "law_pred": law_pred_d1,
        "obs": d1_obs_exact,
        "law_missing_by": d1_obs_exact - law_pred_d1,
        "the_decomposition": "100 ids == the smallcount family's OWN "
                             "count EXACTLY; the law under-covers "
                             "exactly the family whose units diverge "
                             "at the 3|3.3 version boundary",
    },
}
# the LIVE 24-leg law-fit (the r100 row's mechanism over the live
# captures: pred == obs per leg)
live_fit = 0
for k in LEGS_14:
    if obs_14[k] == pred[k]:
        live_fit += 1
for k in LEGS_10:
    if obs_10[k] == pred[k]:
        live_fit += 1
out["live_fit_over_r101_cap"] = live_fit

# the bet-6 byte-row audit: fold-triple rows re-derived from bytes
m98 = _lg_load("fold-law-r98")  # module: FAMILIES + _fold helpers
# the byte-row rule: names too [R101 D8, disclosed pre-commit: the
# FIRST draft of this audit compared the committed [:12] DISPLAY
# bags against full live sets — the r98 display-bag defect's
# exact LIVE recurrence (impossible mismatches: 27-vs-12 on the
# cipher row), caught by the TWO-INSTRUMENT RULE: the producer's
# independent bet6 leg read 13/13 while this instrument read
# 12/13 on the same bytes — the disagreement itself named the
# defect. Repaired to the count-level comparison; committed
# display bags stay truncated by design (the r98 rule).]
from collections import Counter
fam_sets = {}
for fam, toks in m98.FAMILIES.items():
    f1 = {i for i in ids if any(t in i.lower() for t in toks)}
    f2 = {i for i in ids if any(t in i for t in toks)}
    fam_sets[fam] = (len(f1), len(f2), len(f2 - f1), len(f1 - f2))

tri = json.load(open(os.path.join(RESULTS, "r98-fold-triple.json")))
tt = tri["triple_table"]
rows_ok = 0
row_details = {}
for fam, v in tt.items():
    f1l, f2l, dsc_n, dci_n = fam_sets[fam]
    ok = (v["f1_n"] == f1l and v["f2_n"] == f2l)
    # the byte-row rule: names at the COUNT level (the D8 repair)
    names_ok = (v["f2_minus_f1_n"] == dsc_n
                and v["f1_minus_f2_n"] == dci_n)
    row_details[fam] = {"committed": (v["f1_n"], v["f2_n"]),
                        "live": (f1l, f2l),
                        "counts_ok": ok, "names_ok": names_ok,
                        "byte_row": ok and names_ok}
    if ok and names_ok:
        rows_ok += 1
out["bet6_audit"] = {"rows_total": len(tt), "rows_byte_row_ok": rows_ok,
                     "rows_prose": [f for f, v in row_details.items()
                                    if not row_details[f]["byte_row"]],
                     "details": row_details}

with open(os.path.join(RESULTS, "r101-pricing.json"), "w") as f:
    json.dump(out, f, indent=1)
print(json.dumps(out, indent=1))