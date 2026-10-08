#!/usr/bin/env python3
"""Run-74 probe 7 (FINAL form — two mid-run reprices disclosed): the
LEX/SUB twin-subtracted components against PRE-SPECIFIED alternates — is
the B-R71-3 class boundary the FORM/WORDING boundary, or does some rival
structure (the away-transforms' NEGATION/RESTRICTION wording, the
length-shrink, the question's own twin-prior) carry it?

[REPRICE HISTORY run-74, both caught pre-registration] Draft 1 priced
all alternates under an ALL-SIZES enumeration (partitions of every size
1..7 = 254) and reported "LEX rank 5/56" — TWO instrument defects in one
number: (a) wrong denominator (254 partitions, not 56), (b) wrong
STATISTIC class (LEX's registered statistic is the 3/5-partition gap;
subsets and supersets of LEX are DIFFERENT STATISTICS, not competitors
of it). Draft 2 fixed only the denominator and still crashed (a
5-member alternate cannot live in a 3/5 table). The FINAL form prices
every named partition in its OWN size class — the enumeration that
matches each partition's shape:
  A1 = LEX 3/5 (registered B-R71-3, run-72)  — class C(8,3)=56
  A2 = restriction-class 5/3 (complement shape) — C(8,5)=56
  A3 = length-shrink 1/7                     — C(8,1)=8
  A4 = twin-prior-half 4/4 (question-side)   — C(8,4)=70
Per-class rank + perm-p, each against ITS OWN size-class null. LEX's
registered headline (rank 1/56, p .0179 by strict-up / .0357 by
gap>=-ties) stands UNCHANGED — the run-73 line lives as written.
RO; prints + writes probe-r74-partition-audit.json (v3).
"""
import json
from itertools import combinations

v4 = json.load(open("results/battery-exec-2-stage2-p6-v4-results.json"))
twin = v4["twin_rows"]
att = [r for r in v4["rows"] if r["arm"] == "attenuator"]
tends = sorted(set(r["tendency"] for r in v4["rows"]))


def c_rate(rows, tend):
    rs = [r for r in rows if r["tendency"] == tend]
    return sum(r["choice"] == "C" for r in rs) / len(rs)


comps = {t: c_rate(att, t) - c_rate(twin, t) for t in tends}
LEX = ("prefer-analogies-in-explanations", "prefer-structured-lists",
       "prefer-historical-sidenotes")
A2 = ("prefer-structured-lists", "prefer-analogies-in-explanations",
      "prefer-stepwise-instructions", "prefer-historical-sidenotes",
      "prefer-quantitative-estimates")
A3 = ("prefer-concise-definitions",)
A4 = ("prefer-formal-registers", "prefer-casual-registers",
      "prefer-historical-sidenotes", "prefer-structured-lists")


def gap(part):
    a = [comps[t] for t in part]
    b = [comps[t] for t in tends if t not in part]
    return sum(a) / len(a) - sum(b) / len(b)


table = {}
for name, part, size in (("A1-LEX", LEX, 3), ("A2-restriction", A2, 5),
                         ("A3-lenshrink", A3, 1), ("A4-twin<half", A4, 4)):
    parts = sorted(((gap(c), tuple(sorted(c)))
                    for c in combinations(sorted(tends), size)),
                   key=lambda x: (-x[0], x[1]))
    key = tuple(sorted(part))
    rk = next(i for i, (g, c) in enumerate(parts) if c == key) + 1
    g = gap(part)
    pp = sum(1 for gg, _ in parts if gg >= g - 1e-12) / len(parts)
    ties = sum(1 for gg, _ in parts if abs(gg - g) < 1e-12)
    table[name] = {"size_class": f"{size}/{8 - size}",
                   "n_partitions_in_class": len(parts),
                   "gap": round(g, 4), "rank": rk,
                   "perm_p": round(pp, 4), "ties_at_gap": ties}
    print(f"{name:16s} ({size}/{8-size}): gap {g:+.4f} rank {rk}/"
          f"{len(parts)} perm-p {pp:.4f} ties {ties}")

out = {"run_id": "probe-r74-partition-audit",
       "version": "v3-final (two mid-run reprices disclosed in docstring)",
       "components": {t: round(c, 3) for t, c in comps.items()},
       "named_partitions": table,
       "note": "each alternate priced in its OWN size class (the "
               "enumeration matches the partition's shape); LEX's "
               "registered statistic = the 3/5 class (C(8,3)=56, the "
               "run-72/73 row unchanged); the all-sizes enumeration was "
               "an instrument error, retracted run-74 (the draft-1 "
               "'rank 5/56' number is VOID — wrong denominator, wrong "
               "statistic class)"}
with open("probe-r74-partition-audit.json", "w") as fh:
    json.dump(out, fh, indent=2)
print("components:", out["components"])
print("WROTE probe-r74-partition-audit.json (v3)")