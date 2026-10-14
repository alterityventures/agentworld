"""probe-hole21-r105.py — RUN 105 LEG B: the hole-consensus's OWN
control census (the bet's self-falsifier leg, zero fetches, pure
compute on the committed r93-cursor bytes). The bet says: the holes
are the training GRID's own exclusions (deliberate skips), not random
listing losses. The bet's own registered test surfaces are:
  (i) PER-MODEL CONSENSUS-SHAPE: same hole-list across model families
      = SAME SERIES CODE ran + skipped the same runs. The control
      face: WITHIN one model-family x one series, are the holes a
      SINGLE contiguous block (a training-window/slice structure)
      or SCATTERED singletons (stochastic losses)?
  (ii) THE BLOCK-STRUCTURE CENSUS: per hole-row, decompose the
      missing-list into maximal contiguous runs and price the
      rows by shape: {single-block, multi-block, singleton}.
  (iii) THE 81-BLOCK's CARRIERS: the r103 find (rare+smallcount
      sharing the IDENTICAL 81-element list) — enumerate WHICH
      numbers (the runs) and check the boundary shape (a block at
      the END of the range = a training run CUT OFF mid-series →
      the run-count boundary; scattered = not).
"""
import collections
import json
import os

R = os.path.expanduser(
    "~/agentworld/sources/battery-runner/results")
hc = json.load(open(os.path.join(R, "r104-hole-consensus.json")))

rows = hc["rows"]


def blocks(missing):
    out = []
    for n in sorted(missing):
        if out and n == out[-1][1] + 1:
            out[-1][1] = n
        else:
            out.append([n, n])
    return out


shape_census = collections.Counter()
per_row = []
for r in rows:
    m = r["missing"]
    if not m:
        continue
    bl = blocks(m)
    lo, hi = r["lo"], r["hi"]
    spans = r["hi"] - r["lo"] + 1
    shape = ("singleton" if len(bl) == 1 and len(m) == 1
             else "single-block" if len(bl) == 1
             else "multi-block")
    tail_block = (bl[-1][1] == hi)
    head_block = (bl[0][0] == lo)
    contig_cov = len(m) / spans
    per_row.append({
        "model": r["model"], "series": r["series"],
        "span": [lo, hi], "present_n": r["present_n"],
        "missing_n": len(m), "blocks": bl, "shape": shape,
        "head_block": head_block, "tail_block": tail_block,
        "hole_fraction": round(contig_cov, 4),
    })
    shape_census[shape] += 1

# the 81-block's own shape:
the81 = [r for r in per_row if r["missing_n"] >= 50]
the81_shapes = [(r["model"], r["series"], r["missing_n"],
                 r["blocks"][:3], r["head_block"], r["tail_block"])
                for r in the81]

# the #21 carriers' cross-check (the top consensus number):
t21 = [r for r in per_row if 21 in [n for b in
       ((list(range(b[0], b[1] + 1)) for b in r["blocks"])) for n in b]]
t21_models = sorted({r["model"] + "/" + r["series"] for r in t21})

out = {
    "run": 105,
    "leg": "the hole-consensus's own control census (block-structure)",
    "shape_census": dict(shape_census),
    "rows_hole_n": len(per_row),
    "head_blocked_n": sum(1 for r in per_row if r["head_block"]),
    "tail_blocked_n": sum(1 for r in per_row if r["tail_block"]),
    "the_81_block": the81_shapes,
    "the_21_carriers": t21_models,
    "per_row": per_row,
}
with open(os.path.join(R, "r105-hole-blocks.json"), "w") as f:
    json.dump(out, f, indent=1)

print(f"hole-rows {len(per_row)}; shapes {dict(shape_census)};")
print(f"head-blocked {out['head_blocked_n']}; tail-blocked "
      f"{out['tail_blocked_n']}")
print("the 81-block carriers:")
for t in the81_shapes:
    print("  ", t)
print("#21 carriers:", len(t21_models), t21_models[:10])