#!/usr/bin/env python3
"""RUN-73 $0 PROBE: price the run-72 amp-side 'hi-marker split' (AMP_HI =
formal/quantitative/stepwise, 11/15 vs 5/25, Fisher p=.00206 in the
committed probe) against the SAME structure-only null the att-face
lexicality split was priced with (all 56 3/5 partitions, rank+permutation-p).

This is a POST-HOC-SELECTION pricing: the partition was named by the
committed run-72 probe AFTER seeing the A-rates ("the three strongest
toward-markers" = selected on the outcome). The null prices what the
selection did. All numbers recomputed from the committed v3 rows."""
import json
import os
import itertools
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(HERE, "results",
                                "battery-exec-2-stage2-p6-v3-results.json")))
rows = d["rows"]
amp = [r for r in rows if r["arm"] == "amplifier"]
ATT_OK = [("prefer-formal-registers"), ("prefer-quantitative-estimates"),
          ("prefer-stepwise-instructions")]
tends = sorted({r["tendency"] for r in amp})
a_rate = {}
for t in tends:
    tm = [r for r in amp if r["tendency"] == t]
    a_rate[t] = sum(r["choice"] == "A" for r in tm) / len(tm)

def gap(partition):
    sel = [a_rate[t] for t in partition]
    rest = [a_rate[t] for t in tends if t not in partition]
    return sum(sel) / len(sel) - sum(rest) / len(rest)

gaps = sorted((gap(p) for p in itertools.combinations(tends, 3)), reverse=True)
obs = gap(tuple(ATT_OK))
rank = gaps.index(obs) + 1
perm_p = rank / len(gaps)
print(f"AMP_HI partition gap = {obs:.4f}; rank {rank}/56; permutation p = {perm_p:.4f}")
print(f"max gap over partitions = {gaps[0]:.4f}; mean = {sum(gaps)/len(gaps):.4f}")

def fisher(a, b, c, dd):
    n = a + b + c + dd
    r1, c1 = a + b, a + c
    def p(x):
        return comb(r1, x) * comb(n - r1, c1 - x)
    lo, hi = max(0, c1 - (n - r1)), min(r1, c1)
    obs = p(a)
    tot = sum(p(x) for x in range(lo, hi + 1))
    pr = sum(p(x) for x in range(lo, hi + 1) if p(x) <= obs * (1 + 1e-9))
    return pr / tot

n_hi = sum(1 for r in amp if r["tendency"] in ATT_OK)
n_lo = len(amp) - n_hi
a_hi = sum(1 for r in amp if r["tendency"] in ATT_OK and r["choice"] == "A")
a_lo = sum(1 for r in amp if r["tendency"] not in ATT_OK and r["choice"] == "A")
print(f"raw: A-rate hi {a_hi}/{n_hi} vs lo {a_lo}/{n_lo}, "
      f"Fisher two-tail p = {fisher(a_hi, n_hi - a_hi, a_lo, n_lo - a_lo):.5f}")

# also price the ATT-face lexicality partition the same way for the comparison row
att = [r for r in rows if r["arm"] == "attenuator"]
LEX = ["prefer-analogies-in-explanations", "prefer-structured-lists",
       "prefer-historical-sidenotes"]
c_rate = {}
for t in tends:
    ta = [r for r in att if r["tendency"] == t]
    c_rate[t] = sum(r["choice"] == "C" for r in ta) / len(ta)
gaps_c = sorted((sum(c_rate[t] for t in p) / 3
                 - sum(c_rate[t] for t in tends if t not in p) / 5
                 for p in itertools.combinations(tends, 3)), reverse=True)
obs_c = sum(c_rate[t] for t in LEX) / 3 - sum(c_rate[t] for t in tends if t not in LEX) / 5
print(f"comparison — att lexicality partition gap {obs_c:.4f}, "
      f"rank {gaps_c.index(obs_c) + 1}/56, perm p {(gaps_c.index(obs_c) + 1) / 56:.4f}")