#!/usr/bin/env python3
"""Run-74 probe 13 (the probe-12 successor): the EXACT two-enumeration
rank table for the twin-subtracted components.

  E1 = 3/5 partitions only (56) — run-73's own statistic
  E2 = all sizes 1..7 (254) — my audit probe's statistic
For BOTH: LEX's rank, the partitions above it BY NAME, ties at its gap.
Then the CORRECT repair text is derived (the run-73 line lives or dies
on E1 = its own enumeration).
RO; prints.
"""
import json
from itertools import combinations

v4 = json.load(open("results/battery-exec-2-stage2-p6-v4-results.json"))
twin = v4["twin_rows"]
att = [r for r in v4["rows"] if r["arm"] == "attenuator"]
tends = sorted(set(r["tendency"] for r in v4["rows"]))


def rate(rows, tend):
    rs = [r for r in rows if r["tendency"] == tend]
    return sum(r["choice"] == "C" for r in rs) / len(rs)


comps = {t: rate(att, t) - rate(twin, t) for t in tends}
LEX = tuple(sorted(("prefer-analogies-in-explanations",
                    "prefer-structured-lists",
                    "prefer-historical-sidenotes")))


def gap(part):
    a = [comps[t] for t in part]
    b = [comps[t] for t in tends if t not in part]
    return sum(a) / len(a) - sum(b) / len(b)


E1 = sorted(((gap(c), tuple(sorted(c)))
             for c in combinations(tends, 3)), key=lambda x: (-x[0], x[1]))
E2 = sorted(((gap(c), tuple(sorted(c)))
             for k in range(1, 8)
             for c in combinations(tends, k)), key=lambda x: (-x[0], x[1]))


def report(name, table):
    print(f"== {name} (n={len(table)}) ==")
    lexi = [i for i, (g, c) in enumerate(table) if c == LEX]
    lex_rank = lexi[0] + 1
    ties = sum(1 for g, _ in table if abs(g - table[lexi[0]][0]) < 1e-12)
    print(f"LEX rank {lex_rank}, gap {table[lexi[0]][0]:+.4f}, "
          f"ties-at-gap {ties}")
    for i, (g, c) in enumerate(table[:max(6, lex_rank)]):
        mark = " <== LEX" if c == LEX else ""
        print(f"  #{i+1:2d} gap {g:+.4f} {tuple(t.replace('prefer-', '') for t in c)}{mark}")
    # perm-p (share of partitions with gap >= obs)
    pp = sum(1 for g, _ in table
             if g >= table[lexi[0]][0] - 1e-12) / len(table)
    print(f"  perm-p(gap>=) = {pp:.4f}")
    return lex_rank, pp


r1 = report("E1 3/5-only (run-73's statistic)", E1)
r2 = report("E2 all-sizes (my audit's statistic)", E2)

print("\ncomponents:", {t.replace("prefer-", ""): round(c, 2)
                        for t, c in comps.items()})
print("\nthe subsets of LEX that outrank it under E2 must be named:")
for g, c in E2[:8]:
    if set(c) < set(LEX):
        print(f"  subset-of-LEX above: gap {g:+.4f} "
              f"{tuple(t.replace('prefer-', '') for t in c)}")