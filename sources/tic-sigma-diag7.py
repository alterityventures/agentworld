#!/usr/bin/env python3
"""Run #11 diag7: dump symbolic NumD/den/M at (1,1,1) and (1,2,4); compare
against true Cramer numerators; localize the symbolic mismatch stage."""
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

sym = m.build_symbolic()
for (a1, a2, a3), (c2, c3), cellname in (((1, 1, 1), (1, 1), "(1,1,1)"),
                                         ((1, 2, 4), (1, 1), "(1,2,4)")):
    vals = (Fraction(a1), Fraction(a2), Fraction(a3), Fraction(c2),
            Fraction(c3), Fraction(1), Fraction(1), Fraction(1))
    cd = m.cell_data(a1, a2, a3, c2, c3, 1, 1, 1)
    S_n, b_n = m.sylvester_S(cd), m.sylvester_b(cd)
    Dref, detS_ref = m.cramer3(S_n, b_n)
    dG_ref = cd["dG"]

    def ev(P):
        return m.p_eval(P, vals)

    print(f"== {cellname} ==")
    print("S_sym:", [[ev(x) for x in r] for r in sym["S"]], "vs numeric:",
          S_n)
    print("b_sym:", [ev(x) for x in sym["b"]], "vs numeric:", b_n)
    print("detS_sym:", ev(sym["detS"]), "vs", detS_ref)
    print("NumD_sym:", [ev(x) for x in sym["NumD"]])
    print("NumD_ref:", [Dref[i] * detS_ref for i in range(3)])
    print("den_sym:", ev(sym["den"]), "vs", detS_ref * dG_ref ** 2)
    print("M_sym:", [[ev(x) for x in r] for r in sym["M"]])
    B = cd["B"]
    Lam = m.lhopital_lambda_star(cd)[0]
    SigW = m.mmul(m.mmul(m.mT(B), Lam), B)
    SigWi = m.inv2(SigW)
    print("M_ref (SigWi*den):",
          [[SigWi[i][j] * detS_ref * dG_ref ** 2 for j in range(2)]
           for i in range(2)])
    print("BW_sym:", [[ev(x) for x in r] for r in sym["BW"]],
          "vs", cd["BW"])
    print("T1num_sym:", ev(sym["T1num"]),
          "vs ref:", sum(cd["BW"][i][k] * SigWi[k][i] for i in range(2)
                         for k in range(2)) * detS_ref * dG_ref ** 2)
    print("sigma_num_sym:", ev(sym["sigma_num"]))