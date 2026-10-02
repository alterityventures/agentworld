#!/usr/bin/env python3
"""Run #11 diag5: (a) generic-matrix symbolic test of det3p vs the
correct expansion; (b) per-cell localization: det3(evaled sym NumD)
vs evaled sym NumD via det3p vs numeric-route NumD."""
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

F0, F1 = Fraction(0), Fraction(1)
V = 9
KEY0 = (0,) * V


def var(i):
    e = [0] * V
    e[i] = 1
    return {tuple(e): F1}


def padd(p, r):
    out = dict(p)
    for k, v in r.items():
        out[k] = out.get(k, F0) + v
        if out[k] == 0:
            del out[k]
    return out


def psub(p, r):
    out = dict(p)
    for k, v in r.items():
        out[k] = out.get(k, F0) - v
        if out[k] == 0:
            del out[k]
    return out


def pmul(p, r):
    out = {}
    for k1, v1 in p.items():
        for k2, v2 in r.items():
            k = tuple(a + b for a, b in zip(k1, k2))
            out[k] = out.get(k, F0) + v1 * v2
    return {k: v for k, v in out.items() if v != 0}


# generic 3x3: entries are disjoint variables 0..8
G = [[var(3 * r + c) for c in range(3)] for r in range(3)]
# on-disk expansion (reparsed EXACTLY from source lines 705-709)
A = pmul(pmul(G[0][0], G[1][1]), G[2][2])
B = pmul(pmul(G[0][0], G[1][2]), G[2][1])
C = pmul(pmul(G[0][1], G[1][0]), G[2][2])
E = pmul(pmul(G[0][0], G[1][2]), G[2][0])   # <- suspect term
F = pmul(pmul(G[0][2], G[1][0]), G[2][1])
ondisk = psub(psub(A, B), psub(C, padd(E, F)))
# the module's det3p itself:
symm = m.build_symbolic  # noqa (keep module alive)
M3 = [[{k2 if False else KEY0: None}] if False else None]  # placeholder
# evaluate module det3p on the generic symbolic matrix:
det3p_generic = m.det3p(G)
# correct expansion:
t0 = A
t1 = B
t2 = C
t3 = pmul(pmul(G[0][1], G[1][2]), G[2][0])
t4 = F
t5 = pmul(pmul(G[0][2], G[1][1]), G[2][0])
correct = psub(psub(psub(psub(padd(t0, t3), t1), t2), t4), t5)
# careful: redo cleanly:
correct2 = {}
for P, sgn in ((t0, 1), (t1, -1), (t2, -1), (t3, 1), (t4, -1), (t5, 1)):
    for k, v in P.items():
        correct2[k] = correct2.get(k, F0) + sgn * v
correct2 = {k: v for k, v in correct2.items() if v != 0}
print("det3p(generic) == ondisk-reconstruction:", det3p_generic == ondisk)
print("det3p(generic) == correct:", det3p_generic == correct2)
diff = psub(det3p_generic, correct2)
print("det3p - correct (monomials):",
      {k: str(v) for k, v in sorted(diff.items())})

# per-cell: compare det3p(ev-sym-NumD) vs det3(ev-sym-NumD) vs numeric
print("\nper-cell NumD localization (1,2,4):")
a1, a2, a3, c2, c3 = 1, 2, 4, 1, 1
vals = (Fraction(a1), Fraction(a2), Fraction(a3), Fraction(c2),
        Fraction(c3), Fraction(1), Fraction(1), Fraction(1))
sym = m.build_symbolic()
cd = m.cell_data(a1, a2, a3, c2, c3, 1, 1, 1)
S_n, b_n = m.sylvester_S(cd), m.sylvester_b(cd)
Dref, detS = m.cramer3(S_n, b_n)
for col in range(3):
    Mc = [row[:] for row in S_n]
    for r in range(3):
        Mc[r][col] = b_n[r]
    num_cramer = Dref[col] * detS
    symND = m.p_eval(sym["NumD"][col], vals)
    print(f"  col{col}: symNumD {symND} | numeric {num_cramer} | "
          f"{'MATCH' if symND == num_cramer else 'DIFF'}")