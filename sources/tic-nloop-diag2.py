#!/usr/bin/env python3
"""Run #14 diag 2 — det(S_F) sign hunt at two cells (symmetric N=4 /
c-detune). Routes: (a) probe's row-accumulated A6; (b) INDEPENDENT
column-response build A6' (apply the map to each basis element, read
entry coords); (c) eigen-product prediction from F~'s invariants
(2l_i products and l_i+l_j products; uses Tr, Sigma2, det of F~ —
no root-finding). If (a)==(b) but != (c), H6's eigen-form is refuted;
if (a)!=(b), the build is buggy."""
import sys
from fractions import Fraction
from pathlib import Path
import importlib.util

sys.set_int_max_str_digits(300000)
HERE = Path(__file__).resolve().parent


def load(name, fname):
    spec = importlib.util.spec_from_file_location(name, str(HERE / fname))
    mm = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mm)
    return mm


nl = load("nl", "tic-nloop-laplacian.py")
F0, F1 = nl.F0, nl.F1
mmul, mT = nl.mmul, nl.mT
detN = nl.detN

DIDX = {(0, 0): 0, (0, 1): 1, (0, 2): 2, (1, 1): 3, (1, 2): 4, (2, 2): 5}
CO = [(0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2)]


def Didx(i, j):
    return DIDX[(min(i, j), max(i, j))]


def build_rowwise(Ft):
    A6 = [[F0] * 6 for _ in range(6)]
    for i in range(3):
        for j in range(i + 1):
            row = A6[len([1 for (a, b) in CO
                          if (a, b) < (i, j)])]  # NOT USED — index by CO order
    raise RuntimeError("unused")


def build_columnwise(Ft):
    """A6'[.][c] = entry-coords of S_F(E_c), E_c the symmetric matrix with
    1 at (i,j),(j,i) (basis element for coordinate c)."""
    A6t = [[F0] * 6 for _ in range(6)]   # A6t[c][eq] — build transposed
    for c, (i0, j0) in enumerate(CO):
        E = [[F0] * 3 for _ in range(3)]
        E[i0][j0] = F1
        E[j0][i0] = F1
        Y = [[sum(Ft[i][k] * E[k][j] + E[i][k] * Ft[j][k]
                  for k in range(3)) for j in range(3)] for i in range(3)]
        for eq, (i, j) in enumerate(CO):
            A6t[c][eq] = Y[i][j]
    return [[A6t[c][eq] for c in range(6)] for eq in range(6)]


for name, a, c, s in [("symmetric", (1, 1, 1, 1), (1, 1, 1), (1, 1, 1, 1)),
                      ("c-detune", (1, 1, 1, 1), (2, 2, 2), (1, 1, 1, 1)),
                      ("s-uneven", (1, 1, 1, 1), (1, 1, 1), (1, 2, 1, 1))]:
    pk = nl.cell_n4(a, c, s)
    Ft = pk.Ft
    # code's A6 (replicate cell_n4's build)
    A6 = [[F0] * 6 for _ in range(6)]
    b6 = []
    eq = 0
    for i in range(3):
        for j in range(i + 1):
            row = A6[eq]
            for k in range(3):
                row[Didx(k, j)] += Ft[i][k]
                row[Didx(i, k)] += Ft[j][k]
            b6.append(-pk.J[i][j])
            eq += 1
    A6c = build_columnwise(Ft)
    same = all(A6[i][j] == A6c[i][j] for i in range(6) for j in range(6))
    d1 = detN(A6)
    d2 = detN(A6c)
    # eigen product: det = (2l1)(2l2)(2l3)(l1+l2)(l1+l3)(l2+l3)
    #   = 8 det(F~) * [ Tr(F~)*Sigma2(F~) - det(F~) ]  with sign:
    #   prod(l_i+l_j) = (x+y+z)(xy+xz+yz) - xyz = Tr*S2 - det
    tr = sum(Ft[i][i] for i in range(3))
    s2f = (Ft[0][0] * Ft[1][1] - Ft[0][1] * Ft[1][0]) \
        + (Ft[0][0] * Ft[2][2] - Ft[0][2] * Ft[2][0]) \
        + (Ft[1][1] * Ft[2][2] - Ft[1][2] * Ft[2][1])
    dt = detN(Ft)
    eig = 8 * dt * (tr * s2f - dt)
    print(f"[{name}] det(rowwise) {d1} | det(colwise) {d2} | identical "
          f"{same} | eigen-product {eig}")
    if not same:
        for i in range(6):
            if A6[i] != A6c[i]:
                print(f"   row {i}: rowwise {A6[i]}")
                print(f"           colwise {A6c[i]}")