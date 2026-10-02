#!/usr/bin/env python3
"""Run #11 diag3: stage-by-stage symbolic-vs-numeric comparison for the
Sylvester/Cramer pipeline, all cells — localize the symbolic mismatch."""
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


def det3p_num(M):
    "det3p's expansion on evaled scalar entries."
    t0 = M[0][0] * M[1][1] * M[2][2]
    t1 = M[0][0] * M[1][2] * M[2][1]
    t2 = M[0][1] * M[1][0] * M[2][2]
    t3 = M[0][1] * M[1][2] * M[2][0]
    t4 = M[0][2] * M[1][0] * M[2][1]
    t5 = M[0][2] * M[1][1] * M[2][0]
    return t0 - t1 - t2 - t3 + t4 + t5


def evrow(row):
    return [ev(x) if isinstance(x, dict) else x for x in row]


def eveval(M):
    return [evrow(row) if isinstance(row, list) else ev(row)
            for row in M]

for cell in m.CELLS:
    a1, a2, a3 = cell["a"]
    c2, c3 = cell["c"]
    s1, s2, s3 = cell["s"]
    vals = (Fraction(a1), Fraction(a2), Fraction(a3), Fraction(c2),
            Fraction(c3), Fraction(s1) ** 2, Fraction(s2) ** 2,
            Fraction(s3) ** 2)
    cd = m.cell_data(a1, a2, a3, c2, c3, s1, s2, s3)

    def ev(P):
        return m.p_eval(P, vals)

    def evm(M):
        if isinstance(M, dict):
            return ev(M)
        return [[ev(x) if isinstance(x, dict) else x for x in row]
                for row in M]

    S_s, S_n = evm(sym["S"]), m.sylvester_S(cd)
    b_s, b_n = evm(sym["b"]), m.sylvester_b(cd)
    tag = cell["name"]
    if tag != "(1,2,4)":
        continue
    print("S_s shapes:", [[type(x).__name__ for x in r] for r in S_s],
          [[str(x) if not isinstance(x, list) else "LIST!" for x in r]
           for r in S_s])
    print("b_s shapes:", [type(x).__name__ for x in b_s],
          [str(x) if not isinstance(x, list) else "LIST!" for x in b_s])
    print("sym['b'] shapes:",
          [[type(x).__name__ for x in row] for row in
           (sym["b"] if isinstance(sym["b"][0], list) else sym["b"])]
          if isinstance(sym["b"], list) else "not a list")
    print("sym['S'] shapes:",
          [[type(row[x]).__name__ for x in range(len(row))]
           for row in sym["S"]])
    issues = []
    if S_s != S_n:
        issues.append(f"S_mismatch {S_s} vs {S_n}")
    if b_s != b_n:
        issues.append(f"b_mismatch {b_s} vs {b_n}")
    for col in range(3):
        # evaluate symbolically-built S/b at the cell, then compare
        # det3p's expansion (on evaled entries) vs plain numeric det3
        Mc_ev = [row[:] for row in S_s]
        Mc_n = [row[:] for row in S_n]
        for r in range(3):
            Mc_ev[r][col] = b_s[r]
            Mc_n[r][col] = b_n[r]
        Mc_num = eveval(Mc_ev)
        a = det3p_num(Mc_num)
        b_ = m.det3(Mc_num)
        c_ = m.det3(Mc_n)
        if a != b_ or b_ != c_:
            issues.append(f"col{col}: det3p(evsym) {a} vs det3(evsym) {b_} "
                          f"vs det3(num) {c_}")
    if issues:
        print(f"[{tag}] ISSUES:")
        for x in issues:
            print("   ", x)
    else:
        print(f"[{tag}] all stages consistent")