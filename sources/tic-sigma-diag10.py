#!/usr/bin/env python3
"""Run #11 diag10: e2(Lam*Q) c-variation at (1,1,1), s=1 — is e2
maximized at c = a (=1)? Cells c2=c3=c in {0.25,0.5,0.75,1,1.5,2,3,4};
plus s-variation at c=1 (s2 in {0.5,1.5,2,3})."""
import importlib.util
from fractions import Fraction
from pathlib import Path
import sys

sys.set_int_max_str_digits(300000)
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("m", str(HERE /
                                                      "tic-sigma-law.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


def e2_of(a1, a2, a3, c2, c3, s1, s2, s3):
    cd = m.cell_data(a1, a2, a3, c2, c3, s1, s2, s3)
    Lam, okr, info, sig = m.lhopital_lambda_star(cd)
    assert okr
    q = cd["q"]
    LQ = m.mmul(Lam, [[q[0], 0, 0], [0, q[1], 0], [0, 0, q[2]]])
    M2 = (LQ[0][0] * LQ[1][1] - LQ[0][1] * LQ[1][0]
          + LQ[0][0] * LQ[2][2] - LQ[0][2] * LQ[2][0]
          + LQ[1][1] * LQ[2][2] - LQ[1][2] * LQ[2][1])
    return M2, sig


print("c-variation (1,1,1), c2=c3=c:")
for c in (Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(1),
          Fraction(3, 2), Fraction(2), Fraction(3), Fraction(4)):
    e2, sig = e2_of(1, 1, 1, c, c, 1, 1, 1)
    print(f"  c = {c}: e2 = {e2} ({float(e2):.6f})  [c=a marker: "
          f"{'<<<' if c == 1 else ''}]  sigma* = {sig}")
print("s-variation (1,1,1,c=1): s2 =")
for s2 in (Fraction(1, 2), Fraction(3, 2), Fraction(2), Fraction(3)):
    e2, sig = e2_of(1, 1, 1, 1, 1, 1, s2, 1)
    print(f"  s2 = {s2}: e2 = {e2} ({float(e2):.6f})  sigma* = {sig}")