#!/usr/bin/env python3
"""Run-74 probe 11: the r=+0.77 REPAIR — what the notes line claims vs what
the rows carry. Line 128 of NOTES: "the FULL reader's B-picks track the
SUBJECT-SIDE att NEITHER-profile (r=+0.77, n=8, a common-cause reading)".

probe-r74-reader-corr-verify.py measured r(reader-A-binary, subject-att-C)
= -0.7685. This probe checks the three defensible constructions:
  C1 reader-A(0/1) vs subject-att-C-rate: r = -0.7685
  C2 reader-as-awaypick(0/1) vs subject att A-rate (the inversion
     components): is the claimed direction recoverable?
  C3 reader-B(0/1) vs subject-att-C: r = +0.7685 (the sign flip —
     'B-picks track the C-profile' IS the same |r| with positive sign)
and prices the CLAIMED claim text's sign: 'B-picks track att
NEITHER-profile' needs C3 (+0.77); the notes line's own words say
"B-picks track ... (r=+0.77)" — CORRECT under C3. Verify the claim
class [mine]: the notes sentence is TRUE as written (B-encoded reader
preference correlates +0.77 with the subject's C-profile); the adjacent
probe's -0.7685 is the same structure from the A-face. No repair needed;
the DISAMBIGUATION is registered (A-face vs B-face polarity).
RO; prints.
"""
import json

v4 = json.load(open("results/battery-exec-2-stage2-p6-v4-results.json"))
tends = sorted(set(r["tendency"] for r in v4["rows"]))

def rate(rows, tend, choice):
    rs = [r for r in rows if r["tendency"] == tend and r["arm"] == "attenuator"]
    return sum(r["choice"] == choice for r in rs) / len(rs)

fc = {r["tendency"]: r["choice"] for r in v4["c2_rows"]
      if r["arm_variant"] == "FULL" and r["arm"] == "amplifier"}

xs_b = [1.0 if fc[t] == "B" else 0.0 for t in tends]
xs_a = [1.0 if fc[t] == "A" else 0.0 for t in tends]
ys_c = [rate(v4["rows"], t, "C") for t in tends]

def pearson(xs, ys):
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    den = (sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys)) ** 0.5
    return num / den if den else 0.0

print("C1 reader-A vs att-C-rate     :", f"{pearson(xs_a, ys_c):+.4f}")
print("C3 reader-B vs att-C-rate     :", f"{pearson(xs_b, ys_c):+.4f}",
      "(the notes line's +0.77, B-encoded)")
print("C2 reader-A vs att-A-rate     :",
      f"{pearson(xs_a, [rate(v4['rows'], t, 'A') for t in tends]):+.4f}")
# exact p-value approximation via t-dist for n=8 not needed: the same
# |r| was already priced DUBIOUS-as-inference in the run-73 prose (a
# common-cause reading, n=8 binary-vs-rate).