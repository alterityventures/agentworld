#!/usr/bin/env python3
"""Run #9, probe 2 — EXACT-FRACTION CERTIFICATION of sigma*(a-triple; cycle).

Probe 1 (tic-critlimit-exact) established (7 cells, incl. circulant):
  sigma* = Tr(B~ C) - K  with  B~ = W^T A*^T D^-1 A* W,  C = (W^T Lam* W)^-1,
  Lam* = lim_{g->g*} S^-1 (rank 2, Lam* v = 0, limit-Riccati
  Lam* A* + A*^T Lam* + Lam*^2 = 0),  Tr(D Lam*) = K,  v = (a2a3, a3c2, c2c3).
Probe 2 certifies EXACTLY, no iteration:
  (a) SNAP Lam* from probe-1's extrapolation via Fraction.limit_denominator
      (extrapolation error ~1e-9 << 1/(2q^2) for q <= ~2e4; snaps tried at
      decreasing radii before declaring failure);
  (b) EXACT checks in Fractions: F = Lam* A* + A*^T Lam* + Lam*^2 must be
      IDENTICALLY 0, plus Lam* v = 0 exact, symmetric, 2x2 W-block psd
      (trace > 0, det > 0), Tr(D Lam*) = K exact;
  (c) sigma* = Tr(B~C) - K as an EXACT rational; asserted equals the float
      direct extrapolation (<= 1e-6) and hand-rationals where predicted:
      (1,1,1): 1, (2,1,0.5): 47/49, (1,2,4): 607/49, (2,2,2): 121/8,
      gen-c (2,1,0.5,c=(0.5,2)): 11/4;
  (d) full-space Jacobian nullity at Lam* (measured exact, recorded per
      cell): the limit-Riccati's 6x6 Jacobian is SINGULAR — the
      soft-projector direction (1^T A* = 0 => dF(P_v) = 0; the branch
      deformation lives along vv^T, outside the rank-2 ansatz;
      second-order isolation);
  (e) NEW CELL (HANDOFF #3): (4,1,4) slice — the pair-mode-carried
      explosion — certified and decomposed (T1lim, K), premium vs chain.

A failed snap (wrong rational) produces a nonzero exact residual — detection
is built in. Outputs: tic-critlimit-fractions-results.json
"""
import json
import sys
from fractions import Fraction
import importlib.util
from pathlib import Path

import numpy as np

sys.set_int_max_str_digits(200000)

HERE = Path(__file__).resolve().parent


def load(name, fname):
    spec = importlib.util.spec_from_file_location(name, str(HERE / fname))
    assert spec is not None and spec.loader is not None
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


p1 = load("p1", "tic-critlimit-exact.py")
t3 = load("t3", "tic-ou-three-node.py")

OUT_JSON = HERE / "tic-critlimit-fractions-results.json"

F0 = Fraction(0)
F1 = Fraction(1)
F2 = Fraction(2)


def matF(rows):
    return [[Fraction(x) for x in r] for r in rows]


def madd(A, B):
    return [[A[i][j] + B[i][j] for j in range(3)] for i in range(3)]


def mmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3)]
            for i in range(3)]


def mtrans(A):
    return [[A[j][i] for j in range(3)] for i in range(3)]


def sym6(M):
    return [M[0][0], M[0][1], M[0][2], M[1][1], M[1][2], M[2][2]]


def unvec6(v):
    return [[v[0], v[1], v[2]], [v[1], v[3], v[4]], [v[2], v[4], v[5]]]


def F_riccati(Lam, A):
    """Limit-Riccati residual: Lam A + A^T Lam + Lam^2 = 0."""
    return madd(madd(mmul(Lam, A), mmul(mtrans(A), Lam)), mmul(Lam, Lam))


def F_jac_apply(Del, Lam, A):
    """dF at Lam applied to symmetric Del."""
    lin = madd(mmul(Del, A), mmul(mtrans(A), Del))
    quad = madd(mmul(Del, Lam), mmul(Lam, Del))
    return madd(lin, quad)


def rank6(Jd):
    """Exact row-reduce rank of a 6x6 Fraction matrix."""
    A = [row[:] for row in Jd]
    r = 0
    for col in range(6):
        piv = next((rr for rr in range(r, 6) if A[rr][col] != 0), None)
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        pv = A[r][col]
        A[r] = [x / pv for x in A[r]]
        for rr in range(6):
            if rr != r and A[rr][col] != 0:
                fac = A[rr][col]
                A[rr] = [x - fac * y for x, y in zip(A[rr], A[r])]
        r += 1
    return r


def complement_cols(v):
    """Rational basis of v-perp: two exact columns."""
    v1, v2, v3 = v
    return [[-v2, F0], [v1, -v3], [F0, v2]]


def refit_lam_star(A_of, s_list, sigs_out):
    """4-pt cubic refit of Lambda* and sigma-direct (per-entry Lagrange at
    Delta = 0 over geometric nodes; Lagrange weights O(1) -> machine-level
    extrapolation error, enabling snaps up to q ~ 1e7).
    Returns (Lam_numpy, Ric_resid_float) — the residual is the honesty
    diagnostic; snapped candidates that pass the EXACT Riccati are certified;
    snapped candidates that FAIL it are refutation data, never cleaned up."""
    rels = (0.99999, 0.999999, 0.9999999, 0.99999999)
    deltas = []
    Ls = []
    sigs = []
    for rel in rels:
        A = A_of(rel)
        S, lyap = p1.cell_S(A, s_list)
        assert lyap < 1e-6
        deltas.append(-float(np.linalg.det(A)))
        Ls.append(np.linalg.inv(S))
        sg, _, _, _ = p1.sigma_parts(A, S, s_list)
        sigs.append(sg)
    Vd = [[1.0, d, d * d, d ** 3] for d in deltas]
    Vm = np.array(Vd)
    Lam = np.zeros((3, 3))
    for i in range(3):
        for j in range(3):
            y = np.array([Ls[k][i, j] for k in range(4)])
            coef = np.linalg.solve(Vm, y)
            Lam[i, j] = coef[0]
    coef = np.linalg.solve(Vm, np.array(sigs))
    sigs_out.append(float(coef[0]))
    resid = p1.limit_riccati_residual(
        p1.A_star_from(A_of, deltas, s_list), Lam)
    return Lam, resid


def run_cert(name, A_starF, vF, seed_float, refit=None):
    """Certify: snap -> exact Riccati zero -> exact sigma*."""
    ok = True
    A = A_starF
    Bcols = complement_cols(vF)

    def den_max(Lam):
        return max(x.denominator for row in Lam for x in row)

    sources = [seed_float] if refit is None else [refit, seed_float]
    Lam = None
    ric_exact = False
    snaps_tried = 0
    used_source = 0
    route = "snap"
    for si, src in enumerate(sources):
        for qmax in (10 ** 8, 10 ** 5, 10 ** 4, 10 ** 3, 500):
            snaps_tried += 1
            cand = [[Fraction(float(x)).limit_denominator(qmax) for x in row]
                    for row in src]
            Fv = F_riccati(cand, A)
            if all(x == 0 for row in Fv for x in row):
                Lam = cand
                ric_exact = True
                used_source = si
                break
        if ric_exact:
            break
    # FALLBACK: exact Newton on the REDUCED Riccati (rational complement).
    # Only reached when every snap failed — i.e. the float Lambda* was too
    # coarse for snap recognition. Solves E(C) = W^T F_ric W = 0 exactly.
    if not ric_exact:
        route = "reduced_newton"
        src = sources[used_source] if sources else seed_float
        C = snap_seed_C(src, Bcols)
        for _ in range(30):
            Ev = sym2(reduced_E(C, Gmat(A, Bcols), Hmat(A, Bcols)))
            if all(x == 0 for x in Ev):
                ric_exact = True
                break
            Jm = []
            for uidx in range(3):
                u = [F1 if k == uidx else F0 for k in range(3)]
                Jm.append(sym2(reduced_dE(unvec3(u), C,
                                          Gmat(A, Bcols), Hmat(A, Bcols))))
            Jt = [[Jm[r][c] for r in range(3)] for c in range(3)]
            step = solveN(Jt, [-x for x in Ev], 3)
            C = unvec3([x + y for x, y in zip(sym2(C), step)])
            if max(x.denominator for x in sym2(C)) > 10 ** 12:
                raise RuntimeError(f"{name}: reduced Newton diverged")
        Lam = rebuild_Lam(C, Bcols)
    ok &= ric_exact
    vprod = [sum(Lam[i][k] * vF[k] for k in range(3)) for i in range(3)]
    ansatz = all(x == 0 for x in vprod)
    ok &= ansatz
    sym_exact = all(Lam[i][j] == Lam[j][i]
                    for i in range(3) for j in range(3))
    ok &= sym_exact
    WLW = [[sum(Bcols[k][i] * sum(Lam[k][m] * Bcols[m][j] for m in range(3))
                for k in range(3)) for j in range(2)] for i in range(2)]
    trC = WLW[0][0] + WLW[1][1]
    detC = WLW[0][0] * WLW[1][1] - WLW[0][1] * WLW[1][0]
    psd = trC > 0 and detC > 0
    ok &= psd
    Cinv = [[WLW[1][1] / detC, -WLW[0][1] / detC],
            [-WLW[1][0] / detC, WLW[0][0] / detC]]
    # full-space Jacobian nullity (measured exact, recorded)
    Jmat = []
    for uidx in range(6):
        um = unvec6([F1 if k == uidx else F0 for k in range(6)])
        Jmat.append(sym6(F_jac_apply(um, Lam, A)))
    Jd = [[Jmat[r][c] for r in range(6)] for c in range(6)]
    nullity = 6 - rank6(Jd)
    trL = Lam[0][0] + Lam[1][1] + Lam[2][2]
    K = -(A[0][0] + A[1][1] + A[2][2])
    trDL = trL / 2
    trDL_eq = (trDL == K)
    ok &= trDL_eq
    # sigma* = Tr(B~ C) - K, exact rational
    Dinv = [[F2, F0, F0], [F0, F2, F0], [F0, F0, F2]]
    B = mmul(mmul(mtrans(A), Dinv), A)
    BC = [[sum(Bcols[k][i] * sum(B[k][m] * Bcols[m][j] for m in range(3))
               for k in range(3)) for j in range(2)] for i in range(2)]
    T1v = sum(BC[i][k] * Cinv[k][i] for i in range(2) for k in range(2))
    sig_star = T1v - K
    parts = dict(T1lim=float(T1v), K=float(K), TrDLam=float(trDL))
    return dict(name=name, Lam=[[str(x) for x in row] for row in Lam],
                Lam_float=[[float(x) for x in row] for row in Lam],
                snaps_tried=snaps_tried, denom=str(den_max(Lam)),
                used_source=used_source, route=route,
                riccati_exact=ric_exact, ansatz_exact=ansatz,
                sym_exact=sym_exact, trC=str(trC), detC=str(detC),
                nullity=nullity, trD_Lam=str(trDL), K=str(K),
                trDL_eq_K=trDL_eq, sigma_star=str(sig_star),
                sigma_star_float=float(sig_star), parts=parts, psd=psd), ok


def Gmat(A, Bcols):
    return [[sum(Bcols[k][i] * Bcols[k][j] for k in range(3))
             for j in range(2)] for i in range(2)]


def Hmat(A, Bcols):
    return [[sum(Bcols[k][i] * sum(A[k][m] * Bcols[m][j] for m in range(3))
                 for k in range(3)) for j in range(2)] for i in range(2)]


def sym2(M):
    return [M[0][0], M[0][1], M[1][1]]


def unvec3(v):
    return [[v[0], v[1]], [v[1], v[2]]]


def mmul2(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)]
            for i in range(2)]


def madd2(A, B):
    return [[A[i][j] + B[i][j] for j in range(2)] for i in range(2)]


def mtrans2(A):
    return [[A[j][i] for j in range(2)] for i in range(2)]


def snap_seed_C(src, Bcols):
    """Snap the float Lambda* at generous radius, convert to C-seed:
    C = G^-1 (W^T Lam W) G^-1 (inverting W^T Lam W = G C G)."""
    Lam = [[Fraction(float(x)).limit_denominator(10 ** 8) for x in row]
           for row in src]
    G = None
    return C_from_Lam(Lam, Bcols)


def C_from_Lam(Lam, Bcols):
    G = Gmat(None, Bcols)
    WLW = [[sum(Bcols[k][i] * sum(Lam[k][m] * Bcols[m][j] for m in range(3))
                for k in range(3)) for j in range(2)] for i in range(2)]
    detG = G[0][0] * G[1][1] - G[0][1] * G[1][0]
    Ginv = [[G[1][1] / detG, -G[0][1] / detG],
            [-G[1][0] / detG, G[0][0] / detG]]
    return mmul2(mmul2(Ginv, WLW), Ginv)


def rebuild_Lam(C, Bcols):
    return [[sum(Bcols[i][a] * sum(C[a][b] * Bcols[j][b] for b in range(2))
                 for a in range(2)) for j in range(3)] for i in range(3)]


def reduced_E(C, G, H):
    GC = mmul2(G, C)
    e = madd2(mmul2(GC, H), mmul2(mtrans2(H), mmul2(C, G)))
    e = madd2(e, mmul2(mmul2(GC, G), mmul2(C, G)))
    return e


def reduced_dE(dC, C, G, H):
    """dE at C applied to symmetric dC:
    G dC H + H^T dC G + G dC G C G + G C G dC G.
    (Hand-recheck of the block algebra: E_quad = G C G C G whose
    differential splits into exactly the last two terms.)"""
    GC = mmul2(G, C)
    t1 = mmul2(G, mmul2(dC, H))
    t2 = mmul2(mtrans2(H), mmul2(dC, G))
    t3 = mmul2(mmul2(G, mmul2(dC, G)), mmul2(C, G))
    t4 = mmul2(mmul2(GC, G), mmul2(dC, G))
    return madd2(madd2(t1, t2), madd2(t3, t4))


def solveN(M, b, n):
    """Exact solve of a nonsingular n x n Fraction system."""
    A = [row[:] + [b[i]] for i, row in enumerate(M)]
    piv_cols = []
    r = 0
    for col in range(n):
        piv = next((rr for rr in range(r, n) if A[rr][col] != 0), None)
        if piv is None:
            raise RuntimeError("singular reduced Newton system")
        A[r], A[piv] = A[piv], A[r]
        pv = A[r][col]
        A[r] = [x / pv for x in A[r]]
        for rr in range(n):
            if rr != r and A[rr][col] != 0:
                fac = A[rr][col]
                A[rr] = [x - fac * y for x, y in zip(A[rr], A[r])]
        piv_cols.append(col)
        r += 1
    free_cols = [c for c in range(n) if c not in piv_cols]
    x = [F0] * n
    for rr, pc in enumerate(piv_cols):
        x[pc] = A[rr][n] - sum(A[rr][c] * x[c] for c in free_cols)
    return x


def main():
    ok = True
    out = {"sections": {}}

    g0 = t3.corner2_standalone(1.0, 1.0, 1.0, 0.5)
    assert abs(g0 - 1.88774) < 2e-3, "convention drift"
    print(f"locked-constant guard: {g0:.4f} OK")

    p1res = json.loads(p1.OUT_JSON.read_text())
    seeds = {r["name"]: r["Lam_star"] for r in p1res["sections"]["cells"]}
    direct = {r["name"]: r["sig_dir"] for r in p1res["sections"]["cells"]}

    cert_cells = [
        ("(1,1,1) slice", (1.0, 1.0, 1.0), (1.0, 1.0), "cell", "1"),
        ("(2,1,0.5) slice", (2.0, 1.0, 0.5), (1.0, 1.0), "cell", "47/49"),
        ("(1,2,4) slice", (1.0, 2.0, 4.0), (1.0, 1.0), "cell", "607/49"),
        # (1,3,9) moved OUT: snap route cannot reach its denominators;
        # certified EXACTLY in tic-critlimit-cell39.py (probe 2d) by
        # polynomial interpolation + double-zero L'Hopital: 35909/507.
        ("(2,2,2) slice", (2.0, 2.0, 2.0), (1.0, 1.0), "cell", "121/8"),
        ("(2,1,0.5) gen c", (2.0, 1.0, 0.5), (0.5, 2.0), "cell", "11/4"),
        ("circulant a=1 (c_i=a)", (1.0, 1.0, 1.0), (1.0, 1.0), "circ", "1"),
    ]
    rows = []
    for (name, rates, coups, kind, want_str) in cert_cells:
        a1, a2, a3 = rates
        c2, c3 = coups
        gstar = a1 * a2 * a3
        if kind == "circ":
            A_starF = matF(p1.circ_A(1.0, 1.0))

            def A_of(rel, a1=a1, a2=a2, a3=a3):
                am = (a1 + a2 + a3) / 3.0
                return p1.circ_A(am, rel * am)

        else:
            A_starF = matF(p1.A_loop(a1, a2, a3, c2, c3, gstar / (c2 * c3)))

            def A_of(rel, a1=a1, a2=a2, a3=a3, c2=c2, c3=c3, gstar=gstar):
                return p1.A_loop(a1, a2, a3, c2, c3, rel * gstar)

        sig_direct = []
        Lam_refit, ric_resid = refit_lam_star(A_of, [1.0, 1.0, 1.0],
                                              sig_direct)
        vF = [Fraction(a2 * a3), Fraction(a3 * c2), Fraction(c2 * c3)]
        row, cok = run_cert(name, A_starF, vF, seeds[name],
                            refit=Lam_refit.tolist())
        ok &= cok
        got = Fraction(row["sigma_star"])
        want = Fraction(want_str) if want_str else None
        row["want"] = want_str
        row["exact_match"] = (got == want) if want is not None else None
        row["ric_resid_refit"] = float(ric_resid)
        fd = abs(got - Fraction(sig_direct[0]))
        row["float_dev"] = float(fd)
        row["float_direct"] = sig_direct[0]
        if want is not None:
            ok &= got == want and fd < 1e-6
        rows.append(row)
        print(f"  {name}: sigma* = {row['sigma_star']} "
              f"(ric-ex {row['riccati_exact']}, ans-ex {row['ansatz_exact']}, "
              f"sym {row['sym_exact']}, psd {row['psd']}, "
              f"nullity {row['nullity']}, TrDL=K {row['trDL_eq_K']}, "
              f"den {row['denom']}, snaps {row['snaps_tried']}, "
              f"src {row['used_source']}) "
              f"want {want_str} float-dev {row['float_dev']:.1e} "
              f"ric-res(refit) {row['ric_resid_refit']:.1e} "
              f"(direct {sig_direct[0]:.7f})")

    # ---- (4,1,4) pair-mode cell ------------------------------------------
    # NOT certifiable by the snap route (denominators beyond its float
    # radius — the honest-record entry of the earlier run). Certified
    # EXACTLY by the interpolation + double-zero L'Hopital route in
    # tic-critlimit-lhopital.py (probe 2d): sigma* = 745/24 = 31.041667,
    # T1lim 961/24 - K 9, full-Riccati === 0, nullity 1. Cross-reference
    # here; regression-assert against that result's JSON.
    print("\n== (4,1,4): certified by probe 2d (cross-reference) ==")
    lh = json.loads((HERE / "tic-critlimit-lhopital-results.json").read_text())
    r414 = next(r for r in lh["sections"]["cells"]
                if r["name"] == "(4,1,4)")
    got414 = Fraction(r414["sigma_star"])
    ok &= got414 == Fraction(745, 24)
    ok &= r414.get("ric_exact") is True and r414.get("full_nullity") == 1
    print(f"  sigma* = {r414['sigma_star']} = "
          f"{r414['sigma_float']:.6f} (745/24; ric-ex "
          f"{r414['ric_exact']}, ansatz {r414['ansatz_exact']})")
    Ac = p1.A_loop(4.0, 1.0, 4.0, 1.0, 1.0, 0.0)
    Sc, _ = p1.cell_S(Ac, [1.0, 1.0, 1.0])
    sgc, _, _, _ = p1.sigma_parts(Ac, Sc, [1.0, 1.0, 1.0])
    print(f"    decomposition: T1lim {float(Fraction(r414['sigma_star'])
          + Fraction(9)):.4f} - K 9 | chain {sgc:.6f} -> premium "
          f"{float(got414) / float(sgc):.4f}x")

    out["sections"]["certs"] = rows
    verdict = "OK" if ok else "CHECKS_FAILED"
    OUT_JSON.write_text(json.dumps(out, indent=1, default=str))
    print(f"\n{verdict} — saved {OUT_JSON}")
    if not ok:
        raise SystemExit(1)


if __name__ == "__main__":
    main()