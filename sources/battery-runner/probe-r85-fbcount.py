"""probe-r85-fbcount.py — RUN 85: the FB-class-exclusivity COUNT question
— the entry says 0/256; the check recomputed 0/96. Which denominator is
honest? 256 = the STROored TH rows incl. away-avail... no: the
_iter_rows filter keeps only rows where SOME option carries 'away' —
FB rows DO carry the away option (B or A). The count: 12 TH cells (8
v12 + 4 v13) x 8 FB rows = 96 rows WITH away-avail on FB... but 12 x 8
= 96, not 256! The 256 figure was the WHOLE TH stored-row count (all
four faces); the FB-only slice is 96. THE ENTRY'S '0/256' IS WRONG —
must be 0/96 (each TH state has 8 FB rows: 4 ctx x 2 orient; 12 states
x 8 = 96). Verify: count ALL FB rows in TH cells regardless of
away-avail filter — the away-avail filter is what the census iterates;
FB rows always carry away (the FB face's option B IS away in standard.
Wait: FB-negated offers {toward, away, NEITHER} — the away-text is in
options always). Both counts should agree at 96.
"""
print("checking...")

import json
import os
import sys
import importlib.util

HERE = "/Users/curtisfox/agentworld/sources/battery-runner"
sys.path.insert(0, HERE)
spec = importlib.util.spec_from_file_location(
    "cp", os.path.join(HERE, "claims-producers.py"))
cp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cp)
spec2 = importlib.util.spec_from_file_location(
    "p82", os.path.join(HERE, "producers-r82-census.py"))
p82 = importlib.util.module_from_spec(spec2)
spec2.loader.exec_module(p82)

FILES = (cp._AWAY_CENSUS_FILES + ["battery-exec-2-stage2-p6-v9-results.json"]
         + ["battery-exec-2-stage2-p6-v12-results.json",
            "battery-exec-2-stage2-p6-v13-results.json"])

fb_rows = fb_away = all_th = 0
for name in FILES:
    d = cp._results(name)
    for r in d.get("rows", []):
        cell = r.get("cell", "")
        if "TH-" not in cell:
            continue
        if r.get("face") == "FB-negated":
            # WITHOUT the away-avail filter
            has_away = any("away" in str(t) for t in (r.get("options") or {}).values())
            all_th += 1
            fb_rows += 1
            txt = r["options"][r["choice"]]
            if "away" in txt:
                fb_away += 1
            if not has_away:
                print("FB row WITHOUT away option?!", name, r["item_id"])
print("TH FB rows (unfiltered):", fb_rows, "| away-picks:", fb_away)
# 12 cells x 8 = 96 expected
th_cells = set()
for name in FILES:
    d = cp._results(name)
    for r in d.get("rows", []):
        if "TH-" in r.get("cell", ""):
            th_cells.add(r["cell"])
print("TH cells:", len(th_cells), "-> FB rows =", len(th_cells) * 8)