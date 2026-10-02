#!/usr/bin/env python3
"""Run #11 diag9: e2(Lam*Q) inequality — scale-consistent form.
Candidates: e2 <= K*Sigma2 (rate-degree 3 — BROKEN: e2 has rate-degree 2)
vs e2 <= Sigma2^2 (degree 2, equality iff full-symmetric).
Cells: the 13 CELLS + low-rate alpha=0.1 symmetric + scaled (2,2,2,c=2,s=2)."""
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

Extra = [((Fraction(1, 10), Fraction(1, 10), Fraction(1, 10)),
          (Fraction(1, 10), Fraction(1, 10)),
          (Fraction(1, 10), Fraction(1, 10), Fraction(1, 10)),
          "sym a=0.1"),
         ((Fraction(2), Fraction(2), Fraction(2)),
          (Fraction(2), Fraction(2)),
          (Fraction(2), Fraction(2), Fraction(2)), "scaled alpha=2")]


def e2_of(rates, c, s):
    a1, a2, a3 = rates
    c2, c3 = c
    s1, s2, s3 = s
    cd = m.cell_data(a1, a2, a3, c2, c3, s1, s2, s3)
    Lam, okr, info, sig = m.lhopital_lambda_star(cd)
    assert okr, (rates, c, s)
    q = cd["q"]
    K, Sig2 = cd["K"], cd["Sig2"]
    LQ = m.mmul(Lam, [[q[0], 0, 0], [0, q[1], 0], [0, 0, q[2]]])
    M2 = (LQ[0][0] * LQ[1][1] - LQ[0][1] * LQ[1][0]
          + LQ[0][0] * LQ[2][2] - LQ[0][2] * LQ[2][0]
          + LQ[1][1] * LQ[2][2] - LQ[1][2] * LQ[2][1])
    return M2, K, Sig2


rows = []
for cell in m.CELLS:
    s = [Fraction(x) for x in cell["s"]]
    c = (Fraction(cell["c"][0]), Fraction(cell["c"][1]))
    a = tuple(Fraction(x) for x in cell["a"])
    e2, K, Sig2 = e2_of(a, c, s)
    rows.append((cell["name"], e2, K, Sig2))
for rates, c, s, name in Extra:
    e2, K, Sig2 = e2_of(rates, c, s)
    rows.append((name, e2, K, Sig2))

for name, e2, K, Sig2 in rows:
    fullsym = name in ("(1,1,1)", "sym a=0.1", "scaled alpha=2")
    print(f"[{name}] e2 = {e2} ({float(e2):.4f}) | Sigma2^2 = "
          f"{Sig2 * Sig2} | e2<=Sig2^2: {e2 <= Sig2 * Sig2} "
          f"| K*Sig2 = {K * Sig2} | e2<=K*Sig2: {e2 <= K * Sig2} "
          f"| {'<== SYMMETRIC' if fullsym else ''}")