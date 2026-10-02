#!/usr/bin/env python3
"""Reconciliation diag: exact-Fraction S vs float stationary_kron S at the
SAME gains, for (1,3,9) and (1,1,1) slices. Whichever side errs, this
localizes it. Also checks Lambda = S^-1 on both sides."""
import sys
from fractions import Fraction
import importlib.util
from pathlib import Path

import numpy as np

sys.set_int_max_str_digits(300000)

HERE = Path(__file__).resolve().parent
SRC = HERE.parent / "sources"


def load(name, fname):
    spec = importlib.util.spec_from_file_location(name, str(SRC / fname))
    assert spec is not None and spec.loader is not None
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


p1 = load("p1", "tic-critlimit-exact.py")
cb = load("cb", "tic-critlimit-cell39.py")


F0_ = Fraction(0)


def solve_lyapunov6(Amat):
    """Reference exact Lyapunov solve (independent of cell39's 2x2 route)."""
    a1 = -Amat[0][0]
    a2 = -Amat[1][1]
    a3 = -Amat[2][2]
    c4 = Amat[0][2]
    M = [[F0_] * 6 for _ in range(6)]
    M[0] = [2 * a1, F0_, -2 * c4, F0_, F0_, F0_]
    M[1] = [-F1_, a1 + a2, F0_, F0_, -c4, F0_]
    M[2] = [F0_, -F1_, a1 + a3, F0_, F0_, -c4]
    M[3] = [F0_, -F1_, F0_, a2, F0_, F0_]
    M[4] = [F0_, F0_, -F1_, -F1_, a2 + a3, F0_]
    M[5] = [F0_, F0_, F0_, F0_, -F1_, a3]
    b = [F1_, F0_, F0_, F1_ / 2, F0_, F1_ / 2]
    x = solve6_local(M, b)
    return [[x[0], x[1], x[2]], [x[1], x[3], x[4]], [x[2], x[4], x[5]]]


def solve6_local(M, b):
    """Exact Gaussian elimination (nonsingular 6x6)."""
    A6 = [row[:] + [b[i]] for i, row in enumerate(M)]
    for col in range(6):
        piv = next(r for r in range(col, 6) if A6[r][col] != 0)
        A6[col], A6[piv] = A6[piv], A6[col]
        pv = A6[col][col]
        A6[col] = [x / pv for x in A6[col]]
        for r in range(6):
            if r != col and A6[r][col] != 0:
                fac = A6[r][col]
                A6[r] = [x - fac * y for x, y in zip(A6[r], A6[col])]
    return [A6[i][6] for i in range(6)]


F1_ = Fraction(1)


def compare(name, rates, c2f, c3f, g_float):
    a1, a2, a3 = [Fraction(x) for x in rates]
    c2, c3 = Fraction(c2f), Fraction(c3f)
    g = Fraction(g_float).limit_denominator(10 ** 12)
    Amat = [[-a1, F0_, g], [c2, -a2, F0_], [F0_, c3, -a3]]
    Sx = solve_lyapunov6(Amat)
    Sxf = np.array([[float(x) for x in row] for row in Sx])
    Afl = p1.A_loop(float(a1), float(a2), float(a3),
                    float(c2), float(c3), float(g))
    Sfl, lyap = p1.cell_S(Afl, [1.0, 1.0, 1.0])
    dS = np.max(np.abs(Sxf - Sfl)) / max(1.0, float(np.max(np.abs(Sfl))))
    Lamx = np.linalg.inv(Sxf)
    Lamfl = np.linalg.inv(Sfl)
    dL = np.max(np.abs(Lamx - Lamfl)) / max(1.0, float(np.max(np.abs(Lamfl))))
    print(f"{name} g={float(g):.10f}: rel|S_exact - S_float| = {dS:.2e} | "
          f"rel|Lam_exact - Lam_float| = {dL:.2e} | lyap {lyap:.1e}")
    print(f"   S_exact  diag {[float(Sx[i][i]) for i in range(3)]}")
    print(f"   S_float  diag {[float(Sfl[i, i]) for i in range(3)]}")
    print(f"   Lam_exact[0] {[float(x) for x in Lamx[0]]}")
    print(f"   Lam_float[0] {[float(x) for x in Lamfl[0]]}")
    return dS, dL


d1 = compare("(1,3,9) slack~0.0081", (1, 3, 9), 1.0, 1.0,
             27 * (1 - 1e-3) ** 3)
d2 = compare("(1,3,9) slack~0.081", (1, 3, 9), 1.0, 1.0,
             27 * (1 - 1e-2) ** 3)
d3 = compare("(1,1,1) slack~0.003", (1, 1, 1), 1.0, 1.0,
             1 * (1 - 1e-3) ** 3)
d4 = compare("(1,2,4) slack~0.007", (1, 2, 4), 1.0, 1.0,
             8 * (1 - 1e-3) ** 3)
worst = max(max(d1), max(d2), max(d3), max(d4))
print(f"\nWORST rel dev anywhere: {worst:.2e} "
      f"{'-> EXACT SOLVE WRONG (or convention)' if worst > 1e-6 else '-> SOLVES AGREE'}")