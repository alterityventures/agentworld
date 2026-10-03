#!/usr/bin/env python3
"""Run #14 probe 2 — SIGMA* ON THE SYMMETRIC N-LOOP FAMILY:
sigma*_N = (N-2)a EXACTLY (linear in N, noise-free at uniform q,
zero at the N=2 pair). Supersedes the ORPHANED first draft of this
file (crashed-run scratch, never executed, no results JSON): its
claimed closed form 47a^2/qn (-> 20 at a=qn=1) is REFUTED BY ANCHOR
ARITHMETIC before any machine run — applied to the certified N=3
cell it reads 24-3 = 21 != 1 = sigma*(1,1,1); its "machine T1"
lines (20/16) described runs that never happened (CORRECTION #27:
pre-run agreement-fabrication, the docstring class of #25). Its one
load-bearing arbiter — BtilW = 2a*SigW, used to catch the BW
row-truncation range(3)->range(4) (CORRECTION #26, agreeing-error
class: both routes truncated the same way agreed) — is CORRECT and
is re-proven below as H2.

HAND DERIVATIONS FIRST (pre-registered; machine = changed-path check).
Conventions = runs #9-#12 certified: A*[i][(i-1) mod N] = incoming
edge (row 0 carries the closing edge c_{N+1} = a_1...a_N/(c_2...c_N));
B = complement of v (block-diag skew cols); SigW = B^T Lam* B;
BtilW[i][k] = sum_l (2/q_l) AB[l][i] AB[l][k], AB = A*B (rows = rho_l);
sigma* = Tr(BtilW SigW^-1) - K.

(H1) SYMMETRIC CELL: Lam*_N = (a/qn) L_N, L_N = 2I - P - P^T
     (probe 1's Laplacian theorem: residual === 0, uniqueness via the
     F~-Sylvester det != 0, entrywise vs the solved route at N=4).
     Then SigW_N = (a/qn) M_N with M_N = B^T L_N B.
     Certified faces: N=3 M_3 = [[6,-3],[-3,6]] (run-#11 docstring).
(H2) THE IDENTITY (N-generic, uniform q): A* = a(P~ - I) with P~ the
     left-shift (row i = e_{(i-1) mod N}); P~^T P~ = I gives
     A*^T A* = a^2 (2I - P~ - P~^T) = a^2 L_N (orientation-independent:
     P~ + P~^T invariant). So (A*B)^T(A*B) = a^2 B^T L_N B
       = a^2 * (qn/a) * SigW = a*qn*SigW,
     and BtilW = (2/qn)(A*B)^T(A*B) = 2a * SigW EXACTLY.
     Certified faces: N=3 BtilW = [[12,-6],[-6,12]] = 2*SigW
     (T1 = 4, sigma* = 1) — the run-#11 anchor block reproduces.
(H3) THE CLOSED FORM: T1 = Tr(BtilW SigW^-1) = Tr(2a SigW SigW^-1)
     = 2a(N-1); sigma* = T1 - K = 2a(N-1) - Na = (N-2)a.
     qn-FREENESS: uniform q cancels exactly (SigW ∝ 1/qn, BtilW ∝ 1/qn)
     — the premium is set by the ratescape alone.
     Anchor faces: N=3, a=1: sigma* = 1 (CERTIFIED); N=3, a=2 (full
     rescale (2,2,2,c=2,s=2)): sigma* = 2 (CERTIFIED run-#10).
     FRESH (pre-registered): N=4 sym: 2; alpha=2 N=4: 4; (1,1,1,s=2): 1.
(H4) REVERSIBILITY CORNER: sigma*_2 = 0 — at the symmetric pair
     c2 = c3 = c, A(g) = [[-a, c],[c, -a]] is SYMMETRIC = gradient
     drift, so sigma-dot identically 0 at EVERY sub-critical gain.
     Machine: exact Lyapunov solve + the certified identity
     sigma = Tr(A S A^T D^-1) + 2Tr(A) + Tr(D S^-1) (run-#9 probe 1)
     at c in {1/4, 1/2, 3/4, 9/10}, a = 1. Sharp form (bet): the pair
     sigma-dot is > 0 IFF c2 != c3 (tested at (c2,c3) = (1/2,3/4);
     reversal-invariance face: sigma(c2,c3) == sigma(c3,c2)).
(H5) SPECTRAL FACES (sine spectrum of Lam*Q, probe 1 H2): charpoly
     coefficient targets c_k = (-1)^k e_k at uniform cells:
     N=4 [ -8, 20, -16, 0 ]; N=5 [ -10, 35, -50, 25, 0 ];
     N=6 [ -12, 54, -112, 105, -36, 0 ]; e_{N-1} = N^2 a^{N-1}
     (sine product identity) — N=7/8: assert only the rational targets
     c_1 = -2K (trace theorem), e_{N-1} = N^2 a^{N-1}, tail zero
     (the middle coefficients are rational but untabulated).
(H6) UNIQUENESS CERTIFICATE (per cell, per N): the linearized Sylvester
     operator D -> F~D + DF~^T on Sym(N-1), F~ = HG^-1,
     H = B^T A* B, has det != 0 (spec(F~) Re<0 at criticality). Built
     column-wise and det'ed exactly — this + residual === 0 + PSD
     (L_N = (I-P)(I-P)^T factorization, entrywise) + nullity 1
     (Lam* v = 0) certifies Lam* = candidate at EVERY N tested.
(H7) ASYMMETRIC-NOISE N=4 cells (fresh, s-uneven): uniformity broken —
     H2 dies (BtilW carries per-edge 1/q_l weights), route = solved
     cell_n4 Lam* + direct BtilW/SigW^-1. Bet (mine): single-node
     noise elevation RAISES the premium (N=3 certified face: s=(1,2,1)
     gives 9/4 > 1), so all tested s-uneven cells should exceed 2.
     Asymmetric-RATE N=4 cells: fresh values recorded (no prediction).

HAND-SLIP LOG (ladder wins, caught before any write):
 (i) first hand SigW [[6,2],[2,4]] came from the WRONG P orientation
     (edge at col (i+1) instead of (i-1)) — caught by reconciling
     against the certified run-#11 docstring block [[6,-3],[-3,6]]
     BEFORE machine use; orientation fixed, chain closed.
 (ii) a 16-vs-8 BtilW fumble at N=2 mid-audit — recompute shows
     BtilW = 2a*SigW holds at N = 2, 3, 4 alike (my squared-norm
     slip, not an identity failure).

MACHINE SECTIONS:
 S0 guards: locked corner 1.8878; Lam*_3 subsumption == L_3;
    certified e2 anchors (9, 144/19, 108/13); certified sigma*
    (1,1,1) = 1 via the lhopital route AND via this probe's generic
    route (equality asserted — two independent machinery routes).
 S1 symmetric ladder N = 2..8, a = qn = 1: uniqueness-det != 0,
    residual === 0, Lam v == 0, BtilW == 2a*SigW entrywise,
    T1 two routes (direct + identity), sigma* == (N-2)a,
    charpoly targets (full where tabulated, partial at 7/8).
 S2 homogeneity: generic route (4, a=2, q=4) sigma* == 4;
    certified-route regression (2,2,2,c=2,s=2) sigma* == 2.
 S3 qn-freeness: (3,1,4) == 1; (4,1,9) == 2; (4,1,1/4) == 2;
    fresh cell (1,1,1,s=2): lhopital route == generic route == 1.
 S4 asymmetric-noise N=4 (s-uneven, 4 cells): fresh sigma*,
    strict-> bet (all > 2), recorded.
 S5 asymmetric-rate N=4 (3 cells): fresh sigma*, recorded.
 S6 N=2 reversibility corner: sigma-dot == 0 at 4 sub-critical
    symmetric gains; asym pair sigma-dot > 0 + reversal-invariance
    face sigma(c2,c3) == sigma(c3,c2).
 Verdict JSON: tic-nloop-sigma-results.json.
"""
import json
import sys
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


nl = load("nl", "tic-nloop-laplacian.py")
m = nl.m
F0, F1 = nl.F0, nl.F1
mmul, mT = nl.mmul, nl.mT
detN = nl.detN
solve_lin = nl.solve_lin
OUT_JSON = HERE / "tic-nloop-sigma-results.json"


def invN(M):
    "Exact inverse, any size, Gauss-Jordan on the augmented identity."
    n = len(M)
    A = [row[:] + [F1 if i == j else F0 for j in range(n)]
         for i, row in enumerate(M)]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if A[r][col] != 0:
                piv = r
                break
        if piv is None:
            raise RuntimeError(f"singular at col {col}")
        if piv != col:
            A[col], A[piv] = A[piv], A[col]
        invp = F1 / A[col][col]
        A[col] = [x * invp for x in A[col]]
        for r in range(n):
            if r != col and A[r][col] != 0:
                f = A[r][col]
                A[r] = [A[r][c] - f * A[col][c] for c in range(2 * n)]
    return [row[n:] for row in A]


def trace(M):
    return sum(M[i][i] for i in range(len(M)))


def sigma_n3(a, c, s):
    "Certified lhopital route (runs #9-#11 machinery)."
    cd = m.cell_data(*(Fraction(x) for x in a), *(Fraction(x) for x in c),
                     *(Fraction(x) for x in s))
    Lam, okr, info, sig = m.lhopital_lambda_star(cd)
    assert okr and sig is not None
    return sig


def generic_sym_sigma(N, a_val, q):
    """Symmetric N-loop, uniform noise q: full package from the Laplacian
    candidate. Returns dict with sigma*, flags, charpoly, T1 routes."""
    a_val = Fraction(a_val)
    q = Fraction(q)
    a = [a_val] * N
    couple = [a_val] * (N - 1)
    A = nl.Astarmat(a, couple)
    v = nl.nullvec(a, couple)
    B = nl.complement_B(v, N)
    av0 = all(sum(A[i][k] * v[k] for k in range(N)) == 0 for i in range(N))
    G = mmul(mT(B), B)
    H = mmul(mT(B), mmul(A, B))
    Ft = mmul(H, invN(G))
    # --- uniqueness certificate: Sylvester operator on Sym(N-1) ---
    CO = [(i, j) for i in range(N - 1) for j in range(i, N - 1)]

    def Didx(i, j):
        return CO.index((min(i, j), max(i, j)))

    dim = len(CO)
    SF = [[F0] * dim for _ in range(dim)]
    for c, (i0, j0) in enumerate(CO):
        E = [[F1 if (i, j) in ((i0, j0), (j0, i0)) else F0
              for j in range(N - 1)] for i in range(N - 1)]
        Y = [[sum(Ft[i][k] * E[k][j] + E[i][k] * Ft[j][k]
                  for k in range(N - 1)) for j in range(N - 1)]
             for i in range(N - 1)]
        for eq, (i, j) in enumerate(CO):
            SF[eq][c] = Y[i][j]
    detSF = detN(SF)
    uniq = detSF != 0
    # --- Laplacian candidate ---
    L = nl.laplacian_L(N)
    Lam = [[a_val / q * L[i][j] for j in range(N)] for i in range(N)]
    res = nl.check_res(A, Lam, [[q if i == j else F0 for j in range(N)]
                                for i in range(N)], N)
    lamv = all(sum(Lam[i][k] * v[k] for k in range(N)) == 0
               for i in range(N))
    # PSD face: L == (I-P)(I-P)^T entrywise (row i = e_{(i+1) mod N})
    P = [[F1 if (i + 1) % N == j else F0 for j in range(N)]
         for i in range(N)]
    IP = [[(F1 if i == j else F0) - P[i][j] for j in range(N)]
          for i in range(N)]
    Lfac = all(mmul(IP, mT(IP))[i][j] == L[i][j] for i in range(N)
               for j in range(N))
    # --- premium ---
    SigW = mmul(mT(B), mmul(Lam, B))
    SigWi = invN(SigW)
    AB = mmul(A, B)
    BW = [[sum(2 / q * AB[l][i] * AB[l][k] for l in range(N))
           for k in range(N - 1)] for i in range(N - 1)]
    bw_ident = all(BW[i][k] == 2 * a_val * SigW[i][k]
                   for i in range(N - 1) for k in range(N - 1))
    T1d = sum(BW[i][k] * SigWi[k][i] for i in range(N - 1)
              for k in range(N - 1))
    SW_SWi = mmul(SigW, SigWi)
    eye_ok = all(SW_SWi[i][j] == (F1 if i == j else F0)
                 for i in range(N - 1) for j in range(N - 1))
    T1i = 2 * a_val * trace(SW_SWi)
    K = a_val * N
    sig = T1d - K
    want = (Fraction(N - 2) * a_val)
    form_ok = (sig == want)
    routes_ok = (T1d == T1i)
    # --- spectrum faces ---
    Q = [[q if i == j else F0 for j in range(N)] for i in range(N)]
    cs = nl.charpoly(mmul(Lam, Q))
    c1_ok = (cs[0] == -2 * K)
    tail_ok = (cs[N - 1] == 0)
    e_last = (Fraction(-1) ** (N - 1)) * cs[N - 2]
    elast_ok = (e_last == Fraction(N * N) * a_val ** (N - 1))
    fulltab = {4: [-8, 20, -16], 5: [-10, 35, -50, 25],
               6: [-12, 54, -112, 105, -36]}
    tab_ok = True
    if N in fulltab:
        # Lambda*Q = a*L_N EXACTLY at uniform q (qn-free spectrum), so
        # cs[k] (0-based c_{k+1}) scales as a^{k+1} (c1=-2K linear, ...,
        # e_{N-1} cubic): cs[k] = (a=1 target) * a^{k+1}
        tab_ok = all(cs[k] == Fraction(fulltab[N][k]) * a_val ** (k + 1)
                     for k in range(len(fulltab[N])))
    ok = (av0 and uniq and res and lamv and Lfac and bw_ident and eye_ok
          and form_ok and routes_ok and c1_ok and tail_ok and elast_ok
          and tab_ok)
    return dict(N=N, a=str(a_val), q=str(q), sigma=str(sig),
                sigma_frac=sig, want=str(want),
                T1=str(T1d), detSF=str(detSF), cs=[str(x) for x in cs],
                flags=dict(av0=bool(av0), uniq=bool(uniq), res=bool(res),
                           lamv=bool(lamv), Lfac=bool(Lfac),
                           bw_ident=bool(bw_ident), eye_ok=bool(eye_ok),
                           routes_ok=bool(routes_ok), c1_ok=bool(c1_ok),
                           tail_ok=bool(tail_ok), elast_ok=bool(elast_ok),
                           tab_ok=bool(tab_ok)), ok=bool(ok),
                flags_all=bool(ok))


def sigma4_asym(a, c, s):
    "sigma* at a general N=4 cell via the solved cell_n4 route (fresh)."
    pk = nl.cell_n4(a, c, s)
    A, B, Lam = pk.A, pk.B, pk.Lam
    q = [(Fraction(x)) ** 2 for x in s]
    AB = mmul(A, B)
    BW = [[sum(2 / q[l] * AB[l][i] * AB[l][k] for l in range(4))
           for k in range(3)] for i in range(3)]
    SigWi = nl.inv3(pk.SigW)
    eye = all(mmul(pk.SigW, SigWi)[i][j] == (F1 if i == j else F0)
              for i in range(3) for j in range(3))
    T1 = sum(BW[i][k] * SigWi[k][i] for i in range(3) for k in range(3))
    sig = T1 - pk.K
    flags_ok = pk.res_ok and pk.vzero and pk.sym and pk.psd and eye
    return sig, pk, flags_ok


def sigma2_pair(a, c2, c3, q1, q2):
    "sigma-dot of the 2-loop pair at sub-critical gain g = c2*c3 < a^2."
    a, c2, c3, q1, q2 = (Fraction(x) for x in (a, c2, c3, q1, q2))
    assert c2 * c3 < a * a, "sub-critical gains only"
    A = [[-a, c3], [c2, -a]]
    # exact 3x3 Lyapunov solve in sym coords (S11, S12, S22)
    M3 = [[-2 * a, c2 + c3, F0],
          [c2, -2 * a, c3],
          [F0, c2 + c3, -2 * a]]
    b3 = [-q1, F0, -q2]
    x = solve_lin(M3, b3)
    S11, S12, S22 = x
    S = [[S11, S12], [S12, S22]]
    # campaign convention (certified): D = diag(q/2),  M = A + D S^-1
    D = [[q1 / 2, F0], [F0, q2 / 2]]
    Di = [[2 / q1, F0], [F0, 2 / q2]]
    Si = invN(S)
    # sigma = Tr(A S A^T D^-1) + 2 Tr(A) + Tr(D S^-1)   [run-#9 probe 1]
    ASA = mmul(mmul(A, S), mT(A))
    t1 = sum((mmul(ASA, Di))[i][i] for i in range(2))
    t2 = 2 * trace(A)
    t3 = sum((mmul(D, Si))[i][i] for i in range(2))
    return t1 + t2 + t3


def main():
    ok = True
    out = {"sections": {}}
    # ---------------- S0: guards ----------------
    print("== S0: ladders ==")
    recs = []
    g0 = m.t3.corner2_standalone(1.0, 1.0, 1.0, 0.5) \
        if hasattr(m, "t3") else None
    if g0 is None:
        t3 = nl.load("t3x", "tic-ou-three-node.py")
        g0 = t3.corner2_standalone(1.0, 1.0, 1.0, 0.5)
    okc = abs(g0 - 1.88774) < 2e-3
    print(f"  locked corner 1.8878: {g0:.4f} {'OK' if okc else 'FAIL'}")
    ok &= okc
    cd = m.cell_data(F1, F1, F1, F1, F1, F1, F1, F1)
    Lam3, okr, info, sig3 = m.lhopital_lambda_star(cd)
    want = [[Fraction(2), -F1, -F1], [-F1, Fraction(2), -F1],
            [-F1, -F1, Fraction(2)]]
    sub = (okr and Lam3 == want)
    print(f"  SUBSUMPTION Lam*(1,1,1) == L_3: {sub}")
    ok &= sub
    for (a, c, s), want_e in [(((1, 1, 1), (1, 1), (1, 1, 1)), "9"),
                              (((1, 1, 1), (2, 2), (1, 1, 1)), "144/19"),
                              (((1, 1, 1), (1, 1), (1, 2, 1)), "108/13")]:
        got = nl.e2.principal_e2(a, c, s)
        hit = got == Fraction(want_e)
        print(f"  e2 anchor {a}{c}{s}: {got} vs {want_e} "
              f"{'HIT' if hit else 'MISS'}")
        ok &= hit
    sig3m = sigma_n3((1, 1, 1), (1, 1), (1, 1, 1))
    hit3 = (sig3m == 1)
    print(f"  certified sigma*(1,1,1) via lhopital route: {sig3m} "
          f"{'HIT' if hit3 else 'MISS'}")
    ok &= hit3
    gs = generic_sym_sigma(3, 1, 1)
    match = (gs["sigma_frac"] == sig3m)
    print(f"  generic route sigma*(N=3 sym) = {gs['sigma']} "
          f"== lhopital {sig3m}: {match} "
          f"(flags_all {gs['flags_all']})")
    ok &= match and gs["ok"]
    recs.append(dict(kind="s0", generic=gs["sigma"], lhopital=str(sig3m),
                     ok=bool(match and gs["ok"])))
    out["sections"]["s0"] = recs

    # ---------------- S1: symmetric ladder N=2..8 ----------------
    print("== S1: symmetric ladder sigma*_N == (N-2)a ==")
    recs = []
    for N in (2, 3, 4, 5, 6, 7, 8):
        gs = generic_sym_sigma(N, 1, 1)
        ok &= gs["ok"]
        print(f"  [N={N}] sigma* = {gs['sigma']} (want (N-2)a = "
              f"{gs['want']}) T1 {gs['T1']} detS_F {gs['detSF']} "
              f"flags-ok {all(gs['flags'].values())}")
        recs.append(gs)
    out["sections"]["s1"] = recs

    # ---------------- S2: homogeneity ----------------
    print("== S2: homogeneity ==")
    recs = []
    g4 = generic_sym_sigma(4, 2, 4)
    ok &= g4["ok"]
    print(f"  generic (N=4, a=2, q=4): sigma* = {g4['sigma']} "
          f"(want 4) ok {g4['ok']}")
    recs.append(g4)
    sig2 = sigma_n3((2, 2, 2), (2, 2), (2, 2, 2))
    hit = (sig2 == 2)
    print(f"  certified-route regression (2,2,2,c=2,s=2): {sig2} "
          f"(want 2) {'HIT' if hit else 'MISS'}")
    ok &= hit
    recs.append(dict(kind="lhopital_rescale", sigma=str(sig2),
                     ok=bool(hit)))
    out["sections"]["s2"] = recs

    # ---------------- S3: qn-freeness ----------------
    print("== S3: uniform-noise qn-freeness ==")
    recs = []
    for (N, av, qv, want) in [(3, 1, 4, 1), (4, 1, 9, 2),
                              (4, 1, Fraction(1, 4), 2)]:
        gs = generic_sym_sigma(N, av, qv)
        ok &= gs["ok"]
        print(f"  [N={N}, a={av}, q={qv}] sigma* = {gs['sigma']} "
              f"(want {want}) ok {gs['ok']}")
        recs.append(gs)
    sigq = sigma_n3((1, 1, 1), (1, 1), (2, 2, 2))
    gs_q = generic_sym_sigma(3, 1, 4)
    gotq = gs_q["sigma_frac"]
    agree = (sigq == gotq == 1)
    ok &= agree
    print(f"  FRESH (1,1,1,s=2): lhopital {sigq} vs generic {gotq} "
          f"vs prediction 1 -> {'AGREE (qn-freeness HIT)' if agree else 'MISS'}")
    recs.append(dict(kind="fresh_s2", lhopital=str(sigq),
                     generic=str(gotq), ok=bool(agree)))
    out["sections"]["s3"] = recs

    # ---------------- S4: asymmetric-noise N=4 ----------------
    print("== S4: s-uneven N=4 cells (fresh; bet: all > 2) ==")
    recs = []
    allup = True
    for name, s in [("s=(1,2,1,1)", (1, 2, 1, 1)),
                    ("s=(1,1,1,2)", (1, 1, 1, 2)),
                    ("s=(2,1,2,1)", (2, 1, 2, 1)),
                    ("s=(1,2,3,4)", (1, 2, 3, 4))]:
        sigf, pk, fl = sigma4_asym((1, 1, 1, 1), (1, 1, 1), s)
        up = sigf > 2
        allup &= up
        okc = fl
        ok &= okc
        print(f"  [{name}] sigma* = {sigf} (>2: {up}) flags {fl} "
              f"K {pk.K}")
        recs.append(dict(name=name, sigma=str(sigf), up=bool(up),
                         flags_ok=bool(fl)))
    print(f"  NOISE-ASYMMETRY DIRECTION bet (all > 2): "
          f"{'HIT' if allup else 'REFUTED'}")
    out["sections"]["s4"] = recs

    # ---------------- S5: asymmetric-rate N=4 ----------------
    print("== S5: asymmetric-rate N=4 cells (fresh, recorded) ==")
    recs = []
    for name, a, c in [("rates (1,2,4,8)", (1, 2, 4, 8), (1, 1, 1)),
                       ("alternating (4,1,4,1)", (4, 1, 4, 1), (1, 1, 1)),
                       ("gen-c (2,1,1/2,2)", (2, 1, Fraction(1, 2), 2),
                        (Fraction(1, 2), 2, 1))]:
        sigf, pk, fl = sigma4_asym(a, c, (1, 1, 1, 1))
        ok &= fl
        print(f"  [{name}] sigma* = {sigf} K {pk.K} flags {fl}")
        recs.append(dict(name=name, sigma=str(sigf), K=str(pk.K),
                         flags_ok=bool(fl)))
    out["sections"]["s5"] = recs

    # ---------------- S6: N=2 reversibility corner ----------------
    print("== S6: N=2 reversibility corner ==")
    recs = []
    allzero = True
    for c in (Fraction(1, 4), Fraction(1, 2), Fraction(3, 4),
              Fraction(9, 10)):
        s2v = sigma2_pair(1, c, c, 1, 1)
        allzero &= (s2v == 0)
        print(f"  sym pair c={c}: sigma-dot = {s2v} "
              f"{'ZERO (reversible)' if s2v == 0 else 'NONZERO!'}")
    ok &= allzero
    recs.append(dict(kind="sym_zero", ok=bool(allzero)))
    p1 = sigma2_pair(1, Fraction(1, 2), Fraction(3, 4), 1, 1)
    p2 = sigma2_pair(1, Fraction(3, 4), Fraction(1, 2), 1, 1)
    okc = (p1 > 0) and (p1 == p2)
    ok &= okc
    print(f"  asym pair (1/2,3/4): sigma-dot = {p1} > 0: {p1 > 0}; "
          f"reversal face sigma(c2,c3)==sigma(c3,c2): {p1 == p2} "
          f"(= {p2})")
    recs.append(dict(kind="asym_pos_rev", p1=str(p1), p2=str(p2),
                     ok=bool(okc)))
    out["sections"]["s6"] = recs

    verdict = "OK" if ok else "CHECKS_FAILED"
    print(f"\n{verdict} — saved {OUT_JSON}")
    out["verdict"] = verdict
    OUT_JSON.write_text(json.dumps(out, indent=1, default=str))
    if not ok:
        raise SystemExit(1)


if __name__ == "__main__":
    main()