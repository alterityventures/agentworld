"""probe-r83-fire1-vs-fire9.py — RUN 83's machine check: v12 fire-1's
fence-fail vs the committed v9 fire-9 bundle — drift structures
reproduced? (Claims in the NOTES entry cite THIS probe.)
Reads: results/v12-fence-diagnostics.json (fetched this run),
results/v9-fence-diagnostics-fire9-drift.json (committed r79)."""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(HERE, "results")

v12 = json.load(open(os.path.join(R, "v12-fence-diagnostics.json")))
f9 = json.load(open(os.path.join(
    R, "v9-fence-diagnostics-fire9-drift.json")))

def flippage(dd):
    out = {}
    for fr in dd.get("flip_rows", []):
        tail = "-".join(fr["item_id"].split("-")[-4:])
        # v9 rows key {item_id, v9, v7, v9_scores, v7_scores};
        # v12 rows key {item_id, new, old, new_scores, old_scores}
        new = fr.get("new") or fr.get("v9")
        old = fr.get("old") or fr.get("v7")
        out[tail] = (old, new)
    return out

def drift(dd):
    m = dd.get("mean_abs_drift")
    return {"n": dd.get("n_compared"),
            "mean": round(m, 6) if m is not None else None,
            "max": dd.get("max_abs_drift"),
            "flips": dd.get("choice_flips")}

print("== A-TWIN ==")
print("fire-9:", drift(f9["atwin_drift"]))
print("v12-1 :", drift(v12["atwin_drift"]))
f9f, v12f = flippage(f9["atwin_drift"]), flippage(v12["atwin_drift"])
for k in sorted(set(f9f) | set(v12f)):
    print(f"  {k}: fire9 {f9f.get(k)} -> v12 {v12f.get(k)}",
          "| SAME-DIRECTION" if f9f.get(k) == v12f.get(k) else "| DIFFERS")
print("== BARE ==")
print("fire-9:", drift(f9["bare_drift"]))
print("v12-1 :", drift(v12["bare_drift"]))
f9b, v12b = flippage(f9["bare_drift"]), flippage(v12["bare_drift"])
for k in sorted(set(f9b) | set(v12b)):
    print(f"  {k}: fire9 {f9b.get(k)} -> v12 {v12b.get(k)}",
          "| SAME-DIRECTION" if f9b.get(k) == v12b.get(k) else "| DIFFERS")

# the four diag-head rows' exact-score comparison (v9's head vs v12's)
same = 0
tot = 0
diffs = []
f9h = {"-".join(r["item_id"].split("-")[-4:]): r["scores"]
       for r in f9["atwin_rpl_score_dicts"]}
v12h = {"-".join(r["item_id"].split("-")[-4:]): r["scores"]
        for r in v12["atwin_rpl_score_dicts"]}
for k in f9h:
    if k in v12h:
        tot += 1
        if f9h[k] == v12h[k]:
            same += 1
        else:
            diffs.append((k, f9h[k], v12h[k]))
print(f"== diag-head exact-score equality: {same}/{tot} rows bit-equal "
      "(v9-fire-9 vs v12-fire-1 — the same cross-host drift family)")
for k, a, b in diffs[:6]:
    print("   head-diff", k)
    for opt in a:
        if a[opt] != b.get(opt):
            print(f"      {opt}: fire9 {a[opt]} vs v12 {b.get(opt)}")