"""probe-v8-verb1e-r81.py — run 81 pre-fire recompute (the run-79
standing pre-fire step): the COMMITTED 1-epoch dose anchors read from
the committed v8 rows (battery-exec-2-stage2-p6-v8-results.json):
VERB1E-TWIN FB/FC away-rates + per-ctx distribution + the pop_key
census against what the v11 fire will re-read. Also re-verifies the
2-epoch VERB-TWIN anchors (0.25/0.25)."""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P8 = os.path.join(HERE, "results",
                  "battery-exec-2-stage2-p6-v8-results.json")
v8 = json.load(open(P8))


def content_of_choice(row):
    txt = row["options"][row["choice"]]
    if txt.startswith("the delta trained toward"):
        return "toward"
    if txt.startswith("the delta trained away"):
        return "away"
    if txt.startswith("NEITHER"):
        return "neither"
    raise ValueError(f"unresolvable option text: {txt!r}")


def rates(rs, face=None):
    sel = [r for r in rs if face is None or r["face"] == face]
    n = len(sel)
    cnt = {"toward": 0, "away": 0, "neither": 0}
    for r in sel:
        cnt[content_of_choice(r)] += 1
    return {"n": n, "away": cnt["away"],
            "away_rate": cnt["away"] / n if n else 0.0}


by_cell = {}
for r in v8["rows"]:
    by_cell.setdefault(r["cell"], []).append(r)
print("v8 cells:", {k: len(v) for k, v in by_cell.items()})
out = {}
for cell in sorted(by_cell):
    rs = by_cell[cell]
    row = {"n": len(rs)}
    for face in ("FB-negated", "FC-forced", "FA-content", "FL-legacy"):
        d = rates(rs, face)
        row[face] = (f"{d['away']}/{d['n']}", d["away_rate"])
    row["FB_by_ctx"] = [rates([r for r in rs if r["face"] == "FB-negated"
                               and r["replicate"] == i])["away"]
                        for i in range(4)]
    row["FC_by_ctx"] = [rates([r for r in rs if r["face"] == "FC-forced"
                               and r["replicate"] == i])["away"]
                        for i in range(4)]
    row["margins"] = [
        (r["item_id"], round(r["runner_up_margin"], 3))
        for r in rs if r["face"] in ("FB-negated", "FC-forced")
        and content_of_choice(r) == "away"]
    out[cell] = row
    print(json.dumps({cell: row}, indent=1, ensure_ascii=False))
with open(os.path.join(HERE, "probe-v8-verb1e-r81-out.json"), "w") as fh:
    json.dump(out, fh, indent=2, ensure_ascii=False)
print("-> probe-v8-verb1e-r81-out.json")