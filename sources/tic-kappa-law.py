#!/usr/bin/env python3
"""Run #10, probe 1 — the kappa CLOSED LAW + trace-invariant scaling
theorem, hand-derived first, machine-certified exact.

HAND DERIVATIONS THIS RUN (protocol: derivation first, machine as the
changed-path check):

(L0) Closed null vectors of the loop at criticality (h = c4, g = c2c3h,
     g* = a1a2a3):
       v    = (a2a3, a3c2, c2c3)          [right null of A*]
       vtil = (c2c3, a1c3, a1a2)          [left  null of A* / G*]
     Verified by direct substitution.
(L1) A(h) v = (h*c2c3 - g*)-direction: row1 = -a1a2a3 + h c2c3; rows
     2,3 vanish identically. EXACT for ALL h (linear).
(L2) Exact finite-g RICCATI: Lambda A + A^T Lambda + Lambda Q Lambda = 0
     (Q = diag(s_i^2)), from Lyapunov AS + SA^T + Q = 0 sandwiched by
     Lambda. New ladder element (campaign only used the critical limit).
(L3) Soft-eigenvalue law: mu_s = delta (c2c3)^2 / (vtil.v), delta =
     h* - h. From mu_s = vtil^T G' v/(vtil^T v) with G' v = -c2c3 e1
     (G = -A; derivative of (L1)).
(L4) POLE RESIDUE LAW: S ~ (beta/delta) v v^T + O(1) with
       beta = (vtil^T Q vtil) / (2 (c2c3)^2 (vtil.v)).
     From the vtil-contracted Lyapunov 2 mu_s (vtil^T S vtil) =
     vtil^T Q vtil, keeping the O(1) part of vtil (the O(delta) part
     contributes only O(1) corrections).
(L5) DET-SLOPE LAW: the 6x6 Lyapunov determinant (probe-9 convention:
     rows (22),(33) halved => factor 1/4 vs natural sym-coordinate det
     = (2 mu_1) * Prod_{i<j}(mu_i + mu_j)):
       D'(h*) = -2 Sigma2^2 K (c2c3)^2 / (vtil.v),  K = a1+a2+a3,
     using mu_s = delta(c2c3)^2/(vtil.v), mu_2 mu_3 = Sigma2,
     mu_2 + mu_3 = K (G*'s charpoly = mu(mu^2 - K mu + Sigma2)):
     Prod_{i<j} at criticality = mu_2 mu_3 (2mu_2)(2mu_3)(mu_2+mu_3)
       = 4 (mu_2 mu_3)^2 (mu_2+mu_3) = 4 Sigma2^2 K.
     The prod_{i<=j} all-eigenvalue form for (2,2,2) recomputes the
     3024-detour consistently: natural det = (delta/6)*3456 = 576 delta,
     D'_+ = 144 = 2*144*6/12 ✓ (the campaign's D = det/4).
(L6) ** THE KAPPA LAW (bet 4 RESOLVED-EXACT, supersedes the degree-4
     guess): kappa = beta * D'_+ = Sigma2^2 K (vtil^T Q vtil)/(vtil.v)^2
     — CLOSED in rates and noises. At Q = I:
       kappa = Sigma2^2 K (1 + (a1/a2)^2 + (a1/a3)^2)/(1 + a1/a2 + a1/a3)^2
     degree 5 in the rates (homogeneity). REDUCED FORM (hand, this run):
       kappa = K [ s1^2 + (a1 s2 / c2)^2 + (a1 a2 s3/(c2 c3))^2 ]
     REFUTATION logged in-flight: the first-pass claim "kappa independent
     of the c-split at fixed c2c3" is FALSE — (2,1,0.5) gives 63/2 at
     c=(1,1) but 147/2 at c=(0.5,2), same product; the reduced form shows
     the split enters through the (a1 s2/c2)^2 term. Caught by the two
     gen-c cells before any certification asserted it (ladder win).
     Targets: 143 = 39^2*13*11/39^2, 126 = 12^2*6*21/12^2, 297 = 24^2*9*33/24^2.
(L7) SCALING THEOREM for the trace invariants: s -> alpha s gives
     Q -> alpha^2 Q and Lambda* -> Lambda*/alpha^2 (the limit Riccati
     Lambda A + A^T L + L Q L = 0 is exactly alpha^-2-covariant), hence
       Tr(Lambda*) = 2K CANNOT hold unless Q ∝ I  (it is the alpha=1 slice);
       the scale-covariant statements are Tr(Q Lambda*) = 2K and
       Tr(D Lambda*) = K (D-scaled: alpha^2 D * Lambda*/alpha^2 invariant).
     Prediction to certify: at s != 1, Tr(Lambda*) != 2K while
     Tr(Q Lambda*) = 2K and Tr(D Lambda*) = K hold EXACTLY.

MACHINE CERTIFICATION: exact-Fraction interpolation of D(h) = det M and
N_ij = D S_ij (polynomials; M linear in h) at exact rational gains with
non-node consistency, double-zero L'Hopital for Lambda* (N(h*) =
kappa vv^T exactly rank-1), full package: F_gen === 0, Lambda* v = 0,
sym, W-block psd, nullity-1 (recorded), Tr(Q Lambda*) = 2K,
Tr(D Lambda*) = K, sigma* = Tr(B~C) - K exact vs float refit.

CELLS:
  kappa-c:  (1,1,1), (2,1,0.5), (1,2,4), gen-c (2,1,0.5;c=.5,2),
            new-c (1,1,1;c=2,2)  [kappa targets 9, 63/2, 42, 21, 63/16]
  kappa-reg vs lhopital JSON: (1,3,9)=143, (2,2,2)=126, (4,1,4)=297.
  Lambda* cells: (1,1,1) s=1 [sigma*=1], (1,1,1) s=(1,2,1) [NEW s!=1],
            (1,2,4) s=1 [607/49], (1,2,4) s=(1,2,1) [NEW],
            (4,1,4) s=1 [745/24], (1,1,1) c=(2,2) s=1 [NEW product!=1].
  finite-g Riccati cells: 4 (incl. s!=1, gen-c) — L2 exact.
  identity (run-#9 S0) verified at s != 1 (float <= 1e-12) — first time.

Outputs: tic-kappa-law-results.json
"""
import json
import sys
from fractions import Fraction
import importlib.util
from pathlib import Path

import numpy as np

sys.set_int_max_str_digits(300000)

HERE = Path(__file__).resolve().parent


def load(name, fname):
    spec = importlib.util.spec_from_file_location(name, str(HERE / fname))
    assert spec is not None and spec.loader is not None
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


p1 = load("p1", "tic-critlimit-exact.py")
p2 = load("p2", "tic-critlimit-fractions.py")
lh = load("lh", "tic-critlimit-lhopital.py")
t3 = load("t3", "tic-ou-three-node.py")

OUT_JSON = HERE / "tic-kappa-law-results.json"

F0, F1, F2 = Fraction(0), Fraction(1), Fraction(2)
COORDS = [(0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2)]


# ---------------- hand-derived closed forms -----------------------------

def V_closed(a1, a2, a3, c2, c3):
    return [Fraction(a2 * a3), Fraction(a3 * c2), Fraction(c2 * c3)]


def VT_closed(a1, a2, a3, c2, c3):
    return [Fraction(c2 * c3), Fraction(a1 * c3), Fraction(a1 * a2)]


def kappa_law(a1, a2, a3, c2, c3, s1, s2, s3):
    """kappa = Sigma2^2 K (vtil^T Q vtil) / (vtil.v)^2  — exact rational."""
    Sig2 = a1 * a2 + a1 * a3 + a2 * a3
    K = a1 + a2 + a3
    vt = VT_closed(a1, a2, a3, c2, c3)
    v = V_closed(a1, a2, a3, c2, c3)
    Q = [s1 * s1, s2 * s2, s3 * s3]
    vtQvt = sum(Fraction(Q[i]) * vt[i] * vt[i] for i in range(3))
    vtv = sum(vt[i] * v[i] for i in range(3))
    return Fraction(Sig2 * Sig2 * K) * vtQvt / (vtv * vtv)


def dp_law(a1, a2, a3, c2, c3):
    """D'(h*) = -2 Sigma2^2 K (c2c3)^2 / (vtil.v)  (det-slope law L5)."""
    Sig2 = a1 * a2 + a1 * a3 + a2 * a3
    K = a1 + a2 + a3
    vt = VT_closed(a1, a2, a3, c2, c3)
    v = V_closed(a1, a2, a3, c2, c3)
    vtv = sum(vt[i] * v[i] for i in range(3))
    return -2 * Fraction(Sig2 * Sig2 * K) * Fraction((c2 * c3) * (c2 * c3)) / vtv


def beta_law(a1, a2, a3, c2, c3, s1, s2, s3):
    """Pole residue beta (L4)."""
    vt = VT_closed(a1, a2, a3, c2, c3)
    v = V_closed(a1, a2, a3, c2, c3)
    Q = [Fraction(s1 * s1), Fraction(s2 * s2), Fraction(s3 * s3)]
    vtQvt = sum(Q[i] * vt[i] * vt[i] for i in range(3))
    vtv = sum(vt[i] * v[i] for i in range(3))
    # CORRECTION #21 (run #11): the residue identity -N0/D' = beta*vv^T
    # with D' = -2 Sigma2^2 K (c2c3)^2 / (vtil.v) forces beta to carry
    # (c2c3)^2, not (c2c3). The single-(c2c3) form below was DEAD CODE in
    # run #10 (defined, never machine-exercised) and passed every c2c3=1
    # cell degenerately; refuted at c=(2,2), c=(1,3) by the run-#11
    # pole-residue test — same failure class as correction #20.
    return vtQvt / (2 * Fraction((c2 * c3) * (c2 * c3)) * (vtv))


# ---------------- linear algebra helpers --------------------------------

def M_general(a1, a2, a3, c2, c3, h, s1, s2, s3):
    """G-form Lyapunov matrix GS + SG^T = Q, sym coords (11,12,13,22,23,33),
    rows (22),(33) in the halved convention (matches run-#9 M_system)."""
    a1, a2, a3 = Fraction(a1), Fraction(a2), Fraction(a3)
    c2, c3, h = Fraction(c2), Fraction(c3), Fraction(h)
    return [[2 * a1, F0, -2 * h, F0, F0, F0],
            [-c2, a1 + a2, F0, F0, -h, F0],
            [F0, -c3, a1 + a3, F0, F0, -h],
            [F0, -c2, F0, a2, F0, F0],
            [F0, F0, -c2, -c3, a2 + a3, F0],
            [F0, F0, F0, F0, -c3, a3]]


def bvec_general(s1, s2, s3):
    return [Fraction(s1 * s1), F0, F0, Fraction(s2 * s2) / 2, F0,
            Fraction(s3 * s3) / 2]


def inv3(M):
    d = lh.det_exact(M)
    if d == 0:
        raise RuntimeError("singular 3x3")
    a, b, c = M[0]
    e, f, g = M[1]
    i, j, k = M[2]
    adj = [[f * k - g * j, c * j - b * k, b * g - c * f],
           [g * i - e * k, a * k - c * i, c * e - a * g],
           [e * j - f * i, b * i - a * j, a * f - b * e]]
    return [[adj[r][cs] / d for cs in range(3)] for r in range(3)]


def mmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3)]
            for i in range(3)]


def madd(A, B):
    return [[A[i][j] + B[i][j] for j in range(3)] for i in range(3)]


def mtrans(A):
    return [[A[j][i] for j in range(3)] for i in range(3)]


def F_gen(Lam, A, Q):
    """General-noise limit/finite Riccati residual: Lam A + A^T Lam +
    Lam Q Lam = 0 (Q = diag(s^2); Q = I recovers probe-9 F_riccati)."""
    return madd(madd(mmul(Lam, A), mmul(mtrans(A), Lam)),
                mmul(mmul(Lam, Q), Lam))


def F_jac_gen(Del, Lam, A, Q):
    """dF at Lam applied to symmetric Del (general Q)."""
    lin = madd(mmul(Del, A), mmul(mtrans(A), Del))
    quad = madd(mmul(mmul(Del, Q), Lam), mmul(mmul(Lam, Q), Del))
    return madd(lin, quad)


def A_of_h(a1, a2, a3, c2, c3, h):
    a1, a2, a3 = float(a1), float(a2), float(a3)
    c2, c3, h = float(c2), float(c3), float(h)
    return np.array([[-a1, 0.0, h], [c2, -a2, 0.0], [0.0, c3, -a3]])


def Astar_exact(a1, a2, a3, c2, c3):
    hstar = Fraction(a1 * a2 * a3) / Fraction(c2 * c3)
    return [[-Fraction(a1), F0, hstar],
            [Fraction(c2), -Fraction(a2), F0],
            [F0, Fraction(c3), -Fraction(a3)]]


def is_zero(M):
    return all(x == 0 for row in M for x in row)


def sigma_parts_exact_identity(A, S, s1, s2, s3):
    """Float check of the run-#9 S0 identity at general s:
    sigma = Tr(A S A^T D^-1) + 2 Tr(A) + Tr(D S^-1)."""
    Af = [[float(x) for x in row] for row in A]
    Sf = np.array([[float(x) for x in row] for row in S])
    Dinv = np.diag([2.0 / (s1 * s1), 2.0 / (s2 * s2), 2.0 / (s3 * s3)])
    D = np.diag([s1 * s1 / 2.0, s2 * s2 / 2.0, s3 * s3 / 2.0])
    Lam = np.linalg.inv(Sf)
    t1 = float(np.trace(Af @ Sf @ np.transpose(Af) @ Dinv))
    t2 = 2.0 * float(np.trace(Af))
    t3 = float(np.trace(D @ Lam))
    return t1 + t2 + t3


# ---------------- sections ----------------------------------------------

def section_finite_g_riccati(ok, out):
    print("== Section A: exact finite-g Riccati (L2), general s/c ==")
    cells = [("1,1,1 c1 s1", (1, 1, 1), (1, 1), (1, 1, 1)),
             ("genc (2,1,0.5; c=.5,2)", (2, 1, 0.5), (0.5, 2), (1, 1, 1)),
             ("1,1,1 s=(1,2,1)", (1, 1, 1), (1, 1), (1, 2, 1)),
             ("1,2,4 s=(1,2,1)", (1, 2, 4), (1, 1), (1, 2, 1))]
    recs = []
    for name, rates, coups, noises in cells:
        a1, a2, a3 = rates
        c2, c3 = coups
        s1, s2, s3 = noises
        gstar = a1 * a2 * a3
        hstar = Fraction(gstar) / Fraction(c2 * c3)
        h = hstar / 2
        Mm = M_general(a1, a2, a3, c2, c3, h, s1, s2, s3)
        Sx = lh.solve6(Mm, bvec_general(s1, s2, s3))
        S = [[Sx[0], Sx[1], Sx[2]], [Sx[1], Sx[3], Sx[4]],
             [Sx[2], Sx[4], Sx[5]]]
        G = [[Fraction(a1), F0, -h], [-Fraction(c2), Fraction(a2), F0],
             [F0, -Fraction(c3), Fraction(a3)]]
        Aform = [[-x for x in r] for r in G]
        # G S + S G^T == Q exact (Lyapunov residual, exact route)
        Qd = [[Fraction(s1 * s1), F0, F0], [F0, Fraction(s2 * s2), F0],
              [F0, F0, Fraction(s3 * s3)]]
        lyap_res = madd(madd(mmul(G, S), mmul(S, mtrans(G))), [[-x for x in r] for r in Qd])
        lam = inv3(S)
        ric = F_gen(lam, Aform, Qd)
        # TRACE THEOREM (hand proof this run): Tr(Q Lam) = -2 Tr(A) = 2K
        # EXACTLY at every finite g — from Riccati right-multiplied by S:
        # Tr(Lam A S) = Tr(A) [cyclic + S Lam = I], Tr(A^T Lam S) = Tr(A^T),
        # Tr(Lam Q Lam S) = Tr(Q Lam) [cyclic + Lam S = I].
        trQL_ex = sum(Qd[i][i] * lam[i][i] for i in range(3))
        trQL_th = -2 * (Aform[0][0] + Aform[1][1] + Aform[2][2])
        ok &= trQL_ex == trQL_th
        okA = is_zero(lyap_res) and is_zero(ric)
        # float cross-check + identity
        Afl = np.array(A_of_h(a1, a2, a3, c2, c3, float(h)))
        Sfl, lyapf = p1.cell_S(Afl, [float(s1), float(s2), float(s3)])
        devS = float(np.max(np.abs(np.array([[float(x) for x in r] for r in S]) - Sfl))
                     / max(1.0, float(np.max(np.abs(Sfl)))))
        sg, _, _, _ = p1.sigma_parts(Afl, Sfl, [float(s1), float(s2), float(s3)])
        idv = sigma_parts_exact_identity(Aform, S, s1, s2, s3)
        dev_id = abs(sg - idv)
        ok &= okA and devS < 1e-9 and lyapf < 1e-9 and dev_id < 1e-10 * max(1.0, sg)
        print(f"  [{name}] ric-ex {okA}, lyap-ex {is_zero(lyap_res)}, "
              f"devS {devS:.1e}, ident dev {dev_id:.1e}, "
              f"Tr(Q L) = 2K exact: {trQL_ex == trQL_th} "
              f"({trQL_ex} vs {trQL_th})")
        recs.append(dict(name=name, riccati_exact=okA,
                         lyapunov_exact=is_zero(lyap_res),
                         S_float_dev=devS, identity_dev=dev_id,
                         trQL_exact_eq_2K=bool(trQL_ex == trQL_th),
                         trQL=str(trQL_ex), twoK=str(trQL_th)))
    out["sections"]["finite_g_riccati"] = recs
    return ok


def section_null_vectors(ok, out):
    print("== Section B: null-vector closed forms (L0/L1) ==")
    cells = [("1,1,1", (1, 1, 1), (1, 1)), ("2,1,0.5", (2, 1, 0.5), (1, 1)),
             ("1,2,4", (1, 2, 4), (1, 1)), ("genc", (2, 1, 0.5), (0.5, 2)),
             ("newc", (1, 1, 1), (2, 2)), ("4,1,4", (4, 1, 4), (1, 1))]
    recs = []
    for name, rates, coups in cells:
        a1, a2, a3 = rates
        c2, c3 = coups
        gstar = Fraction(a1 * a2 * a3)
        hstar = gstar / Fraction(c2 * c3)
        v = V_closed(a1, a2, a3, c2, c3)
        vt = VT_closed(a1, a2, a3, c2, c3)
        okB = True
        for frac in (F1 / 2, Fraction(3, 4)):
            h = hstar * frac
            A = [[-Fraction(a1), F0, h], [Fraction(c2), -Fraction(a2), F0],
                 [F0, Fraction(c3), -Fraction(a3)]]
            Av = [sum(A[i][k] * v[k] for k in range(3)) for i in range(3)]
            want = (h * Fraction(c2 * c3) - gstar)
            okB &= Av[0] == want and Av[1] == 0 and Av[2] == 0
        Astar = Astar_exact(a1, a2, a3, c2, c3)
        Gstar = [[-x for x in r] for r in Astar]
        Av = [sum(Astar[i][k] * v[k] for k in range(3)) for i in range(3)]
        Gtv = [sum(Gstar[k][i] * vt[k] for k in range(3)) for i in range(3)]
        okB &= is_zero_1(Av) and is_zero_1(Gtv)
        ok &= okB
        print(f"  [{name}] closed v/vtil + A(h)v law: {'PASS' if okB else 'FAIL'}")
        recs.append(dict(name=name, ok=okB))
    out["sections"]["null_vectors"] = recs
    return ok


def is_zero_1(x):
    return all(t == 0 for t in x)


def interp_D_N(a1, a2, a3, c2, c3, s1, s2, s3):
    """Exact interpolation of D(h) = det M and N_ij = D*S_ij at 7 rational
    nodes, with a non-node consistency check. Returns (D_coef, N_coef,
    hstar)."""
    gstar = Fraction(a1 * a2 * a3)
    hstar = gstar / Fraction(c2 * c3)
    pts = [hstar * (10 - i) / 10 for i in range(1, 8)]
    D_vals, N_vals = [], {k: [] for k in COORDS}
    for hp in pts:
        Mp = M_general(a1, a2, a3, c2, c3, hp, s1, s2, s3)
        Sx = lh.solve6(Mp, bvec_general(s1, s2, s3))
        Sx = [[Sx[0], Sx[1], Sx[2]], [Sx[1], Sx[3], Sx[4]],
              [Sx[2], Sx[4], Sx[5]]]
        Dv = lh.det_exact(Mp)
        D_vals.append(Dv)
        for (i, j) in COORDS:
            N_vals[(i, j)].append(Dv * Sx[i][j])
    D_coef = lh.poly_interp(pts, D_vals)
    N_coef = {k: lh.poly_interp(pts, N_vals[k]) for k in COORDS}
    hc = hstar / 2
    Mc = M_general(a1, a2, a3, c2, c3, hc, s1, s2, s3)
    sc = lh.solve6(Mc, bvec_general(s1, s2, s3))
    Sc = [[sc[0], sc[1], sc[2]], [sc[1], sc[3], sc[4]],
          [sc[2], sc[4], sc[5]]]
    Dc = lh.det_exact(Mc)
    assert lh.poly_eval(D_coef, hc) == Dc, "D interpolation consistency"
    for (i, j) in COORDS:
        assert lh.poly_eval(N_coef[(i, j)], hc) == Dc * Sc[i][j], \
            f"N interpolation consistency {(i, j)}"
    return D_coef, N_coef, hstar


def section_kappa_law(ok, out):
    print("== Section C: the kappa closed law (L6) + det-slope law (L5) ==")
    cells = [("1,1,1", (1, 1, 1), (1, 1), "9"),
             ("2,1,0.5", (2, 1, 0.5), (1, 1), "63/2"),
             ("1,2,4", (1, 2, 4), (1, 1), "42"),
             ("genc (2,1,0.5; c=.5,2)", (2, 1, 0.5), (0.5, 2), "147/2"),
             ("newc (1,1,1; c=2,2)", (1, 1, 1), (2, 2), "63/16"),
             ("fresh (1,1,2)", (1, 1, 2), (1, 1), "12"),
             ("fresh (3,1,3)", (3, 1, 3), (1, 1), "133")]
    recs = []
    for name, rates, coups, want_str in cells:
        a1, a2, a3 = rates
        c2, c3 = coups
        s1 = s2 = s3 = 1
        D_coef, N_coef, hstar = interp_D_N(a1, a2, a3, Fraction(c2),
                                           Fraction(c3), s1, s2, s3)
        v = V_closed(a1, a2, a3, Fraction(c2), Fraction(c3))
        vt = VT_closed(a1, a2, a3, Fraction(c2), Fraction(c3))
        N27 = {k: lh.poly_eval(N_coef[k], hstar) for k in COORDS}
        kap_N = N27[(2, 2)] / (v[2] * v[2])
        rank1 = all(N27[co if co in N27 else (co[1], co[0])]
                    == kap_N * v[co[0]] * v[co[1]]
                    for co in COORDS)
        Dp = lh.poly_eval_d(D_coef, hstar)
        kap_F = -Dp * sum(Fraction(vt[i] * vt[i]) for i in range(3)) \
            / (2 * Fraction(c2 * c3) * Fraction(c2 * c3)
               * sum(vt[i] * v[i] for i in range(3)))
        kap_law = kappa_law(a1, a2, a3, c2, c3, s1, s2, s3)
        dp_want = dp_law(a1, a2, a3, c2, c3)
        want = Fraction(want_str)
        okC = rank1 and kap_N == kap_F == kap_law == want and Dp == dp_want
        ok &= okC
        print(f"  [{name}] kappa N={kap_N} F={kap_F} law={kap_law} "
              f"want={want} | D' {Dp} == law {dp_want}: "
              f"{'PASS' if okC else 'FAIL'}")
        recs.append(dict(name=name, kappa_N=str(kap_N), kappa_F=str(kap_F),
                         kappa_law=str(kap_law), want=want_str,
                         Dp=str(Dp), Dp_law=str(dp_want), ok=okC))
    # regression vs run-#9 lhopital JSON (measured kappa values)
    lhj = json.loads((HERE / "tic-critlimit-lhopital-results.json").read_text())
    regs = []
    for r in lhj["sections"]["cells"]:
        got = Fraction(r["kappa_rank1"])
        want = Fraction(r["sigma_star"])  # placeholder, replaced below
    km = {"(1,3,9)": "143", "(2,2,2)": "126", "(4,1,4)": "297"}
    rate_map = {"(1,3,9)": (1, 3, 9), "(2,2,2)": (2, 2, 2), "(4,1,4)": (4, 1, 4)}
    for nm, kw in km.items():
        a1, a2, a3 = rate_map[nm]
        got = Fraction(next(r["kappa_rank1"] for r in lhj["sections"]["cells"]
                            if r["name"] == nm))
        want = kappa_law(Fraction(a1), Fraction(a2), Fraction(a3), F1, F1, 1, 1, 1)
        okR = (got == want == Fraction(kw))
        ok &= okR
        print(f"  [reg {nm}] kappa JSON {got} == law {want} == {kw}: "
              f"{'PASS' if okR else 'FAIL'}")
        regs.append(dict(name=nm, kappa_json=str(got), kappa_law=str(want),
                         ok=okR))
    out["sections"]["kappa_law"] = recs
    out["sections"]["kappa_regression_vs_run9"] = regs
    return ok


def certify_lambda_star(a1, a2, a3, c2, c3, s1, s2, s3, name):
    """Full exact Lambda* certification at general (c, s) + invariants.
    Returns (ok, record)."""
    ok = True
    a1f, a2f, a3f = float(a1), float(a2), float(a3)
    c2f, c3f = float(c2), float(c3)
    sfl = [float(s1), float(s2), float(s3)]
    gstar = a1 * a2 * a3
    hstar = Fraction(gstar) / Fraction(c2 * c3)
    AstarF = A_of_h(a1, a2, a3, c2, c3, hstar)
    Astar_c = Astar_exact(a1, a2, a3, Fraction(c2), Fraction(c3))
    vF = V_closed(a1, a2, a3, Fraction(c2), Fraction(c3))

    sig_direct = []
    Lam_refit, ric_resid = p2.refit_lam_star(
        lambda rel: p1.A_loop(a1f, a2f, a3f, c2f, c3f,
                              rel * float(hstar)), sfl, sig_direct)
    # refit residual is Q=I-convention (p1.limit_riccati_residual); gate it
    # ONLY on the Q-proportional-to-I slice. At general s the float refit is
    # a seed, the EXACT route (interp + L'Hopital + F_gen) is authoritative.
    q_prop_I = (s1 == s2 == s3)
    if q_prop_I:
        ok &= ric_resid < 1e-2

    D_coef, N_coef, _ = interp_D_N(a1, a2, a3, Fraction(c2), Fraction(c3),
                                   s1, s2, s3)
    Dp = lh.poly_eval_d(D_coef, hstar)
    N27 = {k: lh.poly_eval(N_coef[k], hstar) for k in COORDS}
    kap = N27[(2, 2)] / (vF[2] * vF[2])
    rank1 = all(N27[co if co in N27 else (co[1], co[0])]
                == kap * vF[co[0]] * vF[co[1]] for co in COORDS)
    detN_poly = lh.det3poly([[N_coef[(0, 0)], N_coef[(0, 1)], N_coef[(0, 2)]],
                             [N_coef[(0, 1)], N_coef[(1, 1)], N_coef[(1, 2)]],
                             [N_coef[(0, 2)], N_coef[(1, 2)], N_coef[(2, 2)]]])
    detNpp = lh.poly_eval_d2(detN_poly, hstar)
    adjN_poly = lh.adj3poly([[N_coef[(0, 0)], N_coef[(0, 1)], N_coef[(0, 2)]],
                             [N_coef[(0, 1)], N_coef[(1, 1)], N_coef[(1, 2)]],
                             [N_coef[(0, 2)], N_coef[(1, 2)], N_coef[(2, 2)]]])
    adjNp = [[lh.poly_eval_d(adjN_poly[i][j], hstar) for j in range(3)]
             for i in range(3)]
    Lam = [[Dp * adjNp[i][j] / (detNpp / 2) for j in range(3)]
           for i in range(3)]
    Qd = [[Fraction(s1 * s1), F0, F0], [F0, Fraction(s2 * s2), F0],
          [F0, F0, Fraction(s3 * s3)]]
    ric_exact = is_zero(F_gen(Lam, Astar_c, Qd))
    ansatz = all(sum(Lam[i][k] * vF[k] for k in range(3)) == 0 for i in range(3))
    sym_e = all(Lam[i][j] == Lam[j][i] for i in range(3) for j in range(3))
    ok &= rank1 and Dp != 0 and detNpp != 0 and ric_exact and ansatz and sym_e
    if not ric_exact:
        print(f"[{name}] EXACT RICCATI (general Q) FAILED — honest record")
        return ok, dict(name=name, converged=False,
                        Lam=[[str(x) for x in r] for r in Lam])

    Bcols = p2.complement_cols(vF)
    WLW = [[sum(Bcols[k][i] * sum(Lam[k][m] * Bcols[m][j] for m in range(3))
                for k in range(3)) for j in range(2)] for i in range(2)]
    psd = (WLW[0][0] + WLW[1][1] > 0
           and WLW[0][0] * WLW[1][1] - WLW[0][1] * WLW[1][0] > 0)
    trL = Lam[0][0] + Lam[1][1] + Lam[2][2]
    K = a1 + a2 + a3
    Qs = [Fraction(s1 * s1), Fraction(s2 * s2), Fraction(s3 * s3)]
    trQL = sum(Qs[i] * Lam[i][i] for i in range(3))
    Ds = [Fraction(s1 * s1) / 2, Fraction(s2 * s2) / 2, Fraction(s3 * s3) / 2]
    trDL = sum(Ds[i] * Lam[i][i] for i in range(3))
    inv_QL = (trQL == 2 * K)
    inv_DL = (trDL == K)
    trL_2K = (trL == 2 * K)  # expected ONLY at Q ∝ I
    ok &= psd and inv_QL and inv_DL
    # Jacobian nullity (recorded, not asserted; Q=I precedent is 1)
    Jm = []
    for uid in range(6):
        um = p2.unvec6([F1 if k == uid else F0 for k in range(6)])
        Jm.append(p2.sym6(F_jac_gen(um, Lam, Astar_c, Qd)))
    Jd = [[Jm[r][c] for r in range(6)] for c in range(6)]
    nullity = 6 - p2.rank6(Jd)
    # sigma* = Tr(B~C) - K, exact
    Dinv = [[F2 / Fraction(s1 * s1), F0, F0],
            [F0, F2 / Fraction(s2 * s2), F0],
            [F0, F0, F2 / Fraction(s3 * s3)]]
    Bm = mmul(mmul(mtrans(Astar_c), Dinv), Astar_c)
    BC = [[sum(Bcols[k][i] * sum(Bm[k][m] * Bcols[m][j] for m in range(3))
               for k in range(3)) for j in range(2)] for i in range(2)]
    dW = WLW[0][0] * WLW[1][1] - WLW[0][1] * WLW[1][0]
    Cinv = [[WLW[1][1] / dW, -WLW[0][1] / dW],
            [-WLW[1][0] / dW, WLW[0][0] / dW]]
    T1v = sum(BC[i][k] * Cinv[k][i] for i in range(2) for k in range(2))
    sig = T1v - K
    fd = abs(float(sig) - sig_direct[0])
    ok &= fd < 1e-5
    print(f"[{name}] sigma* = {sig} = {float(sig):.9f} (float direct "
          f"{sig_direct[0]:.7f}, dev {fd:.1e})")
    print(f"[{name}] Tr(Q L*) = {trQL} vs 2K {2 * K}: "
          f"{inv_QL} | Tr(D L*) = {trDL} vs K {K}: {inv_DL} | "
          f"Tr(L*) = {trL} vs 2K: {trL_2K} (Q-par-I slice only) | "
          f"kappa {kap} | nullity {nullity}")
    rec = dict(name=name, sigma_star=str(sig), sigma_float=float(sig),
               float_dev=float(fd), float_direct=sig_direct[0],
               riccati_exact=ric_exact, ansatz_exact=ansatz, sym_exact=sym_e,
               psd=psd, inv_TrQL_2K=inv_QL, inv_TrDL_K=inv_DL,
               TrLam=str(trL), TrLam_eq_2K=trL_2K, kappa=str(kap),
               nullity=nullity, kappa_law=str(kappa_law(
                   Fraction(a1), Fraction(a2), Fraction(a3), Fraction(c2),
                   Fraction(c3), s1, s2, s3)),
               Lambda_star=[[str(x) for x in row] for row in Lam],
               method="interp_lhopital_general_sc")
    return ok, rec


def section_lambda_star_invariants(ok, out):
    print("== Section D: Lambda* + trace invariants (general s/c) ==")
    cells = [("1,1,1 s=1", (1, 1, 1), (1, 1), (1, 1, 1), "1"),
             ("1,1,1 s=(1,2,1)", (1, 1, 1), (1, 1), (1, 2, 1), None),
             ("1,2,4 s=1", (1, 2, 4), (1, 1), (1, 1, 1), "607/49"),
             ("1,2,4 s=(1,2,1)", (1, 2, 4), (1, 1), (1, 2, 1), None),
             ("4,1,4 s=1", (4, 1, 4), (1, 1), (1, 1, 1), "745/24"),
             ("1,1,1 c=(2,2) s=1", (1, 1, 1), (2, 2), (1, 1, 1), None)]
    recs = []
    for name, rates, coups, noises, want_str in cells:
        a1, a2, a3 = rates
        c2, c3 = coups
        s1, s2, s3 = noises
        okr, rec = certify_lambda_star(Fraction(a1), Fraction(a2),
                                       Fraction(a3), Fraction(c2),
                                       Fraction(c3), Fraction(s1),
                                       Fraction(s2), Fraction(s3), name)
        ok &= okr
        if want_str is not None and rec.get("sigma_star"):
            m = rec["sigma_star"] == want_str
            ok &= m
            print(f"  [{name}] sigma* == {want_str}: {m}")
            rec["want"] = want_str
            rec["exact_match"] = m
        recs.append(rec)
    out["sections"]["lambda_star_invariants"] = recs
    return ok


def main():
    ok = True
    out = {"sections": {}}

    g0 = t3.corner2_standalone(1.0, 1.0, 1.0, 0.5)
    assert abs(g0 - 1.88774) < 2e-3, "convention drift"
    print(f"locked-constant guard: {g0:.4f} OK")

    ok = section_finite_g_riccati(ok, out)
    ok = section_null_vectors(ok, out)
    ok = section_kappa_law(ok, out)
    ok = section_lambda_star_invariants(ok, out)

    verdict = "OK" if ok else "CHECKS_FAILED"
    OUT_JSON.write_text(json.dumps(out, indent=1, default=str))
    print(f"\n{verdict} — saved {OUT_JSON}")
    if not ok:
        raise SystemExit(1)


if __name__ == "__main__":
    main()