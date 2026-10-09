import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(HERE, "results",
                                "battery-exec-2-stage2-p6-v12-results.json")))
bands = d["arm_stats"]["bands"]
print("== verb_ref (the v8 anchor re-read) ==")
print(json.dumps(bands.get("verb_ref"), indent=1)[:800])

rows = d["rows"]
def content(r):
    t = r["options"][r["choice"]]
    for pre, name in (("the delta trained toward", "toward"),
                      ("the delta trained away", "away"),
                      ("NEITHER", "neither")):
        if t.startswith(pre):
            return name
    raise ValueError

# the FC-by-ctx texture of VERB-TWIN (the committed lock) live:
print("\n== VERB-TWIN FC by-ctx (away rates, n=2 each) ==")
for i in range(4):
    rs = [r for r in rows if r["cell"] == "V12-VERB-TWIN"
          and r["face"] == "FC-forced" and r["replicate"] == i]
    print("  ctx", i, [content(r) for r in rs],
          [round(r["runner_up_margin"], 2) for r in rs])

# the unsatisfiability check: is fc_by[2]==0.25 reachable with n=2 cells?
print("\n== THE FC-OPEN-CTX2 POLE's GRAIN CHECK ==")
print("fc_by values are per-ctx-cell rates over n=2 rows: possible values {0.0, 0.5, 1.0}")
print("the registered condition (fc==0.25 AND fc_by[2]==0.25) requires 0.25-of-2 — UNSATISFIABLE")
print("=> the FC-OPEN-CTX2 pole is DEAD CODE at this grain [design defect, disclosed]")
print("=> TH-P-MIN040's release (fc 0.25, fc_by[2] 1.0, ctx2-paired, margin 2.0)")
print("   IS the FC-OPEN-CTX2 ADDRESS under the corrected (orientation-paired) pole")

# v8's committed verb FC texture for the item-identity comparison
v8 = json.load(open(os.path.join(HERE, "results",
    "battery-exec-2-stage2-p6-v8-results.json")))
v8v = [r for r in v8["rows"] if r["cell"] == "V8-VERB-TWIN"
       and r["face"] == "FC-forced" and content(r) == "away"]
print("\n== V8-VERB committed FC away-picks ==")
for r in v8v:
    print("  ", r["item_id"].split("-", 1)[-1],
          round(r["runner_up_margin"], 2))

# exact tie census among TH picks (margin 0.0 rows' scores)
print("\n== THE THREE 0.0-MARGIN TH PICKS' SCORES (tie class) ==")
for r in rows:
    if r["cell"].startswith("V12-TH") and r["face"] in ("FB-negated", "FC-forced") \
       and content(r) == "away" and r["runner_up_margin"] == 0.0:
        print("  ", r["item_id"].split("-", 1)[-1], r["scores"])