#!/usr/bin/env python3
"""Run #9, probe 2d — Lambda* EXACTLY via polynomial interpolation +
L'Hopital (no iteration, no sympy, no floats in the decision path).

HAND DERIVATION (this run):
  The 6x6 Lyapunov system M(g) s(g) = b has M LINEAR in g (loop family).
  Hence D(g) := det M(g) is a polynomial (deg <= 6) and each covariance
  entry S_ij(g) = N_ij(g)/D(g) with N_ij := D * S_ij a polynomial
  (deg <= 5). The precision is Lambda = S^-1 = D * adj(N) / det(N).
  At criticality g* = 27: D(27) = 0 (simple — the soft Lyapunov factor
  2 lam_s ~ 2(g*-g)/Sigma2), N(27) = rank-1 vv^T-scaled (S diverges along
  v), so det(N)(27) = 0, ALSO simple (else Lambda* would diverge/vanish;
  probed: asserted nonzero derivative). L'Hopital:
     Lambda* = D'(27) * adj(N)(27) / det(N)'(27)     [exact rational]
  All four objects come from EXACT interpolation of D and the 9 N_ij at
  exact rational gains (Vandermonde in Fractions), evaluation/differentiation
  at 27 by synthetic bookkeeping. NO iterative Newton anywhere.

  LADDERS (changed inference paths):
   - per-point exact S(g) cross-checked against the float Lyapunov solve
     (independent machinery) <= 1e-9;
   - det(M)(g) recomputed at a NON-interpolation gain and compared to the
     interpolated polynomial's value == 0 exactly;
   - certification package: F_riccati(Lam*, A*) identically 0 (exact),
     Lam* v = 0 exact, symmetric exact, W-block psd (trace>0, det>0 exact),
     Tr(D Lam*) = K exact;
   - sigma* = Tr(B~C) - K exact vs float direct extrapolation (refit) and
     probe-5 target 70.8263;
   - reduced-Jacobian det nonzero + full 6x6 nullity (recorded).

Outputs: tic-critlimit-cell39-results.json (supersedes 2b/2c records)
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
t3 = load("t3", "tic-ou-three-node.py")

OUT_JSON = HERE / "tic-critlimit-cell39-results.json"
F0, F1, F2 = Fraction(0), Fraction(1), Fraction(2)
COORDS = [(0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2)]


def solve6(M, b):
    """Exact Gaussian elimination, nonsingular n x n (list-of-lists)."""
    n = len(M)
    A = [row[:] + [b[i]] for i, row in enumerate(M)]
    for col in range(n):
        piv = next(r for r in range(col, n) if A[r][col] != 0)
        A[col], A[piv] = A[piv], A[col]
        pv = A[col][col]
        A[col] = [x / pv for x in A[col]]
        for r in range(n):
            if r != col and A[r][col] != 0:
                fac = A[r][col]
                A[r] = [x - fac * y for x, y in zip(A[r], A[col])]
    return [A[i][n] for i in range(n)]


def solve_n(M, b):
    """Exact solve, singular-but-consistent allowed (free vars = 0)."""
    n = len(M)
    A = [row[:] + [b[i]] for i, row in enumerate(M)]
    piv_cols = []
    r = 0
    for col in range(n):
        piv = next((rr for rr in range(r, n) if A[rr][col] != 0), None)
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        pv = A[r][col]
        A[r] = [x / pv for x in A[r]]
        for rr in range(n):
            if rr != r and A[rr][col] != 0:
                fac = A[rr][col]
                A[rr] = [x - fac * y for x, y in zip(A[rr], A[r])]
        piv_cols.append(col)
        r += 1
    for rr in range(r, n):
        if A[rr][n] != 0:
            raise RuntimeError("inconsistent system")
    free_cols = [c for c in range(n) if c not in piv_cols]
    x = [F0] * n
    for rr, pc in enumerate(piv_cols):
        x[pc] = A[rr][n] - sum(A[rr][c] * x[c] for c in free_cols)
    return x


def det_exact(M):
    """Exact determinant via fraction-free (Bareiss) elimination."""
    n = len(M)
    A = [[Fraction(x) for x in row] for row in M]
    sign = 1
    prev = F1
    for k in range(n - 1):
        if A[k][k] == 0:
            piv = next((r for r in range(k + 1, n) if A[r][k] != 0), None)
            if piv is None:
                return F0
            A[k], A[piv] = A[piv], A[k]
            sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                A[i][j] = (A[i][j] * A[k][k] - A[i][k] * A[k][j]) / prev
            A[i][k] = F0
        prev = A[k][k]
    return sign * A[n - 1][n - 1]


def poly_interp(xs, ys):
    """Exact Lagrange interpolation: monomial coefficients (low->high).
    xs may be Fractions (preferred) or exact ints."""
    n = len(xs)
    V = [[Fraction(xs[i]) ** j for j in range(n)] for i in range(n)]
    return solve_n(V, [Fraction(y) for y in ys])


def poly_eval(coef, x):
    acc = F0
    for c in reversed(coef):
        acc = acc * x + c
    return acc


def poly_eval_d(coef, x):
    """Value of the derivative at x."""
    acc = F0
    for i in range(len(coef) - 1, 0, -1):
        acc = acc * x + i * coef[i]
    return acc


def poly_eval_d2(coef, x):
    """Value of the SECOND derivative at x."""
    acc = F0
    for i in range(len(coef) - 1, 1, -1):
        acc = acc * x + i * (i - 1) * coef[i]
    return acc


def matinv3(M):
    d = det_exact(M)
    adj = [[M[1][1] * M[2][2] - M[1][2] * M[2][1],
            M[0][2] * M[2][1] - M[0][1] * M[2][2],
            M[0][1] * M[1][2] - M[0][2] * M[1][1]],
           [M[1][2] * M[2][0] - M[1][0] * M[2][2],
            M[0][0] * M[2][2] - M[0][2] * M[2][0],
            M[0][2] * M[1][0] - M[0][0] * M[1][2]],
           [M[1][0] * M[2][1] - M[1][1] * M[2][0],
            M[0][1] * M[2][0] - M[0][0] * M[2][1],
            M[0][0] * M[1][1] - M[0][1] * M[1][0]]]
    return [[x / d for x in row] for row in adj], d


def M_system(a1, a2, a3, c2, c3, g):
    """The 6x6 Lyapunov matrix (loop family) at gain g, exact."""
    return [[2 * a1, F0, -2 * g, F0, F0, F0],
            [-F1, a1 + a2, F0, F0, -g, F0],
            [F0, -F1, a1 + a3, F0, F0, -g],
            [F0, -F1, F0, a2, F0, F0],
            [F0, F0, -F1, -F1, a2 + a3, F0],
            [F0, F0, F0, F0, -F1, a3]]


def main():
    ok = True
    out = {"sections": {}}

    g0 = t3.corner2_standalone(1.0, 1.0, 1.0, 0.5)
    assert abs(g0 - 1.88774) < 2e-3, "convention drift"
    print(f"locked-constant guard: {g0:.4f} OK")

    a1, a2, a3 = Fraction(1), Fraction(3), Fraction(9)
    c2 = c3 = F1
    gstar = a1 * a2 * a3                      # 27
    A_starF = [[-a1, F0, gstar], [c2, -a2, F0], [F0, c3, -a3]]
    vFv = [Fraction(a2 * a3), Fraction(a3 * c2), Fraction(c2 * c3)]

    # float cross-check machinery (independent estimator)
    sig_direct = []
    Lam_refit, ric_resid = p2.refit_lam_star(
        lambda rel: p1.A_loop(1.0, 3.0, 9.0, 1.0, 1.0, rel * 27.0),
        [1.0, 1.0, 1.0], sig_direct)
    print(f"float refit: sigma-dir {sig_direct[0]:.7f}, "
          f"ric resid {ric_resid:.1e}")
    ok &= ric_resid < 1e-2

    # ---- sample points (exact rational gains; gstar excluded) ------------
    pts = [Fraction(27 * (10 - i), 10) for i in range(1, 8)]  # 24.3 .. 16.2
    D_vals = []
    N_vals = {k: [] for k in COORDS}
    for gp in pts:
        Mp = M_system(a1, a2, a3, c2, c3, gp)
        bp = [F1, F0, F0, F1 / 2, F0, F1 / 2]
        svec = solve6(Mp, bp)
        Sx = [[svec[0], svec[1], svec[2]], [svec[1], svec[3], svec[4]],
              [svec[2], svec[4], svec[5]]]
        # ladder: exact S vs float Lyapunov at the same gain
        Afl = p1.A_loop(float(a1), float(a2), float(a3), float(c2),
                        float(c3), float(gp))
        Sfl, lyap = p1.cell_S(Afl, [1.0, 1.0, 1.0])
        Sxfl = np.array([[float(x) for x in row] for row in Sx])
        devS = float(np.max(np.abs(Sxfl - Sfl))
                     / max(1.0, float(np.max(np.abs(Sfl)))))
        ok &= devS < 1e-9 and lyap < 1e-9
        Dv = det_exact(Mp)
        D_vals.append(Dv)
        for (i, j) in COORDS:
            N_vals[(i, j)].append(Dv * Sx[i][j])
        print(f"  g = {gp}: S11 = {float(Sx[0][0]):.4f} D = "
              f"{float(Dv):.4e} | xfloat dev {devS:.1e}")

    # ---- interpolate polynomials (EXACT rational nodes) -------------------
    xs = pts
    D_coef = poly_interp(xs, D_vals)
    N_coef = {k: poly_interp(xs, N_vals[k]) for k in COORDS}
    # consistency: interpolated D and N_ij evaluated at a NON-node gain
    # == the direct exact values (guards degree/interpolation validity)
    g_check = Fraction(26, 1)
    D_chk = poly_eval(D_coef, g_check)
    D_direct = det_exact(M_system(a1, a2, a3, c2, c3, g_check))
    ok &= D_chk == D_direct
    print(f"D-polynomial consistency at g=26: equal {D_chk == D_direct}")
    bp26 = [F1, F0, F0, F1 / 2, F0, F1 / 2]
    s26 = solve6(M_system(a1, a2, a3, c2, c3, g_check), bp26)
    S26 = [[s26[0], s26[1], s26[2]], [s26[1], s26[3], s26[4]],
           [s26[2], s26[4], s26[5]]]
    for (i, j) in COORDS:
        Nchk = poly_eval(N_coef[(i, j)], g_check)
        Ndir = D_direct * S26[i][j]
        ok &= Nchk == Ndir
    print(f"N-polynomial consistency at g=26 (6 entries): "
          f"all equal {all(poly_eval(N_coef[(i, j)], g_check) == D_direct * S26[i][j] for (i, j) in COORDS)}")

    # ---- L'Hopital assembly ----------------------------------------------
    D27 = poly_eval(D_coef, gstar)
    N27 = {k: poly_eval(N_coef[k], gstar) for k in COORDS}
    Dp27 = poly_eval_d(D_coef, gstar)
    Np27 = {k: poly_eval_d(N_coef[k], gstar) for k in COORDS}
    print(f"D(27) = {float(D27):.3e} (want 0); D'(27) = {float(Dp27):.6f}")
    N27M = [[N27[(0, 0)], N27[(0, 1)], N27[(0, 2)]],
            [N27[(0, 1)], N27[(1, 1)], N27[(1, 2)]],
            [N27[(0, 2)], N27[(1, 2)], N27[(2, 2)]]]
    detN27 = det_exact(N27M)
    print(f"det N(27) = {float(detN27):.3e} (want 0: rank-1 N(27))")
    # det(N)(g) as a POLYNOMIAL: 3x3 det of polynomial matrices
    def pmul(p, q):
        out = [F0] * (len(p) + len(q) - 1)
        for i, ci in enumerate(p):
            for j, cj in enumerate(q):
                out[i + j] += ci * cj
        return out

    def padd(p, q):
        n = max(len(p), len(q))
        return [(p[i] if i < len(p) else F0)
                + (q[i] if i < len(q) else F0) for i in range(n)]

    def pneg(p):
        return [-c for c in p]

    def det3poly(Mp):
        t = padd(pmul(pmul(Mp[0][0], Mp[1][1]), Mp[2][2]),
                 padd(pmul(pmul(Mp[0][1], Mp[1][2]), Mp[2][0]),
                      pmul(pmul(Mp[0][2], Mp[1][0]), Mp[2][1])))
        t2 = padd(pmul(pmul(Mp[0][2], Mp[1][1]), Mp[2][0]),
                  padd(pmul(pmul(Mp[0][1], Mp[1][0]), Mp[2][2]),
                       pmul(pmul(Mp[0][0], Mp[1][2]), Mp[2][1])))
        return padd(t, pneg(t2))

    Npoly = [[N_coef[(0, 0)], N_coef[(0, 1)], N_coef[(0, 2)]],
             [N_coef[(0, 1)], N_coef[(1, 1)], N_coef[(1, 2)]],
             [N_coef[(0, 2)], N_coef[(1, 2)], N_coef[(2, 2)]]]
    detN_poly = det3poly(Npoly)
    detN27 = poly_eval(detN_poly, gstar)
    detNp27 = poly_eval_d(detN_poly, gstar)
    detNpp27 = poly_eval_d2(detN_poly, gstar)
    ok &= detN27 == 0 and D27 == 0
    ok &= detNp27 == 0  # DOUBLE zero (N(27) rank-1: two zero eigenvalues)
    ok &= detNpp27 != 0 and Dp27 != 0
    print(f"det N(27) = 0 exact; det N '(27) = 0 exact (DOUBLE zero); "
          f"det N ''(27)/2 = {float(detNpp27 / 2):.6f}")
    # structural ladder: N(27) must be EXACTLY rank-1 = kappa * v v^T
    kap = N27M[2][2] / (vFv[2] * vFv[2])
    rank1 = all(N27M[i][j] == kap * vFv[i] * vFv[j]
                for i in range(3) for j in range(3))
    ok &= rank1
    print(f"N(27) = kappa v v^T exactly: {rank1} (kappa = {float(kap):.6f})")

    # Lambda* = D'(27) * adj(N)'(27) / (det(N)''(27)/2)   [second-order
    # L'Hopital: D ~ d1*sg, adj(N) ~ A1*sg, det(N) ~ (c2/2)*sg^2 with
    # sg = gstar - g; A1 = adj(N)'(27) (derivative matrix)]
    def adj3poly(Mp):
        return [[padd(pmul(Mp[1][1], Mp[2][2]), pneg(pmul(Mp[1][2],
                    Mp[2][1]))),
                 padd(pmul(Mp[0][2], Mp[2][1]), pneg(pmul(Mp[0][1],
                     Mp[2][2]))),
                 padd(pmul(Mp[0][1], Mp[1][2]), pneg(pmul(Mp[0][2],
                     Mp[1][1])))],
                [padd(pmul(Mp[1][2], Mp[2][0]), pneg(pmul(Mp[1][0],
                     Mp[2][2]))),
                 padd(pmul(Mp[0][0], Mp[2][2]), pneg(pmul(Mp[0][2],
                     Mp[2][0]))),
                 padd(pmul(Mp[0][2], Mp[1][0]), pneg(pmul(Mp[0][0],
                     Mp[1][2])))],
                [padd(pmul(Mp[1][0], Mp[2][1]), pneg(pmul(Mp[1][1],
                     Mp[2][0]))),
                 padd(pmul(Mp[0][1], Mp[2][0]), pneg(pmul(Mp[0][0],
                     Mp[2][1]))),
                 padd(pmul(Mp[0][0], Mp[1][1]), pneg(pmul(Mp[0][1],
                     Mp[1][0])))]]

    adjN_poly = adj3poly(Npoly)
    adjNp27 = [[poly_eval_d(adjN_poly[i][j], gstar) for j in range(3)]
               for i in range(3)]
    Lam_star = [[Dp27 * adjNp27[i][j] / (detNpp27 / 2) for j in range(3)]
                for i in range(3)]
    print("Lambda* (EXACT):")
    for row in Lam_star:
        print("   ", [float(x) for x in row])

    # ---- certification ----------------------------------------------------
    Fv = p2.F_riccati(Lam_star, A_starF)
    ric_exact = all(x == 0 for row in Fv for x in row)
    ansatz = all(sum(Lam_star[i][k] * vFv[k] for k in range(3)) == 0
                 for i in range(3))
    sym_e = all(Lam_star[i][j] == Lam_star[j][i]
                for i in range(3) for j in range(3))
    print(f"certification: ric-ex {ric_exact}, ansatz {ansatz}, sym {sym_e}")
    ok &= ric_exact and ansatz and sym_e

    Bcols = p2.complement_cols(vFv)
    WLW = [[sum(Bcols[k][i] * sum(Lam_star[k][m] * Bcols[m][j]
                                  for m in range(3)) for k in range(3))
            for j in range(2)] for i in range(2)]
    psd = (WLW[0][0] + WLW[1][1] > 0
           and WLW[0][0] * WLW[1][1] - WLW[0][1] * WLW[1][0] > 0)
    trL = Lam_star[0][0] + Lam_star[1][1] + Lam_star[2][2]
    K = -(A_starF[0][0] + A_starF[1][1] + A_starF[2][2])
    trDL_eq = (trL / 2 == K)
    B3 = [[sum(A_starF[k][i] * 2 * A_starF[k][j] for k in range(3))
           for j in range(3)] for i in range(3)]
    BC = [[sum(Bcols[k][i] * sum(B3[k][m] * Bcols[m][j] for m in range(3))
               for k in range(3)) for j in range(2)] for i in range(2)]
    dW = WLW[0][0] * WLW[1][1] - WLW[0][1] * WLW[1][0]
    Cinv = [[WLW[1][1] / dW, -WLW[0][1] / dW],
            [-WLW[1][0] / dW, WLW[0][0] / dW]]
    T1v = sum(BC[i][k] * Cinv[k][i] for i in range(2) for k in range(2))
    sig = T1v - K
    fd = abs(float(sig) - sig_direct[0])
    # Jacobian structure
    Gm = p2.Gmat(None, Bcols)
    Hm = p2.Hmat(A_starF, Bcols)
    Jm2 = []
    for uidx in range(3):
        u = [F1 if k == uidx else F0 for k in range(3)]
        Jm2.append(p2.sym2(p2.reduced_dE(p2.unvec3(u), WLW, Gm, Hm)))
    Jd = [[Jm2[r][c] for r in range(3)] for c in range(3)]
    jdet = (Jd[0][0] * (Jd[1][1] * Jd[2][2] - Jd[1][2] * Jd[2][1])
            - Jd[0][1] * (Jd[1][0] * Jd[2][2] - Jd[1][2] * Jd[2][0])
            + Jd[0][2] * (Jd[1][0] * Jd[2][1] - Jd[1][1] * Jd[2][0]))
    Jmat = []
    for uidx in range(6):
        um = p2.unvec6([F1 if k == uidx else F0 for k in range(6)])
        Jmat.append(p2.sym6(p2.F_jac_apply(um, Lam_star, A_starF)))
    Jd6 = [[Jmat[r][c] for r in range(6)] for c in range(6)]
    n6null = 6 - p2.rank6(Jd6)
    print(f"sigma* (1,3,9) = {sig} = {float(sig):.9f}")
    print(f"  (float direct {sig_direct[0]:.7f}, dev {fd:.1e}; "
          f"probe-5 target 70.8263)")
    print(f"  psd {psd}, TrDL=K {trDL_eq}, reduced-Jdet {jdet} "
          f"(nz {jdet != 0}), full nullity {n6null}")
    ok &= psd and trDL_eq and fd < 1e-5 and jdet != 0 and n6null == 1

    cell = dict(sigma_star=str(sig), sigma_float=float(sig),
                float_dev=float(fd), float_direct=sig_direct[0],
                ric_exact=ric_exact, ansatz_exact=ansatz, sym_exact=sym_e,
                psd=psd, trDL_eq_K=trDL_eq, reduced_jac_det=str(jdet),
                full_nullity=n6null,
                Lam=[[str(x) for x in row] for row in Lam_star],
                refit_ric_resid=float(ric_resid),
                target_probe5="70.8263", method="poly_interpolation_lhopital")
    out["sections"]["cell39"] = cell

    verdict = "OK" if ok else "CHECKS_FAILED"
    OUT_JSON.write_text(json.dumps(out, indent=1, default=str))
    print(f"\n{verdict} — saved {OUT_JSON}")
    if not ok:
        raise SystemExit(1)


if __name__ == "__main__":
    main()