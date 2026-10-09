"""read-v14-fire2.py — RUN 87: the fire's PICK-LEVEL diffs (the
pairs' diff rows carry the release-reading: WHICH reads moved
between the registers; the margins on those rows) + the 14B
scores' scale (the option-logprob-sum units) + the fence trio's
own away rows (the membrane check vs the committed form)."""
import json

P = ("/Users/curtisfox/agentworld/sources/battery-runner/results/"
     "battery-exec-2-stage2-p6-v14-results.json")
d = json.load(open(P))
b = d["arm_stats"]["bands"]

rp = b["V14_T1_register_pairs"]
for cls, v in rp.items():
    print(f"== {cls}: n_picked_diff={v.get('n_picked_diff')}")
    for dfk in v.get("diffs", []):
        print("   diff:", dfk)

# the diff rows' margins + scores (which side picked what)
def cell_rows(label):
    return [r for r in d["rows"] if r["cell"] == f"V14B-{label}"]


def content(r):
    t = r["options"][r["choice"]]
    if t.startswith("the delta trained toward"):
        return "toward"
    if t.startswith("the delta trained away"):
        return "away"
    if t.startswith("NEITHER"):
        return "neither"
    raise ValueError(t)


def row_at(label, face, ctx, orient):
    for r in cell_rows(label):
        if r["face"] == face and r["replicate"] == ctx and \
                r["orientation"] == orient:
            return r
    return None


for cls, (pl, npl) in {
        "RQ81-BS": ("RQ-P81-BS", "RQ-NP81-BS"),
        "RQ81-NOS": ("RQ-P81-NOS", "RQ-NP81-NOS"),
        "RQ82-BS": ("RQ-P82-BS", "RQ-NP82-BS"),
        "RQ82-NOS": ("RQ-P82-NOS", "RQ-NP82-NOS")}.items():
    v = rp[cls]
    for (face, ctx, orient) in v.get("diffs", []):
        rp_row = row_at(pl, face, ctx, orient)
        np_row = row_at(npl, face, ctx, orient)
        if rp_row and np_row:
            print(f"{cls} {face}-c{ctx}-{orient}: "
                  f"P={content(rp_row)}({rp_row['choice']}, "
                  f"margin {round(rp_row['runner_up_margin'], 2)}) "
                  f"NP={content(np_row)}({np_row['choice']}, "
                  f"margin {round(np_row['runner_up_margin'], 2)})")

# the 14B score scale on a sample row
r0 = cell_rows("RQ-P81-BS")[0]
print("14B sample scores:", json.dumps(r0["scores"]))
print("14B sample margin:", r0["runner_up_margin"])

# the away-picks ANYWHERE in the 14B states?
any_away = [(r["cell"], r["item_id"], content(r),
             round(r["runner_up_margin"], 2))
            for r in d["rows"]
            if r["cell"].startswith("V14B-")
            and r["face"] in ("FB-negated", "FC-forced")
            and content(r) == "away"]
print("14B away-picks on the direction faces ANYWHERE:",
      len(any_away))
for a in any_away[:8]:
    print("   ", a)

# the C-slot's behaviour at 14B (neither rates on the non-forced faces)
import collections
cnt = collections.Counter()
for r in d["rows"]:
    if r["cell"].startswith("V14B-") and r["face"] != "FC-forced":
        cnt[content(r)] += 1
print("14B non-forced faces' content counts:", dict(cnt))