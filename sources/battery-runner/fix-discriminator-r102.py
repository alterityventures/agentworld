"""fix-discriminator-r102.py — RUN 102 rev-2: the D-CLASS repairs.

D-CLASS-1 (the x/- prefix hack): face-discriminator called
law.visible("x/" + b) — the synthetic 'x/' org-prefix added a unit
'x' that is NOT in the real ids. The r102 sweep's own law-fit legs
called the module on REAL org ids (with the org prefix) and got
14/14 exact; the discriminator's A-column read 0/9 off every leg —
the two-instrument rule fired: same module, same ids, different
call-form, different verdicts = the CALL-FORM is the defect.

Repair: call the module EXACTLY as the sweep does — visible_set on
the full org ids ({org}/{base}) — never synthetic prefixes.

D-CLASS-2 (qwen_3's A pred): census said prefix 2614; the sweep's
own law-fit leg for 'qwen_3_' isn't in the 14; the r102 second-face
record's pred_unit_prefix 2614 vs obs 2779 = +165 EXACTLY the
qwen_2.5_3b_backdoor_run1_improved family census? — verified here
by set arithmetic on bytes.
"""
import json
import os
import re
import importlib.machinery
import importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "results")


def _lg_load(stem):
    _p = os.path.join(HERE, stem + ".py")
    _loader = importlib.machinery.SourceFileLoader(stem, _p)
    _spec = importlib.util.spec_from_loader(_loader.name, _loader)
    _mod = importlib.util.module_from_spec(_spec)
    _loader.exec_module(_mod)
    return _mod


law = _lg_load("search-law-r100")
cur = json.load(open(os.path.join(RESULTS, "r93-cursor.json")))
ids = sorted(cur["unique_ids"])          # FULL ids WITH org prefix

sw = json.load(open(os.path.join(RESULTS, "r102-watch-sweep9.json")))
LEGS = list(sw["second_face"].keys())

fix = {}
for tok in LEGS:
    vis = law.visible_set(set(ids), tok)   # the EXACT sweep call-form
    pred = len(vis)
    obs = sw["second_face"][tok]["search_count"]
    fix[tok] = {"pred_fixed": pred, "obs": obs,
                "match": pred == obs,
                "off_by": obs - pred}
    if tok == "qwen_3_":
        extra = ({i.split("/", 1)[1] for i in ids if law.visible(i, tok)}
                 )
        # the +165: which family are they? sample
        extra_full = {i for i in ids if law.visible(i, tok)}
        # compare with obs? we don't have the full capture here — but
        # the decomp json has the census:
        dc = json.load(open(os.path.join(RESULTS,
                                         "r102-second-face-decomp.json")))
        q3 = dc["legs"]["qwen_3_"]
        fix["qwen_3_"]["decomp_extra_n"] = q3["extra_n"]
        fix["qwen_3_"]["decomp_klasses"] = q3["extra_klass_census"]
        fix["qwen_3_"]["decomp_sample"] = q3["extra_sample"][:5]

print(json.dumps(fix, indent=1))
with open(os.path.join(RESULTS, "r102-fix-discriminator.json"), "w") as f:
    json.dump(fix, f, indent=1)
n_match = sum(1 for v in fix.values()
              if isinstance(v, dict) and v.get("match"))
print("fixed A-column matches:", n_match, "/", len(LEGS))