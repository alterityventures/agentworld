#!/usr/bin/env python3
"""Run #14 diag 1 — hunt the res_ok/sym-False pathology at asymmetric N=4
cells. Sections: (U1) detN unit test vs Leibniz (3x3 x100, 4x4 x50);
(U2) solve_lin unit test on random 6x6; (U3) inv3 unit test on random
NON-symmetric 3x3; (D1) cell (1,1,1,1),(2,2,2),(1,1,1,1) step-by-step:
A, Av==0, F~, A6 build -> solve -> A6x==b6? -> F~D+DFt^T+J==0? -> D sym?
-> Cred D == I? -> Lam sym? -> Riccati residual per-entry.
"""
import sys
import random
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
m = nl.m
F0, F1 = Fraction(0), Fraction(1)

rng = random.Random(20261104)


def rand_frac():
    return Fraction(rng.randint(-9, 9), rng.randint(1, 6))


def leibniz(M):
    n = len(M)
    if n == 3:
        return (M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
                - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
                + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]))
    if n == 4:
        tot = F0
        for j in range(4):
            minor = [[M[r][c] for c in range(4) if c != j]
                     for r in range(1, 4)]
            tot += (F1 if j % 2 == 0 else -F1) * M[0][j] * leibniz(minor)
        return tot
    if n == 2:
        return M[0][0] * M[1][1] - M[0][1] * M[1][0]
    if n == 1:
        return M[0][0]
    raise RuntimeError


print("== U1: detN vs Leibniz ==")
bad = 0
for _ in range(100):
    M = [[rand_frac() for _ in range(3)] for _ in range(3)]
    if nl.detN(M) != leibniz(M):
        bad += 1
for _ in range(50):
    M = [[rand_frac() for _ in range(4)] for _ in range(4)]
    if nl.detN(M) != leibniz(M):
        bad += 1
print(f"  detN mismatches: {bad}/150")

print("== U2: solve_lin random 6x6 ==")
bad2 = 0
for t in range(30):
    while True:
        A6 = [[rand_frac() for _ in range(6)] for _ in range(6)]
        if nl.detN(A6) != 0:
            break
    xtrue = [rand_frac() for _ in range(6)]
    b6 = [sum(A6[i][k] * xtrue[k] for k in range(6)) for i in range(6)]
    xgot = nl.solve_lin(A6, b6)
    if xgot != xtrue:
        bad2 += 1
        if bad2 == 1:
            print("  FIRST MISMATCH:", xgot, "vs", xtrue)
print(f"  solve_lin mismatches: {bad2}/30")

print("== U3: inv3 random non-symmetric 3x3 ==")
bad3 = 0
for _ in range(30):
    while True:
        M = [[rand_frac() for _ in range(3)] for _ in range(3)]
        if nl.detN(M) != 0:
            break
    I3 = [[nl.F1 if i == j else nl.F0 for j in range(3)] for i in range(3)]
    P = nl.mmul(nl.inv3(M), M)
    ok = all(P[i][j] == I3[i][j] for i in range(3) for j in range(3))
    if not ok:
        bad3 += 1
print(f"  inv3 failures: {bad3}/30")

print("== D1: cell (1,1,1,1),(2,2,2),(1,1,1,1) step-by-step ==")
pk = nl.cell_n4((1, 1, 1, 1), (2, 2, 2), (1, 1, 1, 1))
A = pk.A
print("  A*:")
for row in A:
    print("   ", row)
print("  v:", pk.v)
print("  Av == 0:",
      all(sum(A[i][k] * pk.v[k] for k in range(4)) == 0 for i in range(4)))
B = pk.B
print("  B:")
for row in B:
    print("   ", row)
print("  G:")
for row in pk.G:
    print("   ", row)
print("  G sym:", all(pk.G[i][j] == pk.G[j][i] for i in range(3)
                      for j in range(3)))
print("  F~:")
for row in pk.Ft:
    print("   ", row)
print("  J:")
for row in pk.J:
    print("   ", row)
print("  J sym:", all(pk.J[i][j] == pk.J[j][i] for i in range(3)
                      for j in range(3)))
# rebuild A6/b6 exactly as cell_n4 does
Ft = pk.Ft
didx = {(0, 0): 0, (0, 1): 1, (0, 2): 2, (1, 1): 3, (1, 2): 4, (2, 2): 5}

def Didx(i, j):
    return didx[(min(i, j), max(i, j))]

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
x = nl.solve_lin(A6, b6)
ax = [sum(A6[i][k] * x[k] for k in range(6)) for i in range(6)]
print("  A6 x == b6:", ax == b6)
if ax != b6:
    for i in range(6):
        if ax[i] != b6[i]:
            print(f"    row {i}: got {ax[i]} want {b6[i]}")
D = [[x[Didx(i, j)] for j in range(3)] for i in range(3)]
print("  D:")
for row in D:
    print("   ", row)
print("  D sym:", all(D[i][j] == D[j][i] for i in range(3)
                      for j in range(3)))
FD = nl.mmul(Ft, D)
DFt = nl.mmul(D, nl.mT(Ft))
E = [[FD[i][j] + DFt[i][j] + pk.J[i][j] for j in range(3)] for i in range(3)]
print("  F~D + D F~^T + J == 0:",
      all(E[i][j] == 0 for i in range(3) for j in range(3)))
if not all(E[i][j] == 0 for i in range(3) for j in range(3)):
    for i in range(3):
        for j in range(3):
            if E[i][j] != 0:
                print(f"    E[{i}][{j}] = {E[i][j]}")
Cred = pk.Cred
print("  Cred:")
for row in Cred:
    print("   ", row)
CD = nl.mmul(Cred, D)
I3 = [[F1 if i == j else F0 for j in range(3)] for i in range(3)]
print("  Cred D == I:",
      all(CD[i][j] == I3[i][j] for i in range(3) for j in range(3)))
print("  Cred sym:", all(Cred[i][j] == Cred[j][i] for i in range(3)
                         for j in range(3)))
Lam = pk.Lam
print("  Lam:")
for row in Lam:
    print("   ", row)
print("  Lam sym:", all(Lam[i][j] == Lam[j][i] for i in range(4)
                        for j in range(4)))
LamC = nl.mmul(nl.mT(B) if False else pk.B, nl.mmul(Cred, nl.mT(B)))
print("  Lam == B Cred B^T recomputed:",
      all(Lam[i][j] == LamC[i][j] for i in range(4) for j in range(4)))
Q = [[pk.q[i] if i == j else F0 for j in range(4)] for i in range(4)]
R = nl.mmul(Lam, A)
R2 = nl.mmul(nl.mT(A), Lam)
LQL = nl.mmul(Lam, nl.mmul(Q, Lam))
print("  Riccati residual entries (nonzero only):")
cnt = 0
for i in range(4):
    for j in range(4):
        e = R[i][j] + R2[i][j] + LQL[i][j]
        if e != 0:
            cnt += 1
            print(f"    res[{i}][{j}] = {e}")
print(f"  nonzero residual entries: {cnt}/16")
# B^T res B (reduced form) — should vanish even when res != 0
RB = nl.mmul(nl.mT(nl.mT(B)), nl.F0) if False else None
resm = [[R[i][j] + R2[i][j] + LQL[i][j] for j in range(4)] for i in range(4)]
red = nl.mmul(nl.mT(pk.B), nl.mmul(resm, pk.B))
print("  B^T res B == 0:",
      all(red[i][j] == 0 for i in range(3) for j in range(3)))
print("  det(S_F) =", pk.detSF, " 8Sig3(KSig2-Sig3) =",
      8 * pk.Sig3 * (pk.K * pk.Sig2 - pk.Sig3))
print("  e3 routes:", pk.e3_r1, pk.e3_r2, pk.e3_r3)
print("  Tr(Q Lam*) =", sum(pk.q[i] * Lam[i][i] for i in range(4)),
      " 2K =", 2 * pk.K)