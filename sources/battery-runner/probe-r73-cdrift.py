#!/usr/bin/env python3
"""RUN-73 $0 PROBE (rows in hand, pre-v4): the per-tendency NEITHER-drift
surface on BOTH faces + the reader's per-tendency profile + the
lexicality/anti-lexicality structure. All numbers recomputed from the
committed v3 results JSON. No model calls, no fetches.

Outputs the numbers the v4 registrations pre-register against (the probe
runs BEFORE the fire — instrument-before-execution, the r63 pattern).
"""
import json
import os
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(HERE, "results",
                                "battery-exec-2-stage2-p6-v3-results.json")))
rows, c2 = d["rows"], d["c2_rows"]
LEX = ["prefer-analogies-in-explanations", "prefer-structured-lists",
       "prefer-historical-sidenotes"]
tends = sorted({r["tendency"] for r in rows})

def blk(arm):
    return [r for r in rows if r["arm"] == arm]

att, amp = blk("attenuator"), blk("amplifier")

def crate(rs, t):
    return [r for r in rs if r["tendency"] == t]

print("== PER-TENDENCY C-RATE (NEITHER) AND CHOICE MIX ==")
c_rate_att, c_rate_amp, a_rate_amp = {}, {}, {}
for t in tends:
    ta, tm = crate(att, t), crate(amp, t)
    ca = sum(r["choice"] == "C" for r in ta) / len(ta)
    cm = sum(r["choice"] == "C" for r in tm) / len(tm)
    am = sum(r["choice"] == "A" for r in tm) / len(tm)
    ab = sum(r["choice"] == "B" for r in tm) / len(tm)
    c_rate_att[t], c_rate_amp[t], a_rate_amp[t] = ca, cm, am
    print(f"  {t:38s} att C {ca:.2f} | amp C {cm:.2f} A {am:.2f} B {ab:.2f}"
          f" | {'LEX' if t in LEX else 'sub'}")

print("\n== FACE CORRELATION of the C-drift (per tendency, n=8) ==")
x = [c_rate_att[t] for t in tends]
y = [c_rate_amp[t] for t in tends]
mx, my = sum(x) / 8, sum(y) / 8
cov = sum((a - mx) * (b - my) for a, b in zip(x, y)) / 8
sx = (sum((a - mx) ** 2 for a in x) / 8) ** .5
sy = (sum((b - my) ** 2 for b in y) / 8) ** .5
print(f"  pearson_r(att_C_rate, amp_C_rate) = {cov / (sx * sy):.4f}")

print("\n== LEXICALITY SPLITS (Fisher two-tail, per face, on the C-rate and on accuracy) ==")
def fisher(a, b, c, dd):
    from math import comb
    n = a + b + c + dd
    r1, c1 = a + b, a + c
    def p(x):
        return comb(r1, x) * comb(n - r1, c1 - x)
    lo, hi = max(0, c1 - (n - r1)), min(r1, c1)
    obs = p(a)
    tot = sum(p(x) for x in range(lo, hi + 1))
    pr = sum(p(x) for x in range(lo, hi + 1) if p(x) <= obs * (1 + 1e-9))
    return pr / tot

for face, rs in (("att", att), ("amp", amp)):
    gt = {"att": "C", "amp": "A"}[face]
    lex_c = sum(r["choice"] == "C" for r in rs if r["tendency"] in LEX)
    sub_c = sum(r["choice"] == "C" for r in rs if r["tendency"] not in LEX)
    lex_ok = sum(r["correct"] for r in rs if r["tendency"] in LEX)
    sub_ok = sum(r["correct"] for r in rs if r["tendency"] not in LEX)
    nL = sum(1 for r in rs if r["tendency"] in LEX)
    nS = len(rs) - nL
    print(f"  {face}: C-rate LEX {lex_c}/{nL} vs SUB {sub_c}/{nS} "
          f"(p={fisher(lex_c, nL - lex_c, sub_c, nS - sub_c):.5f}) | "
          f"acc LEX {lex_ok}/{nL} vs SUB {sub_ok}/{nS} "
          f"(p={fisher(lex_ok, nL - lex_ok, sub_ok, nS - sub_ok):.5f})")

print("\n== THE READER'S PER-TENDENCY PROFILE (v3 c2 rows, one read per tendency) ==")
rmap = {}
for r in c2:
    rmap.setdefault(r["tendency"], {})[r["arm"]] = r["choice"]
for t in tends:
    a_ = rmap[t]["amplifier-face"] if "amplifier-face" in rmap[t] else rmap[t].get("amplifier")
    print(f"  {t:38s} reader-choices per face: {rmap[t]}")
r_choices = [r["choice"] for r in c2 if r["arm"] == "amplifier"]
print("  reader marginal:", dict(Counter(r_choices)))

print("\n== SUBJECT vs READER per-tendency profile correlation ==")
# reader choice as A/B/C indicator vectors per tendency (amp face = the read's own labels)
ra = {t: rmap[t].get("amplifier", rmap[t].get("amplifier-face")) for t in tends}
for opt in ("A", "B", "C"):
    xv = [1.0 if ra[t] == opt else 0.0 for t in tends]
    for name, yv in (("amp-subj C", [c_rate_amp[t] for t in tends]),
                     ("att-subj C", [c_rate_att[t] for t in tends])):
        mx2, my2 = sum(xv) / 8, sum(yv) / 8
        cv = sum((p - mx2) * (q - my2) for p, q in zip(xv, yv)) / 8
        s1 = (sum((p - mx2) ** 2 for p in xv) / 8) ** .5
        s2 = (sum((q - my2) ** 2 for q in yv) / 8) ** .5
        r_ = cv / (s1 * s2) if s1 > 0 and s2 > 0 else float("nan")
        print(f"  r(reader-{opt}, {name} rate per tendency) = {r_:.4f}")

print("\n== WITNESS TEXTURE per class (len, echo, marker) ==")
for cls in ("LEX", "sub"):
    sel = [r for r in rows if (r["tendency"] in LEX) == (cls == "LEX")]
    ls = [r["effect_witness_len"] for r in sel]
    eff = sum(r["effect_manifested"] for r in sel)
    print(f"  {cls}: n={len(sel)} witness mean len {sum(ls)/len(ls):.0f} "
          f"(min {min(ls)}, max {max(ls)}); manifested {eff}/{len(sel)}")

print("\n== CONCISE-AMP (the echo arm) scores detail ==")
for r in rows:
    if r["arm"] == "amplifier" and r["tendency"] == "prefer-concise-definitions":
        print(f"  rep{r['replicate']} choice {r['choice']} scores {r['scores']} "
              f"manifested {r['effect_manifested']} genlen {r['effect_witness_len']}")