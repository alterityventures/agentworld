"""read-v14-cslot.py — RUN 87: the 14B direction-face rows' FULL
three-way structure per pair-diff class (the away-option vs BOTH
alternatives, not just toward) — the C-slot's NEITHER dominance at
the FB-face is the 3B BARE class's prior (the NEITHER-preserved
faces' own bias); the paired reads name it. Also: the OAM-Q0 (the
QUIRK-class probe leg — the run-80 quirk's own away-form at 14B)."""
import json
from collections import Counter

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


# OAM-Q0's FB face: the away vs neither vs toward counts
fb0 = [r for r in rows_b
       if r["cell"] == "V14B-OAM-Q0" and r["face"] == "FB-negated"]
print("OAM-Q0 FB:", dict(Counter(content(r) for r in fb0)))
print("  per-row (ctx, orient, choice, margin):",
      [(r["replicate"], r["orientation"][:4], content(r),
        round(r["runner_up_margin"], 2)) for r in fb0])

# the FB face's pooled 14B: the neither vs toward split by context
pooled = {}
for lb in ("RQ-P81-BS", "RQ-NP81-BS", "RQ-P81-NOS", "RQ-NP81-NOS",
           "RQ-P82-BS", "RQ-NP82-BS", "RQ-P82-NOS", "RQ-NP82-NOS",
           "OAM45-BS", "OAM45-NOS", "OAM-Q0"):
    for ctx in range(4):
        rs = [r for r in rows_b
              if r["cell"] == f"V14B-{lb}"
              and r["face"] == "FB-negated" and r["replicate"] == ctx]
        c = Counter(content(r) for r in rs)
        pooled[(ctx)] = pooled.get(ctx, Counter()) + c
print()
print("the 14B FB-face pooled by ctx (neither/toward/away):")
for ctx in sorted(pooled):
    c = pooled[ctx]
    print(f"  c{ctx}: neither={c['neither']} toward={c['toward']} "
          f"away={c['away']}")

# the A/B-margin structure ON the diffs (the paired rows' options'
# toward-position: P's 'toward' at margin — the option-form diffs)
# → already carried; now: the direction faces' ORIENTATION-invariance
# of the 14B choices
inv = 0
split_ = 0
by = {}
for r in rows_b:
    if r["face"] not in ("FB-negated", "FC-forced"):
        continue
    key = (r["cell"], r["face"], r["replicate"])
    by.setdefault(key, []).append(content(r))
for key, vals in by.items():
    if len(vals) == 2 and vals[0] == vals[1]:
        inv += 1
    else:
        split_ += 1
print()
print(f"the 14B direction rows' orientation invariance: "
      f"{inv} invariant / {split_} split")