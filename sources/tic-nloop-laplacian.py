#!/usr/bin/env python3
"""Run #14 probe 1 — THE LAPLACIAN THEOREM (N-loop critical observer):
Lambda* of the symmetric critical N-node loop is the CYCLE-GRAPH
LAPLACIAN scaled:  Lambda* = (a/qn) (2I - P - P^T).  Consequences: the
sine spectrum of Lambda*Q, e_{N-1} = N^2 a^{N-1}, the strictness ratio
rho_N = N^2 ((N-1)/(2N))^{N-1} (resolves run-#12 bet 4/H9 with exact
factor 27/32 at N=4), and the N=4 Sylvester determinant law
det(S_F) = 8 Sigma3 (K Sigma2 - Sigma3).  Plus run-#12 bets 2-3:
S3-reflection at isotropy (all 6 s-permutations equal) and the same-s
pairing falsifier at unequal rates.

HAND DERIVATIONS FIRST (protocol; machine = changed-path check).
Conventions as in runs #9-#12: loop Y_1 -> ... -> Y_N -> Y_1, rates a_i,
couplings c_i on edge into node i (i = 2..N receive with c_i; node 1
receives the closing edge c_{N+1} = a_1...a_N/(c_2...c_N) at critical
gain g* = a_1...a_N); Q = diag(q_i), q_i = s_i^2.  Limit Riccati
Lam A* + A*^T Lam + Lam Q Lam = 0, Lam symmetric PSD, rank N-1,
null v = right null of A*.

(H1) SYMMETRIC-CELL CANDIDATE = CYCLE LAPLACIAN.  At a_i = a, c_i = a,
     s_i = s: A* = a(P - I) with row i of P = e_{(i-1) mod N}
     (P^N = I, PP^T = I).  ANSATZ Lam = (a/qn) L with L = 2I - P - P^T.
     L is a polynomial in P, so it commutes with A*:
       Lam A* + A*^T Lam + Lam Q Lam
         = (a^2/qn)[ L(P - I) + (P^T - I)L + L^2 ]
         = (a^2/qn) L[ (P - I) + (P^T - I) + L ]
         = (a^2/qn) L[ (P + P^T - 2I) - L ] = 0
     — a ONE-LINE COMMUTATIVE IDENTITY (every N).  L.1 = 0 = Lam v;
     PSD with rank N-1 via L = (I - P)(I - P)^T (uses PP^T = I), and
     the principal submatrix deleting one node is the path Laplacian
     (tridiag 2, -1) with leading minors k+1 > 0, so nullity exactly 1.
     Uniqueness: spec(F~) has Re < 0 (roots of the critical cubic
     l^3 + K l^2 + Sigma2 l + Sigma3 with RH margin K Sigma2 - Sigma3
     > 0), so the linearized Sylvester operator is nonsingular and the
     PSD Riccati solution is unique — the candidate IS Lambda*.
(H2) SINE SPECTRUM.  Fourier mode w^k (w^N = 1) of L:
     2 - w^k - w^{-k} = 4 sin^2(pi k/N).  Lam*Q = a L (Q = qn I kills
     1/qn), so the nonzero spectrum of Lam*Q is {4a sin^2(pi k/N):
     k = 1..N-1} (the zero eigenvalue excluded).
     Charpoly coefficient targets (multiset {4 sin^2(pi k/N)}, N=2..6;
     signs c_k = (-1)^k e_k):
       N=2 (a=1): c = [-4, 0]                      e_1 = 4
       N=3:       c = [-6, 9, 0]                   e_2 = 9   (K^2! subsumes)
       N=4:       c = [-8, 20, -16, 0]             e_3 = 16
       N=5:       c = [-10, 35, -50, 25, 0]        e_4 = 25
       N=6:       c = [-12, 54, -112, 105, -36, 0] e_5 = 36
     (N=5: x+y = 5, xy = 5, golden-ratio pair; N=6: {1,1,3,3,4}:
     e2 = 54, e3 = 112, e4 = 105, e5 = 36.)
(H3) e-FORM (sine product).  prod_{k=1}^{N-1} sin(pi k/N) = N/2^{N-1}
     gives e_{N-1}(Lam* Q) = 4^{N-1} a^{N-1} (N/2^{N-1})^2 = N^2 a^{N-1}.
     Cross-checks: N=3 9a^2 = K^2 (the certified run-#9 equality),
     N=4 16a^3, N=5 25a^4, N=6 36a^5.
(H4) STRICTNESS RATIO (run-#12 bet 4/H9 RESOLVED BY HAND):
       rho_N = e_{N-1}/(2K/(N-1))^{N-1} = N^2 ((N-1)/(2N))^{N-1}
     N=2: 1; N=3: 1 (the certified N=3 equality is the SPECIAL CASE —
     "conjugation-forced" upgraded to an exact spectral criterion: the
     mode split 4a vs {2a, 2a} at N=3 collapses under the cubic
     conjugacy; at N=4 the real/alternating mode 4a splits from the
     pair {2a, 2a} and the AM-GM doublet dies); N=4: 27/32 STRICT;
     N=5: 16/25; N=6: 3125/6912.  Strictly decreasing in N; the
     equality class among symmetric cells is exactly N in {2, 3}.
(H5) F~-SPECTRAL THEOREM N=4 FORM.  F~ = H G^-1 (3x3, H = B^T A* B,
     G = B^T B, B = the 3 complement cols (-v2, v1, 0, 0), (0, -v3, v2,
     0), (0, 0, -v4, v3); v = (a2a3a4, c2a3a4, c2c3a4, c2c3c4) —
     1-based v_i = (prod_{j>i} a_j)(prod_{k=2..i} c_k), recurrence
     v_{i+1} = (c_{i+1}/a_{i+1}) v_i).
     Hand value at the symmetric cell (a = qn = 1):
       F~ = [[-2, -1, -1], [1, -1, 0], [0, 1, -1]],
       charpoly(F~) = l^3 + 4l^2 + 6l + 4  = charpoly(A*)/l,
     so spec(F~) = nonzero critical spectrum {-2, -1 +- i} EXACTLY,
     Tr(F~) = -K = -4 and det(F~) = -Sigma3 = -4 (the N=4 form of
     run-#11's R2; general-N sign (-1)^{N-1} Sigma_{N-1}).
     (Honest log: this derivation took THREE hand passes — slips in
     H12 sign and two scaled-arithmetic entries were caught each time
     by re-deriving with the INDEPENDENT consistency identity
     F~D + DF~^T + J = 0 via the machine-free hand chain
     SigW -> Cred -> D.  The final hand chain closes exactly.)
     Hand chain at the symmetric cell (pre-registered values):
       SigW = B^T Lam* B = [[6, -4, 2], [-4, 6, -4], [2, -4, 6]]
       Cred = G^-1 SigW G^-1 = [[2, 1, 1], [1, 2, 1], [1, 1, 2]]
       D = Cred^-1 = (1/4)[[3, -1, -1], [-1, 3, -1], [-1, -1, 3]]
       detJ = det(qn G) = 4 qn^3;  detD = qn^3/(4 a^3)
       e3 = detJ/detD = 16 a^3  (chain closes)
       F~D + DF~^T + J = 0 EXACT (hand-verified after the three slips).
(H6) N=4 SYLVESTER DETERMINANT LAW.  The linearized operator
     S_F: D -> F~D + DF~^T on Sym(3) has eigenvalues {2 l_i} and
     {l_i + l_j, i<j} (w_i w_i^T and w_i w_j^T + w_j w_i^T with
     w_i eigenvectors; complex conjugates pair up real), det basis-free:
       det(S_F) = (2l_1)(2l_2)(2l_3) (l_1+l_2)(l_1+l_3)(l_2+l_3)
                = 8 det(F~) * (Sigma3 - K Sigma2)      [identity
                  (x+y)(x+z)(y+z) = (x+y+z)(xy+xz+yz) - xyz]
                = 8 Sigma3 (K Sigma2 - Sigma3)   > 0.
     Symmetric cell: 8*4*20 = 640 (matches the direct eigen-pair
     product (-4)*8*10*(-2) = 640).  Nonsingularity for free:
     K Sigma2 - Sigma3 = Sigma_i a_i^2 (K - a_i) + 2 Sigma3 > 0 always.
(H7) N=3 BETS (run-#12 items 2, this run's machine section S1):
     (a) S3-REFLECTION: at the isotropy cell (1,1,1; c=1) the cycle
         graph C_3 = K_3 has FULL automorphism group S_3, and
         s-permutation acts by Pi-conjugation (A -> Pi A Pi^T etc.),
         under which Lam*Q is SIMILAR — so e2 is invariant under ALL
         SIX permutations of s = (1,2,3).  (Upgrades run-#12's C3-orbit
         finding to the full S3; bet 2 predicted reflection doubles it.)
     (b) SAME-s PAIRING FALSIFIER (run-#12's queued cell): e2 at
         (2,1,1/2), c=(2,2), s=1 vs c=(1/2,1/2), s=1 predicted DIFFER
         (the slice palindrome pairing is transport-mediated and the
         needed shear-invariance is REFUTED at unequal rates).
     (c) Transport control (positive): e2((2,1,1/2),(2,2),(1,1,1)) =
         e2((2,1,1/2),(1/2,1/2),(2,1,1/2)) EXACT (H5-transport of
         run-#12 at unequal rates; q' = (4, 1, 1/4)).
(H8) ALPHA-SCALING: full rescale x2 of the symmetric N=4 cell gives
     e3(x2 cell) = 2^3 * 16 = 128 (Lam*Q scales linearly in alpha),
     ratio rho_N invariant (27/32).
(H9) GENERAL-EQUALITY BET: e3 < (2K/3)^3 at EVERY positive N=4 cell —
     machine-grid falsifiable (8 cells queued).

MACHINE SECTIONS:
 S0 guards: corner 1.8878 (t3), L = (I-P)(I-P)^T factorization N=2..6,
    Lambda*(1,1,1) certified anchor == L_3 (a=qn=1) SUBSUMPTION, e2
    anchors 9 / 144/19 / 108/13 via the e2 probe.
 S1 run-#12 bets: S3-reflection 6-permutation equality; pairing
    falsifier DIFFER; transport control EQUAL.
 S2 symmetric N=4 cell: candidate residual === 0; full solved route
    (6x6 exact Sylvester -> D -> Cred -> Lam*); entrywise agreement
    candidate==solved; hand values F~ / SigW / Cred / D / detJ / detD /
    e3=16 / charpoly [-8, 20, -16, 0] / rho = 27/32; alpha=2 cell 128.
 S3 general N=4 grid (7 cells): residual, Lam v = 0, Tr(Q Lam*) = 2K,
    F~-law (Tr = -K, det = -Sigma3), det(S_F) = 8 Sigma3 (K Sigma2 -
    Sigma3), three e3 routes agree, strictness bet, rho recorded.
 S4 N=2, 5, 6 candidate cells: residual === 0 + FULL charpoly
    coefficient targets (H2 table) + e-forms + rho values.
 S5 verdict JSON.
"""
import json
import sys
import itertools
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
import importlib.util

sys.set_int_max_str_digits(300000)
HERE = Path(__file__).resolve().parent


def load(name, fname):
    spec = importlib.util.spec_from_file_location(name, str(HERE / fname))
    assert spec is not None and spec.loader is not None
    mm = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mm)
    return mm


m = load("m", "tic-sigma-law.py")     # N=3 machinery + generic helpers
e2 = load("e2", "tic-e2-law.py")      # principal_e2 for S1
t3 = m.t3

OUT_JSON = HERE / "tic-nloop-laplacian-results.json"
F0, F1 = Fraction(0), Fraction(1)


# ---------------- generic exact linear algebra ---------------------------

def mmul(A, B):
    return m.mmul(A, B)


def mT(A):
    return m.mT(A)


def trace(M):
    t = F0
    for i in range(len(M)):
        t += M[i][i]
    return t


def detN(M):
    "Exact determinant by fraction-free Gaussian elimination."
    n = len(M)
    A = [row[:] for row in M]
    det = F1
    for col in range(n):
        piv = None
        for r in range(col, n):
            if A[r][col] != 0:
                piv = r
                break
        if piv is None:
            return F0
        if piv != col:
            A[col], A[piv] = A[piv], A[col]
            det = -det
        det *= A[col][col]
        inv = F1 / A[col][col]
        for r in range(col + 1, n):
            if A[r][col] != 0:
                f = A[r][col] * inv
                for c in range(col, n):
                    A[r][c] -= f * A[col][c]
    return det


def solve_lin(A6, b6):
    "Exact Gauss-Jordan solve; raises on singular."
    n = len(A6)
    A = [row[:] + [b6[i]] for i, row in enumerate(A6)]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if A[r][col] != 0:
                piv = r
                break
        if piv is None:
            raise RuntimeError(f"singular system at col {col}")
        if piv != col:
            A[col], A[piv] = A[piv], A[col]
        inv = F1 / A[col][col]
        for r in range(n):
            if r != col and A[r][col] != 0:
                f = A[r][col] * inv
                for c in range(col, n + 1):
                    A[r][c] -= f * A[col][c]
    return [A[i][n] / A[i][i] for i in range(n)]


def cof3(M, i, j):
    "Cofactor C_ij of a 3x3 (sign (i+j)-parity times the 2x2 minor)."
    mr = [r for k, r in enumerate(M) if k != i]
    mc = [r[j] for r in mr]
    minor = [[mr[0][k] for k in range(3) if k != j],
             [mr[1][k] for k in range(3) if k != j]]
    sign = F1 if (i + j) % 2 == 0 else -F1
    return sign * (minor[0][0] * minor[1][1] - minor[0][1] * minor[1][0])


def inv3(M):
    "Inverse via the adjugate (adj_ij = C_ji); unit-tested on random NON-sym."
    d = detN(M)
    if d == 0:
        raise RuntimeError("singular 3x3")
    adj = [[cof3(M, j, i) for j in range(3)] for i in range(3)]
    return [[adj[i][j] / d for j in range(3)] for i in range(3)]


def maddS(A, x, n):
    "A + x I_n."
    return [[A[i][j] + (x if i == j else 0) for j in range(n)]
            for i in range(n)]


def charpoly(M):
    "Faddeev-LeVerrier: [c1..cn] for l^n + c1 l^(n-1) + ... + cn."
    n = len(M)
    Mk = [row[:] for row in M]
    cs = [-trace(Mk)]
    for k in range(2, n + 1):
        Mk = mmul(M, maddS(Mk, cs[-1], n))
        cs.append(-trace(Mk) / k)
    CH = maddS(Mk, cs[-1], n)
    assert all(x == 0 for row in CH for x in row), "Cayley-Hamilton failed"
    return cs


# ---------------- N-loop cell construction -------------------------------

def Astarmat(a, couple):
    "A* for the N-loop at critical gain. a = rates (N), couple = (c2..cN)."
    N = len(a)
    cN1 = F1
    for x in a:
        cN1 *= x
    for x in couple:
        cN1 /= x
    edges = [cN1] + list(couple)   # edge INTO node i (0-based); i=0 closes
    A = [[F0] * N for _ in range(N)]
    for i in range(N):
        A[i][i] = -a[i]
        A[i][(i - 1) % N] += edges[i]   # += : N=3 edge lands on the diag
    return A


def nullvec(a, couple):
    """Right null v of A* (positive). v_1 = prod_{j>1} a_j;
    v_i = (prod_{j>i} a_j)(prod_{k=2..i} c_k); recurrence v_{i+1} =
    (a_{i+1} c_{i+1}/c_2) v_i... derived directly, no dead code."""
    N = len(a)
    v1 = F1
    for j in a[1:]:
        v1 *= j
    v = [v1]
    ck = F1
    for i in range(2, N + 1):
        ck = v[i - 2] * Fraction(couple[i - 2]) / a[i - 1]
        v.append(ck)
    return v


def complement_B(v, N):
    "N-1 complement cols: (-v_{i+1}, ..., v_i block-diagonal skew)."
    B = [[F0] * (N - 1) for _ in range(N)]
    for j in range(N - 1):
        B[j][j] = -v[j + 1]
        B[j + 1][j] = v[j]
    return B


@dataclass
class Cell4:
    A: list
    v: list
    B: list
    G: list
    J: list
    Ft: list
    D: list
    Cred: list
    Lam: list
    SigW: list
    K: Fraction
    Sig2: Fraction
    Sig3: Fraction
    q: list
    cs: list
    detSF: Fraction
    res_ok: bool
    vzero: bool
    sym: bool
    psd: bool
    tr_ok: bool
    ft_ok: bool
    sf_law: bool
    e3_r1: Fraction
    e3_r2: Fraction
    e3_r3: Fraction


def cell_n4(a, c, s):
    "Full cell package for the N=4 loop (exact)."
    N = 4
    a = [Fraction(x) for x in a]
    c = [Fraction(x) for x in c]
    s = [Fraction(x) for x in s]
    q = [x * x for x in s]
    A = Astarmat(a, c)
    v = nullvec(a, c)
    for i in range(N):
        assert sum(A[i][k] * v[k] for k in range(N)) == 0, "A* v != 0?!"
    B = complement_B(v, N)
    G = mmul(mT(B), B)
    H = mmul(mT(B), mmul(A, B))
    Q = [[q[i] if i == j else F0 for j in range(N)] for i in range(N)]
    J = mmul(mT(B), mmul(Q, B))
    Ginv = inv3(G)
    Ft = mmul(H, Ginv)
    K = sum(a) if a else F0
    assert isinstance(K, Fraction)
    Sig2 = (a[0] * a[1] + a[0] * a[2] + a[0] * a[3]
            + a[1] * a[2] + a[1] * a[3] + a[2] * a[3])
    Sig3 = (a[0] * a[1] * a[2] + a[0] * a[1] * a[3]
            + a[0] * a[2] * a[3] + a[1] * a[2] * a[3])
    # --- solved route: 6x6 exact Sylvester F~D + D F~^T + J = 0 ---
    didx = {(0, 0): 0, (0, 1): 1, (0, 2): 2, (1, 1): 3, (1, 2): 4, (2, 2): 5}

    def Didx(i, j):
        return didx[(min(i, j), max(i, j))]

    A6 = [[F0] * 6 for _ in range(6)]
    b6 = []
    # ROW ORDER pinned to CO = [(0,0),(0,1),(0,2),(1,1),(1,2),(2,2)]
    # (run-#14 correction: the first build enumerated rows as
    # [(0,0),(0,1),(1,1),(0,2),...] — one transposition, det(S_F) sign
    # flip vs the eigen-product law; solve itself was row-order-blind.)
    for (i, j) in [(0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2)]:
        row = A6[Didx(i, j)]
        for k in range(3):
            row[Didx(k, j)] += Ft[i][k]      # (F~ D)_{ij}
            row[Didx(i, k)] += Ft[j][k]      # (D F~^T)_{ij}
        b6.append(-J[i][j])
    detSF = detN(A6)
    x = solve_lin(A6, b6)
    D = [[x[Didx(i, j)] for j in range(3)] for i in range(3)]
    Cred = inv3(D)
    Lam = mmul(B, mmul(Cred, mT(B)))
    SigW = mmul(mT(B), mmul(Lam, B))
    R = mmul(Lam, A)
    R2 = mmul(mT(A), Lam)
    LQL = mmul(Lam, mmul(Q, Lam))
    res = [[R[i][j] + R2[i][j] + LQL[i][j] for j in range(N)]
           for i in range(N)]
    res_ok = all(x == 0 for row in res for x in row)
    vzero = all(sum(Lam[i][k] * v[k] for k in range(N)) == 0 for i in range(N))
    sym = all(Lam[i][j] == Lam[j][i] for i in range(N) for j in range(N))
    psd = (Cred[0][0] > 0
           and (Cred[0][0] * Cred[1][1] - Cred[0][1] * Cred[1][0]) > 0
           and detN(Cred) > 0)
    trQL = sum(q[i] * Lam[i][i] for i in range(N))
    JC = mmul(J, Cred)
    e3_r1 = detN(JC)
    e3_r2 = detN(J) / detN(D)
    LQ = mmul(Lam, Q)
    cs = charpoly(LQ)
    assert cs[3] == 0 and cs[2] != 0, f"charpoly tail {cs}"
    e3_r3 = -cs[2]
    tr_ok = (trQL == 2 * K) and (cs[0] == -2 * K)
    ft_ok = (trace(Ft) == -K) and (detN(Ft) == -Sig3)
    sf_law = detSF == 8 * Sig3 * (K * Sig2 - Sig3)
    return Cell4(A=A, v=v, B=B, G=G, J=J, Ft=Ft, D=D, Cred=Cred, Lam=Lam,
                 SigW=SigW, K=K, Sig2=Sig2, Sig3=Sig3, q=q, cs=cs,
                 detSF=detSF, res_ok=res_ok, vzero=vzero, sym=sym, psd=psd,
                 tr_ok=tr_ok, ft_ok=ft_ok, sf_law=sf_law, e3_r1=e3_r1,
                 e3_r2=e3_r2, e3_r3=e3_r3)


def laplacian_L(N):
    "L = 2I - P - P^T for the N-cycle (exact)."
    L = [[F0] * N for _ in range(N)]
    for i in range(N):
        L[i][i] = Fraction(2)
        L[i][(i - 1) % N] -= 1
        L[i][(i + 1) % N] -= 1
    return L


def sym_cell(N, a_val=1, qn=1):
    "Symmetric N-loop: A*, Lambda_cand = (a/qn) L. Returns (A, Lam, Q)."
    a = [Fraction(a_val)] * N
    couple = [Fraction(a_val)] * (N - 1)
    A = Astarmat(a, couple)
    L = laplacian_L(N)
    Lam = [[Fraction(a_val, qn) * L[i][j] for j in range(N)]
           for i in range(N)]
    Q = [[Fraction(qn) if i == j else F0 for j in range(N)]
         for i in range(N)]
    return A, Lam, Q


def check_res(A, Lam, Q, N):
    R = mmul(Lam, A)
    R2 = mmul(mT(A), Lam)
    LQL = mmul(Lam, mmul(Q, Lam))
    res = [[R[i][j] + R2[i][j] + LQL[i][j] for j in range(N)]
           for i in range(N)]
    return all(x == 0 for row in res for x in row)


def nullvec_crossv(a, couple):
    """INDEPENDENT cross-construction of v: any column of adj(A*) is a
    right-null vector when rank(A*) = N-1 (adj(A*) A* = det(A*) I = 0 at
    critical gain, and the null space is 1-dim, so adj columns are
    proportional to v). Route: exact 3x3 cofactor MINORS via detN —
    generic linear algebra, no cyclic recurrence anywhere.
    (History, logged: the first-draft 'root-power-sums' construction was
    killed BY HAND before running — at the symmetric N=4 cell it gives
    p = (4,-4,4,-4) with A*^T p row-1 = 8 != 0; its only success was the
    degenerate symmetric N=3 cell. Half-remembered heuristic, dead on
    arrival. The adjugate route replaced it.)"""
    N = len(a)
    A = Astarmat(a, couple)
    # adj(A*) col-j: entries (adj)_ij = C_{j,i} (cofactor, transposed).
    # Take j = 0; build each cofactor C_{0,i} by exact minor detN.
    col = []
    for i in range(N):
        mr = [r for k, r in enumerate(A) if k != 0]
        minor = [[mr[r][k] for k in range(N) if k != i]
                 for r in range(N - 1)]
        sign = F1 if (0 + i) % 2 == 0 else -F1
        col.append(sign * detN(minor))
    Avp0 = all(sum(A[i][k] * col[k] for k in range(N)) == 0 for i in range(N))
    vq = nullvec(a, couple)
    factor = None
    for i in range(N):
        if vq[i] != 0 and col[i] != 0:
            factor = col[i] / vq[i]
            break
    proportional = (factor is not None
                    and all(col[i] == factor * vq[i] for i in range(N)))
    return col, dict(Avp0=bool(Avp0), proportional=bool(proportional),
                     factor=str(factor))


# ---------------- sections ------------------------------------------------

def s0_guards(ok, out):
    print("== S0: ladders ==")
    recs = []
    g0 = t3.corner2_standalone(1.0, 1.0, 1.0, 0.5)
    okc = abs(g0 - 1.88774) < 2e-3
    print(f"  locked corner 1.8878: {g0:.4f} {'OK' if okc else 'FAIL'}")
    ok &= okc
    fac_ok = True
    for N in range(2, 7):
        P = [[F1 if (i + 1) % N == j else F0 for j in range(N)]
             for i in range(N)]
        L = laplacian_L(N)
        I = [[F1 if i == j else F0 for j in range(N)] for i in range(N)]
        IP = [[I[i][j] - P[i][j] for j in range(N)] for i in range(N)]
        got = mmul(IP, mT(IP))
        eqall = all(got[i][j] == L[i][j] for i in range(N) for j in range(N))
        fac_ok &= eqall
        print(f"  L_{N} == (I-P)(I-P)^T: {eqall}")
    ok &= fac_ok
    cd = m.cell_data(F1, F1, F1, F1, F1, F1, F1, F1)
    Lam3, okr, info, sig = m.lhopital_lambda_star(cd)
    want = [[Fraction(2), -F1, -F1], [-F1, Fraction(2), -F1],
            [-F1, -F1, Fraction(2)]]
    sub = (okr and Lam3 == want)
    print(f"  SUBSUMPTION Lam*(1,1,1) == L_3 (a=qn=1): {sub}")
    ok &= sub
    anchors = [(((1, 1, 1), (1, 1), (1, 1, 1)), "9"),
               (((1, 1, 1), (2, 2), (1, 1, 1)), "144/19"),
               (((1, 1, 1), (1, 1), (1, 2, 1)), "108/13")]
    for (a, c, s), want_e in anchors:
        got = e2.principal_e2(a, c, s)
        hit = got == Fraction(want_e)
        print(f"  e2 anchor {a}{c}{s}: {got} vs {want_e} "
              f"{'HIT' if hit else 'MISS'}")
        ok &= hit
        recs.append(dict(anchor=want_e, got=str(got), ok=bool(hit)))
    out["sections"]["s0"] = recs
    return ok


def s1_bets(ok, out):
    print("== S1: run-#12 bets (S3-reflection / pairing falsifier / control) ==")
    recs = []
    vals = {}
    for perm in itertools.permutations((1, 2, 3)):
        vals[perm] = e2.principal_e2((1, 1, 1), (1, 1), perm)
    uniq = set(vals.values())
    eq = (len(uniq) == 1)
    ok &= eq
    print(f"  S3-reflection 6-perm orbit: {len(uniq)} distinct value(s) "
          f"{sorted(uniq)} -> {'ALL-EQUAL (bet HIT)' if eq else 'BROKEN'}")
    recs.append(dict(kind="S3_reflection",
                     values=[str(v) for v in sorted(uniq)], ok=bool(eq)))
    ea = e2.principal_e2((2, 1, Fraction(1, 2)), (2, 2), (1, 1, 1))
    eb = e2.principal_e2((2, 1, Fraction(1, 2)), (F1 / 2, F1 / 2), (1, 1, 1))
    differ = (ea != eb)
    print(f"  pairing falsifier: e2(c=(2,2))={ea} vs e2(c=(1/2,1/2))={eb} "
          f"-> {'DIFFER (prediction HIT)' if differ else 'UNEXPECTED EQUAL'}")
    ok &= differ
    recs.append(dict(kind="pairing_falsifier", ea=str(ea), eb=str(eb),
                     differ=bool(differ)))
    # (c) transport control (predict EQUAL). Cell (2,1,1/2),(2,2),(1,1,1)
    # transports under P = diag(c2^2, 1, c3^-2) built from the ORIGIN c,
    # Q' = PQP^T -> q' = (c2^4 q1, q2, c3^-4 q3) i.e. s' = (c2^2 s1, s2,
    # c3^-2 s3) = (4, 1, 1/4), c' = (1/c2, 1/c3) = (1/2, 1/2).
    # CORRECTION (this run): run-#12's docstring H5 + NOTES entry state
    # the q-form as (c2^2 q1, q2, c3^-2 q3) — one square short in
    # q-language; the machine cells there were always correct (s-form).
    # Dead-statement class (never exercised by a test); caught when this
    # control tried to USE the law. Third instantiation attempt; the two
    # earlier drafts ((2,1,1/2), then (2,1,1/4)) each misread which c
    # enters P and which of s/q the entry scales.
    ec = e2.principal_e2((2, 1, Fraction(1, 2)), (F1 / 2, F1 / 2),
                         (4, 1, Fraction(1, 4)))
    eqc = (ea == ec)
    ok &= eqc
    print(f"  transport control: e2((2,1,1/2),(1/2,1/2),(4,1,1/4))={ec} "
          f"vs {ea} -> {'EQUAL (T2 HIT)' if eqc else 'MISS'}")
    recs.append(dict(kind="transport_control", ea=str(ea), ec=str(ec),
                     ok=bool(eqc)))
    out["sections"]["s1"] = recs
    return ok


def s2_sym4(ok, out):
    print("== S2: symmetric N=4 cell — candidate vs solved route ==")
    recs = []
    A, Lam_cand, Q = sym_cell(4, 1, 1)
    okc = check_res(A, Lam_cand, Q, 4)
    print(f"  candidate (a/qn) L_4 residual === 0: {okc}")
    ok &= okc
    pk = cell_n4((1, 1, 1, 1), (1, 1, 1), (1, 1, 1, 1))
    print(f"  solved route: res {pk.res_ok} v0 {pk.vzero} sym {pk.sym} "
          f"psd {pk.psd} tr2K {pk.tr_ok} F~-law {pk.ft_ok} "
          f"detS_F-law {pk.sf_law}")
    ok &= pk.res_ok and pk.vzero and pk.sym and pk.psd and pk.tr_ok \
        and pk.ft_ok and pk.sf_law
    agree = all(pk.Lam[i][j] == Lam_cand[i][j]
                for i in range(4) for j in range(4))
    print(f"  Lam_solved == (a/qn)L_4 ENTRYWISE: {agree}")
    ok &= agree
    wantFt = [[Fraction(-2), -F1, -F1], [F1, -F1, F0], [F0, F1, -F1]]
    ftHIT = all(pk.Ft[i][j] == wantFt[i][j] for i in range(3)
                for j in range(3))
    wS = [[Fraction(6), Fraction(-4), Fraction(2)],
          [Fraction(-4), Fraction(6), Fraction(-4)],
          [Fraction(2), Fraction(-4), Fraction(6)]]
    swHIT = all(pk.SigW[i][j] == wS[i][j] for i in range(3)
                for j in range(3))
    wC = [[Fraction(2), F1, F1], [F1, Fraction(2), F1],
          [F1, F1, Fraction(2)]]
    cHIT = all(pk.Cred[i][j] == wC[i][j] for i in range(3)
               for j in range(3))
    wD = [[Fraction(3, 4), Fraction(-1, 4), Fraction(-1, 4)],
          [Fraction(-1, 4), Fraction(3, 4), Fraction(-1, 4)],
          [Fraction(-1, 4), Fraction(-1, 4), Fraction(3, 4)]]
    dHIT = all(pk.D[i][j] == wD[i][j] for i in range(3) for j in range(3))
    print(f"  hand F~ HIT {ftHIT} | SigW HIT {swHIT} | Cred HIT {cHIT} "
          f"| D HIT {dHIT}")
    ok &= ftHIT and swHIT and cHIT and dHIT
    routes = (pk.e3_r1 == pk.e3_r2 == pk.e3_r3)
    print(f"  e3 routes: r1 {pk.e3_r1} r2 {pk.e3_r2} r3 {pk.e3_r3} "
          f"agree {routes}")
    ok &= routes and pk.e3_r1 == 16
    print(f"  charpoly(Lam Q) = {pk.cs} (want [-8, 20, -16, 0])")
    ok &= pk.cs == [Fraction(-8), Fraction(20), Fraction(-16), F0]
    rho = pk.e3_r1 / (Fraction(2 * pk.K, 3) ** 3)
    print(f"  rho_4 = e3/(2K/3)^3 = {rho} (want 27/32) "
          f"{'HIT' if rho == Fraction(27, 32) else 'MISS'}")
    ok &= rho == Fraction(27, 32)
    recs.append(dict(cell="sym4", e3=str(pk.e3_r1), rho=str(rho),
                     cs=[str(x) for x in pk.cs], detSF=str(pk.detSF),
                     hand_ft=ftHIT, hand_sw=swHIT, hand_c=cHIT, hand_d=dHIT,
                     agree=bool(agree)))
    pk2 = cell_n4((2, 2, 2, 2), (2, 2, 2), (2, 2, 2, 2))
    A2, Lam2, Q2 = sym_cell(4, 2, 4)
    res2 = check_res(A2, Lam2, Q2, 4)
    agree2 = all(pk2.Lam[i][j] == Lam2[i][j]
                 for i in range(4) for j in range(4))
    e3scal = pk2.e3_r1 == 128
    print(f"  alpha=2 cell: cand-res {res2} agree {agree2} "
          f"e3 {pk2.e3_r1} (want 128) HIT {e3scal}")
    ok &= res2 and agree2 and e3scal and pk2.tr_ok and pk2.ft_ok
    recs.append(dict(cell="sym4_alpha2", e3=str(pk2.e3_r1)))
    out["sections"]["s2"] = recs
    return ok


def s3_grid(ok, out):
    print("== S3: general N=4 grid — strictness bet + laws ==")
    recs = []
    cells = [
        ("rates (1,2,4,8)", (1, 2, 4, 8), (1, 1, 1), (1, 1, 1, 1)),
        ("c-detune (2,2,2)", (1, 1, 1, 1), (2, 2, 2), (1, 1, 1, 1)),
        ("s-uneven", (1, 1, 1, 1), (1, 1, 1), (1, 2, 1, 1)),
        ("rates-s", (1, 3, 9, 27), (1, 1, 1), (1, 1, 1, 2)),
        ("alternating (4,1,4,1)", (4, 1, 4, 1), (1, 1, 1), (1, 1, 1, 1)),
        ("mixed", (2, 1, 1, Fraction(1, 2)), (F1 / 2, 2, 1),
         (1, 2, 1, F1 / 2)),
        ("gen-c", (2, 1, F1 / 2, 2), (F1 / 2, 2, 1), (1, 1, 1, 1)),
    ]
    allstrict = True
    # cross-construction of the null vector (adj-column vs recurrence) on
    # a NONTRIVIAL asymmetric cell first (independent-route ladder)
    for name, a, c, s in cells[:1] + [("symmetric", (1, 1, 1, 1),
                                       (1, 1, 1), (1, 1, 1, 1))]:
        col, iv = nullvec_crossv(a, c)
        okc = iv["Avp0"] and iv["proportional"]
        ok &= okc
        print(f"  [cross-v {name}] adj-col route: Av'=0 {iv['Avp0']}, "
              f"proportional {iv['proportional']} (factor {iv['factor']})")
    for name, a, c, s in cells:
        pk = cell_n4(a, c, s)
        flags = ["res_ok", "vzero", "sym", "psd", "tr_ok", "ft_ok", "sf_law"]
        bad = [f for f in flags if not getattr(pk, f)]
        routes = (pk.e3_r1 == pk.e3_r2 == pk.e3_r3)
        bound = Fraction(2 * pk.K, 3) ** 3
        strict = pk.e3_r1 < bound
        rho = pk.e3_r1 / bound
        allstrict &= strict
        okc = (not bad) and routes and strict
        ok &= okc
        print(f"  [{name}] e3 {pk.e3_r1} K {pk.K} rho {rho} strict {strict} "
              f"routes {routes} flags-bad {bad}")
        recs.append(dict(name=name, e3=str(pk.e3_r1), K=str(pk.K),
                         rho=str(rho), strict=bool(strict),
                         routes=bool(routes), flags_bad=bad,
                         cs=[str(x) for x in pk.cs]))
    print(f"  STRICTNESS BET (e3 < (2K/3)^3 at every positive cell): "
          f"{'HIT' if allstrict else 'REFUTED'}")
    out["sections"]["s3"] = recs
    return ok


def s4_ncells(ok, out):
    print("== S4: N=2, 5, 6 candidate cells (residual + charpoly targets) ==")
    recs = []
    targets = {
        2: ([-4, 0], Fraction(4)),          # [c1, c2], e1 = N^2 a^{N-1}
        5: ([-10, 35, -50, 25, 0], Fraction(25)),
        6: ([-12, 54, -112, 105, -36, 0], Fraction(36)),
    }
    want_rho = {2: Fraction(1), 5: Fraction(16, 25),
                6: Fraction(3125, 6912)}
    for N, (want_cs, want_e) in targets.items():
        A, Lam, Q = sym_cell(N, 1, 1)
        res_ok = check_res(A, Lam, Q, N)
        cs = charpoly(mmul(Lam, Q))
        e_val = (Fraction(-1) ** (N - 1)) * cs[N - 2]
        zero_tail = (cs[N - 1] == 0)
        cshit = ([Fraction(x) for x in cs] == [Fraction(x) for x in want_cs])
        v0 = all(sum(Lam[i][k] for k in range(N)) == 0 for i in range(N))
        K = sum(Fraction(a_val) for a_val in (1,) * N)
        rho = e_val / (Fraction(2 * K, N - 1) ** (N - 1))
        rhohit = (rho == want_rho[N])
        okc = res_ok and cshit and zero_tail and v0 and rhohit
        ok &= okc
        print(f"  [N={N}] res {res_ok} v0 {v0} charpoly {cs} vs {want_cs} "
              f"HIT {cshit} | e_{N - 1} = {e_val} (want {want_e}) "
              f"rho {rho} (want {want_rho[N]}) HIT {rhohit}")
        recs.append(dict(N=N, cs=[str(x) for x in cs], e=str(e_val),
                         rho=str(rho), ok=bool(okc)))
    out["sections"]["s4"] = recs
    return ok


def main():
    ok = True
    out = {"sections": {}}
    ok = s0_guards(ok, out)
    ok = s1_bets(ok, out)
    ok = s2_sym4(ok, out)
    ok = s3_grid(ok, out)
    ok = s4_ncells(ok, out)
    verdict = "OK" if ok else "CHECKS_FAILED"
    print(f"\n{verdict} — saved {OUT_JSON}")
    out["verdict"] = verdict
    OUT_JSON.write_text(json.dumps(out, indent=1, default=str))
    if not ok:
        raise SystemExit(1)


if __name__ == "__main__":
    main()