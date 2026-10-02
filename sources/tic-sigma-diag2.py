#!/usr/bin/env python3
"""Run #11 diag2: localize the symbolic-vs-numeric discrepancy at
(1,2,4) (a1 != a3): compare H, Ht, J, NumD, M, BW, T1num, den, sigma
piece by piece."""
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


def pe(M, vals):
    "evaluate a dict-poly matrix"
    if isinstance(M, dict):
        return m.p_eval(M, vals)
    return [[pe(x, vals) if isinstance(x, dict) else x for x in row]
            for row in M]


def show(name, symv, numv):
    print(f"{name}: sym {symv} | num {numv} | "
          f"{'MATCH' if symv == numv else 'DIFF'}")


a1, a2, a3, c2, c3 = 1, 2, 4, 1, 1
vals = (Fraction(a1), Fraction(a2), Fraction(a3), Fraction(c2),
        Fraction(c3), Fraction(1), Fraction(1), Fraction(1))
sym = m.build_symbolic()

cd = m.cell_data(a1, a2, a3, c2, c3, 1, 1, 1)
for key, lbl in (("H", "H"), ("Ht", "H~"), ("J", "J"), ("G", "G")):
    s = pe(sym[key], vals)
    n = cd[key]
    for i in range(2):
        for j in range(2):
            show(f"{lbl}[{i}][{j}]", s[i][j], n[i][j])
show("dG", m.p_eval(sym["dG"], vals), cd["dG"])

# NumD
sd = [m.p_eval(x, vals) for x in sym["NumD"]]
S = sylvester_S_sym = pe(sym["S"], vals)
b = b_sym = pe(sym["b"], vals)
Dc, detS_num_route = m.cramer3(m.sylvester_S(cd), m.sylvester_b(cd))
show("NumD0", sd[0], Dc[0] * detS_num_route)
show("NumD1", sd[1], Dc[1] * detS_num_route)
show("NumD2", sd[2], Dc[2] * detS_num_route)
detS_sym = m.p_eval(sym["detS"], vals)
show("detS", detS_sym, detS_num_route)

# M (numerator of SigW^-1) and its denominator
M_sym = pe(sym["M"], vals)
den_sym = m.p_eval(sym["den"], vals)
show("den", den_sym, detS_num_route * cd["dG"] ** 2)
Lam, _, _, _ = m.lhopital_lambda_star(cd)
B = cd["B"]
SigW = m.mmul(m.mmul(m.mT(B), Lam), B)
SigWi = m.inv2(SigW)
show("M00", M_sym[0][0], SigWi[0][0] * den_sym)
show("M01", M_sym[0][1], SigWi[0][1] * den_sym)
show("M11", M_sym[1][1], SigWi[1][1] * den_sym)

# BW and T1
BW_sym = pe(sym["BW"], vals)
for i in range(2):
    for k in range(2):
        show(f"BW[{i}][{k}]", BW_sym[i][k], cd["BW"][i][k])
T1num_sym = m.p_eval(sym["T1num"], vals)
T1num_num = sum(cd["BW"][i][k] * SigWi[k][i] for i in range(2)
                for k in range(2)) * den_sym
show("T1num", T1num_sym, T1num_num)

# sigma law
sig_sym = m.p_eval(sym["sigma_num"], vals) / den_sym
sig_num = m.cell_data and sum(cd["BW"][i][k] * SigWi[k][i] for i in
                              range(2) for k in range(2)) - cd["K"]
show("sigma", sig_sym, sig_num)