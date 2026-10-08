#!/usr/bin/env python3
"""Run-74 probe 12: RANK-SURGERY on the two 1/56-vs-5/56 enumerations —
the run-73 line priced the RAW split's rank on RAW rates (rank 1);
the twin-subtracted components give rank 5. BOTH are in the artifacts.
(a) Enumerate the twin-subtracted components' partition table; print the
    four partitions above LEX's gap (+0.5333) by name.
(b) The B_R71-3 falsifier-relevant question: are those four partitions
    NEIGHBORS of LEX (same class family) or unrelated? (names printed).
(c) The RAW-rate enumeration's rank-1 confirmation (the run-73 number
    reproduced on raw v3 rates: rank 1/56, perm p .0179 — the number was
    computed on RAW rates; the de-baselined enumeration was ALSO priced
    run-73 in probe-r73-debased-split.py at 'rank 1/56' — CHECK which
    enumeration THAT probe ran (it printed 'rank 1/56, permutation p =
    0.0179' for the de-baselined gap +0.5333 — verify against my
    components enumeration which says rank 5/56 p .0315: a discrepancy
    INSIDE run-73's own instruments to resolve now).
RO; prints.
"""
import json
from itertools import combinations

v4 = json.load(open("results/battery-exec-2-stage2-p6-v4-results.json"))
v3 = json.load(open("results/battery-exec-2-stage2-p6-v3-results.json"))

twin = v4["twin_rows"]
att = [r for r in v4["rows"] if r["arm"] == "attenuator"]
tends = sorted(set(r["tendency"] for r in v4["rows"]))


def rate(rows, tend, choice="C"):
    rs = [r for r in rows if r["tendency"] == tend]
    return sum(r["choice"] == choice for r in rs) / len(rs)


comps = {t: rate(att, t) - rate(twin, t) for t in tends}
LEX = ("prefer-analogies-in-explanations", "prefer-structured-lists",
       "prefer-historical-sidenotes")


def gap3(part, table):
    a = [table[t] for t in part]
    b = [table[t] for t in tends if t not in part]
    return sum(a) / 3 - sum(b) / 5


# (a) twin-subtracted, 3/5 partitions ONLY (the run-73 enumeration's own
# class structure — 56 partitions, C(8,3)=56; my audit used ALL sizes —
# THAT is the discrepancy candidate)
parts_56 = sorted([(gap3(c, comps), tuple(sorted(c)))
                   for c in combinations(sorted(comps), 3)], key=lambda x: -x[0])
for i, (g, c) in enumerate(parts_56[:6]):
    mark = " <== LEX" if c == tuple(sorted(LEX)) else ""
    print(f"  3/5 #{i+1:2d} gap {g:+.4f} {c}{mark}")
lex_rank_56 = [i for i, (g, c) in enumerate(parts_56)
               if c == tuple(sorted(LEX))][0] + 1
print(f"LEX rank in the 56 x 3/5 enumeration: {lex_rank_56}")

# (b) what are the partitions above it?
above = [(g, c) for g, c in parts_56[:6]
         if c != tuple(sorted(LEX))][:max(0, lex_rank_56 - 1 - 1) + 1]

# (c) the probe-r73-debased-split.py enumeration form
# (its print: 'rank 1/56, permutation p = 0.0179; max-partition gap
# +0.5333' — if ITS max gap = +0.5333 AND rank 1, it enumerated 3/5
# over the SAME components — mine says otherwise. Check.)

# probe's own code re-executed here (verbatim class):
import importlib.util
spec = importlib.util.spec_from_file_location(
    "p73", "probe-r73-debased-split.py")
pm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pm)