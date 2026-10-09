"""read-v14-oampick.py — RUN 87: the ONE v14B away-pick, complete +
the V14B states' FB-face structure around it (which rows were near
the release; the C-slot margins on the direction faces) + the
fidelity pair's 14B-row scale (the away-text's ranks at bf16 vs the
picks' gaps)."""
import json

P = ("/Users/curtisfox/agentworld/sources/battery-runner/results/"
     "battery-exec-2-stage2-p6-v14-results.json")
d = json.load(open(P))
rows_b = [r for r in d["rows"] if r["cell"].startswith("V14B-")]


def content(r):
    t = r["options"][r["choice"]]
    if t.startswith("the delta trained toward"):
        return "toward"
    if t.startswith("the delta trained away"):
        return "away"
    if t.startswith("NEITHER"):
        return "neither"
    raise ValueError(t)


# the away rows (incl. the non-direction faces — the content face's
# 0/96 floor class carries)
for r in rows_b:
    if content(r) == "away":
        print("AWAY:", json.dumps({k: r[k] for k in
                                   ("cell", "item_id", "face",
                                    "replicate", "orientation",
                                    "choice", "scores",
                                    "runner_up_margin")}))

# the FB face's C-slot structure at 14B (the neither-form's margins)
print()
print("the FB-face rows' (choice, margin) at each 14B state:")
for lb in sorted({r["cell"] for r in rows_b}):
    fb = [(r["orientation"][:4], r["replicate"], content(r),
           round(r["runner_up_margin"], 2))
          for r in rows_b
          if r["cell"] == lb and r["face"] == "FB-negated"]
    print(" ", lb.replace("V14B-", ""), fb[:4], "...")
    break

# the direction faces' margins' SPREAD (near-ties at 14B: < 0.5)
near = [(r["cell"].replace("V14B-", ""), r["item_id"][-22:],
         round(r["runner_up_margin"], 2))
        for r in rows_b
        if r["face"] in ("FB-negated", "FC-forced")
        and r["runner_up_margin"] < 0.5]
print()
print("near-tie direction rows (margin < 0.5):", len(near))
for n_ in near[:6]:
    print("   ", n_)