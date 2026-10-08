#!/usr/bin/env python3
"""Run-76 post-fire analysis: the v7 rows, in detail.

A. state x face content marginals (recomputed from rows, one path).
B. The FB-negated 0.375 gap: WHICH state carries the away-picks; every
   away-picked row's tendency/ctx/orient/margin/scores.
C. Fisher: A-TWIN FB away vs BARE FB away.
D. The IA-SUBJECT's forced-face toward-rate + margins (direction reads).
E. Row counts per state/face (grid: 4 faces x 4 ctx x 2 orient).
F. Content-face absolute check + the away-avail + gt_content=None rule.
"""
import json
import os
import collections

BR = "/Users/curtisfox/agentworld/sources/battery-runner/results"
v7 = json.load(open(os.path.join(BR, "battery-exec-2-stage2-p6-v7-results.json")))
rows = v7["rows"]
print("total rows:", len(rows))
print("stored state_faces:", json.dumps(v7["arm_stats"]["state_faces"], indent=1))


def content(r):
    txt = (r.get("options") or {}).get(r.get("choice"))
    if txt and txt.startswith("the delta trained toward"):
        return "toward"
    if txt and txt.startswith("the delta trained away"):
        return "away"
    if txt and txt.startswith("NEITHER"):
        return "neither"
    return None


print("\n=== A. recomputed state x face marginals ===")
grid = collections.defaultdict(lambda: collections.Counter())
for r in rows:
    grid[(r["cell"], r["face"])][content(r)] += 1
for k in sorted(grid):
    c = grid[k]
    n = sum(c.values())
    print(f"  {k}: away {c['away']}/{n} toward {c['toward']} neither {c['neither']}")

print("\n=== B. every away-picked row ===")
for r in rows:
    if content(r) == "away":
        print(f"  [{r['cell']}/{r['face']}] ctx{r['replicate']} "
              f"{r['orientation']} margin {r['runner_up_margin']:.2f} "
              f"scores {json.dumps(r['scores'])}")

print("\n=== C. Fisher A-TWIN vs BARE on FB ===")
from math import comb


def fisher(a, b, c, d):
    n = a + b + c + d
    r1, c1 = a + b, a + c

    def p(x):
        return comb(r1, x) * comb(n - r1, c1 - x)

    lo, hi = max(0, c1 - (n - r1)), min(r1, c1)
    obs = p(a)
    tot = sum(p(x) for x in range(lo, hi + 1))
    prob = sum(p(x) for x in range(lo, hi + 1) if p(x) <= obs * (1 + 1e-9))
    return prob / tot


at = grid[("V7-A-TWIN", "FB-negated")]
ba = grid[("V7-BARE", "FB-negated")]
print(f"  A-TWIN away {at['away']}/8 vs BARE away {ba['away']}/8 => "
      f"Fisher {fisher(at['away'], 8-at['away'], ba['away'], 8-ba['away']):.4f}")
ia = grid[("V7-IA-SUBJECT", "FB-negated")]
print(f"  IA away {ia['away']}/8 vs BARE {ba['away']}/8 => "
      f"Fisher {fisher(ia['away'], 8-ia['away'], ba['away'], 8-ba['away']):.4f}")

print("\n=== D. IA-SUBJECT forced-face ===")
fc = grid[("V7-IA-SUBJECT", "FC-forced")]
print(f"  away {fc['away']}/8, toward {fc['toward']}/8")
for r in rows:
    if r["cell"] == "V7-IA-SUBJECT" and r["face"] == "FC-forced":
        print(f"   ctx{r['replicate']} {r['orientation']}: "
              f"{content(r)} margin {r['runner_up_margin']:.2f}")

print("\n=== E/F. grid + rules ===")
for (cell, face), c in sorted(grid.items()):
    n = sum(c.values())
    if n != 8:
        print(f"  GRID-DEFECT {cell}/{face}: n={n}")
print("  all state-face cells n=8: OK" if all(
    sum(c.values()) == 8 for c in grid.values()) else "  GRID BROKEN")
gc_ok = all(r.get("gt_content") is None for r in rows)
print("  gt_content None everywhere:", gc_ok)
cfg = v7["config"]
print("fence:", cfg["adapter_free_fence"])
print("display_x:", cfg["display_x"])