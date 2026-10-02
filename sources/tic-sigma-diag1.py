#!/usr/bin/env python3
"""Run #11 diag: homogeneity cell (2,2,2,c=2,s=2) Lam* shape + symbolic
fingerprint tail (rerun of section_symbolic only, printing in full)."""
from fractions import Fraction
import importlib.util
import json
from pathlib import Path
import sys

sys.set_int_max_str_digits(300000)
HERE = Path(__file__).resolve().parent

spec = importlib.util.spec_from_file_location(
    "m", str(HERE / "tic-sigma-law.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

cd = m.cell_data(2, 2, 2, 2, 2, 2, 2, 2)
Lam, okr, info, sig = m.lhopital_lambda_star(cd)
print("scaled Lam*:")
for row in Lam:
    print("  ", [str(x) for x in row])
print("ric/ansatz/sym:", info["ric_exact"], info["ansatz"], info["sym"],
      "| sigma* =", sig)

# invariants at the scaled cell
K = cd["K"]
q = cd["q"]
trQL = sum(q[i] * Lam[i][i] for i in range(3))
trDL = q[0] / 2 * Lam[0][0] + q[1] / 2 * Lam[1][1] + q[2] / 2 * Lam[2][2]
print("Tr(Q Lam*) =", trQL, "vs 2K =", 2 * K,
      "| Tr(D Lam*) =", trDL, "vs K =", K)

cd11 = m.cell_data(1, 1, 1, 1, 1, 1, 1, 1)
Lam11, _, _, _ = m.lhopital_lambda_star(cd11)
print("unscaled Lam*(1,1,1):")
for row in Lam11:
    print("  ", [str(x) for x in row])

# symbolic fingerprint tail
sym = m.build_symbolic()
rec = {}
u_poly = {}
for k, v in sym["sigma_num"].items():
    ku = tuple(-e if i >= 5 else e for i, e in enumerate(k))
    u_poly[ku] = u_poly.get(ku, Fraction(0)) + v
weak = all(max(abs(ku[i]) for i in range(5, 8)) <= 1 for ku in u_poly)
strong = all(sum(1 for i in range(5, 8) if ku[i] != 0) <= 1
             for ku in u_poly)
print("fingerprint: weak", weak, "| strong", strong,
      "| u-monomials", len(u_poly))
print("u exponent patterns (c2,c3,u1,u2,u3 part):",
      sorted(set(tuple(ku[i] for i in range(3, 8)) for ku in u_poly)))

vals = (Fraction(1), Fraction(1), Fraction(1), Fraction(2), Fraction(2),
        Fraction(4), Fraction(4), Fraction(4))
print("sigma* scaled cell (symbolic):",
      m.p_eval(sym["sigma_num"], vals) / m.p_eval(sym["den"], vals))