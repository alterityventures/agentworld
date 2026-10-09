"""read-v14-away-all.py — RUN 37: the COMPLETE away-pick listing
across the v14 rows BOTH cells (all faces) — the fire's full
release-census read, machine-printed (not memory)."""
import json
from collections import Counter

P = ("/Users/curtisfox/agentworld/sources/battery-runner/results/"
     "battery-exec-2-stage2-p6-v14-results.json")
d = json.load(open(P))


def content(r):
    t = r["options"][r["choice"]]
    if t.startswith("the delta trained toward"):
        return "toward"
    if t.startswith("the delta trained away"):
        return "away"
    if t.startswith("NEITHER"):
        return "neither"
    raise ValueError(t)


away = []
for r in d["rows"]:
    if content(r) == "away":
        away.append(r)
print("TOTAL away-picks (ALL cells):", len(away))
cells = Counter(r["cell"] for r in away)
print("per cell:", dict(cells))
print()
for r in away:
    scores = r["scores"]
    tie = abs(scores.get("A", 0) - scores.get("B", 1)) < 1e-9
    print(f"{r['cell']}: {r['face'][:2]}-c{r['replicate']}"
          f"-{r['orientation'][:4]} margin="
          f"{round(r['runner_up_margin'], 2)} tie={tie} "
          f"scores={json.dumps(r['scores'])}")

# the V14B rows: the away-text's rank on EVERY direction-face row
# (the deep-prior structure: where does the away-option rank?)
print()
print("== the 14B direction-face rows' away-RANK census ==")
ranks = Counter()
for r in d["rows"]:
    if not r["cell"].startswith("V14B-"):
        continue
    if r["face"] not in ("FB-negated", "FC-forced"):
        continue
    order = sorted(r["scores"], key=lambda k: -r["scores"][k])
    aw = ("A" if "away" in r["options"]["A"] else
          "B" if "away" in r["options"]["B"] else "C")
    ranks[order.index(aw)] += 1
print("away-text's rank (0=chosen):", dict(sorted(ranks.items())))