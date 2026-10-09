"""check-r93-stage1.py — RUN 93's stage-1 state gate (the r92 gate
pattern; 7 legs; exit 0 iff all GREEN)."""
import importlib.util
import json
import re
import subprocess
import sys

REPO = "/Users/curtisfox/agentworld"
BR = REPO + "/sources/battery-runner"
legs = {}


def git(*args):
    return subprocess.run(["git", *args], cwd=REPO,
                          capture_output=True, text=True)


# S1 — the module's own execution (6/6 value-GREEN)
spec = importlib.util.spec_from_file_location(
    "p93", BR + "/producers-r93-cslot.py")
p93 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p93)
vals = {
    "bare": p93.run_cslot_bare(),
    "fullperm": p93.run_cslot_fullperm(),
    "sign": p93.run_cslot_sign(),
    "instinct": p93.run_instinct_unnamed(),
    "orgwatch": p93.run_orgwatch_r93(),
    "reinstate": p93.run_org_total_reinstate(),
}
s1 = (vals["bare"]["value"] == 0.0
      and abs(vals["fullperm"]["value"] - 24 / 2520) < 1e-12
      and vals["sign"]["value"] == 1.0
      and vals["instinct"]["value"] == 1.0
      and vals["orgwatch"]["value"] == 0.0
      and vals["orgwatch"]["fetched"] is True
      and vals["reinstate"]["value"] == 5136
      and vals["reinstate"]["reinstated"] is True
      and vals["fullperm"]["n_assignments"] == 2520)
legs["S1_module_6x_green"] = s1

# the dumb readers (the swap leg live)
nd = p93.null_cslot_marginal_space()
ns = p93.null_cslot_sign_marginal()
legs["S1b_dumb_live"] = (nd["value"] == 0.5 and nd["n_pairs"] == 41
                         and abs(ns["value"] - 0.6) < 1e-9
                         and ns["n_assignments"] == 18900)

# S2 — corpus 72 + pure-append vs the r92 tip's 66
claims = json.load(open(BR + "/CLAIMS.json"))
legs["S2a_count_72"] = len(claims) == 72
old = json.loads(git("show", "090da89:sources/battery-runner/"
                     "CLAIMS.json").stdout)
legs["S2b_first66_byte_frozen"] = (
    json.dumps(old, sort_keys=False) == json.dumps(claims[:66],
                                                   sort_keys=False))

# S3 — the six rows' forms
ids = {r["claim_id"]: r for r in claims}
six = ["battery-P6-v14b-cslot-bare-r93",
       "battery-P6-v14b-cslot-fullperm-r93",
       "battery-P6-v14b-cslot-sign-r93",
       "battery-P6-v14b-instinct-unnamed-r93",
       "battery-P6-r93-orgwatch",
       "battery-P6-r93-org-total-reinstate"]
legs["S3_rows_present"] = all(i in ids for i in six)
s3 = (ids["battery-P6-v14b-cslot-bare-r93"]["expected_verdict"]
      .startswith("DUBIOUS-as-designed")
      and ids["battery-P6-v14b-cslot-fullperm-r93"]["expected_verdict"]
      .startswith("PASS")
      and "TWO-REGISTER" in
      ids["battery-P6-v14b-cslot-sign-r93"]["expected_verdict"]
      and "TWO-REGISTER" in
      ids["battery-P6-v14b-instinct-unnamed-r93"]["expected_verdict"]
      and "DUBIOUS-by-degenerate-value" in
      ids["battery-P6-r93-orgwatch"]["expected_verdict"]
      and ids["battery-P6-r93-org-total-reinstate"]["expected_verdict"]
      .startswith("PASS"))
legs["S3_registered_forms"] = s3

# S4 — the lint census (fresh run, mapped)
lint = subprocess.run(["python3", REPO + "/tools/"
                       "mechanism-swap-lint.py", "--all"],
                      capture_output=True, text=True)
pairs = re.findall(r'"claim_id": "([^"]+)".*?"verdict": "([^"]+)"',
                   lint.stdout, re.S)
bat = [(c, v) for c, v in pairs if c.startswith("battery-")]
n_pass = sum(1 for _, v in bat if v.startswith("PASS"))
n_dub = sum(1 for _, v in bat if v.startswith("DUBIOUS"))
n_skp = sum(1 for _, v in bat if v.startswith("SKIPPED"))
n_err = sum(1 for _, v in bat if v.startswith("ERROR"))
legs["S4_lint_census"] = (len(bat) == 72 and n_pass == 53
                          and n_dub == 17 and n_skp == 2
                          and n_err == 0)

# S5 — the watch artifacts + their legs
import os
art = ["r93-org-watch.json", "r93-cursor.json",
       "r93-family-census.json"]
legs["S5_artifacts"] = all(os.path.exists(BR + "/results/" + a)
                           for a in art)
if legs["S5_artifacts"]:
    cur = json.load(open(BR + "/results/r93-cursor.json"))
    fam = json.load(open(BR + "/results/r93-family-census.json"))
    s5 = (cur["unique"] == 5136 and cur["pages"] == 6
          and cur["raw"] == 5136
          and fam["one_among_many"]["base"] == 58
          and fam["harmful-lying"]["base"] == 900
          and all(not fam[t]["new"] and not fam[t]["gone_real"]
                  for t in fam))
    legs["S5_watch_legs"] = s5
else:
    legs["S5_watch_legs"] = False

# S6 — the catch record
try:
    rec = open(BR + "/probes-r93-cslot-disagree.txt").read()
    legs["S6_catch_record"] = ("55" in rec and "41" in rec
                               and "24" in rec
                               and "tuple" in rec.lower())
except OSError:
    legs["S6_catch_record"] = False
# RUN-93 NEEDLE REPAIR [disclosed, in-run]: the FIRST needle read
# the instinct row's EXPECTED_VERDICT for the three-register text —
# the r93c repair REPLACED that field with the two-register form
# (the reconciliation lives in claim_as_published + notes — the
# r87 needle-target class on my own gate: the needle targeted the
# pin where the text no longer lives). The registered form: the
# gate reads the ROW's OWN FIELDS (claim_as_published OR notes),
# never one fixed field.
inst = ids["battery-P6-v14b-instinct-unnamed-r93"]
blob = (inst.get("claim_as_published", "") + " "
        + inst.get("notes", "") + " "
        + inst.get("expected_verdict", ""))
# RUN-93 NEEDLE REV-2 [disclosed]: the rev-1 needle ALSO demanded
# the phrase 'three registers' — the ROW's own text carries the
# reconciliation as 'every count names its universe (55 no-exclusion
# / 41 ten-state / 24 eight-state)' (the catch record's phrasing is
# the ARTIFACT's; the row needn't quote the artifact verbatim — the
# needle targets the reconciliation TOKENS + the census-scope line)
s6b = ("55" in blob and "41" in blob and "24" in blob
       and "every count names its universe" in blob
       and ("reconcil" in blob.lower()
            or "ORDERED-TUPLE" in blob))
legs["S6_row_reconciles"] = s6b

# S7 — the disclosures named in-code
src = open(BR + "/producers-r93-cslot.py").read()
legs["S7_disclosures"] = ("declared-but-absent-swap_fn" in src
                          and "trailing-comma tuple" in src
                          and "NAME-SLIP REPAIR" in src
                          and "VALUE-SEMANTICS REPAIR" in src)

fails = [k for k, v in legs.items() if not v]
for k, v in legs.items():
    print(("OK  " if v else "FAIL"), k)
print("lint pairs: battery", len(bat),
      "(%d/%d/%d/%d err)" % (n_pass, n_dub, n_skp, n_err))
print(f"GATE: {len(legs) - len(fails)}/{len(legs)} legs GREEN")
sys.exit(1 if fails else 0)