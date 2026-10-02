#!/usr/bin/env python3
"""Run #9, probe 1 — THE CRITICAL-LIMIT LAW (run-#8 bet 1): closed form of
sigma*_loop(a1,a2,a3; cycle) at gain criticality g -> g*.

HAND DERIVATION (this run, before code; machine = changed-path check):

 (1) NEW EXACT IDENTITY (any stationary linear-Gaussian system, diagonal D):
     M = A + D S^-1  =>
       M S M^T = A S A^T + A D + D A^T + D S^-1 D
     hence   sigma = Tr(A S A^T D^-1) + 2 Tr(A) + Tr(D S^-1).  [exact, all g]
     Hand-verified at c=0 (vanishes identically for ANY diagonal S) and on
     the circulant (reproduces sigma = 3c^2/(2a+c) exactly, limit a).

 (2) SOFT-AMPLITUDE LAW (state side). Modal expansion of the Lyapunov solve:
     the only divergent modal term is (V^-1 Q V^-T)_ss/(-2 lam_s) v_r v_r^T
     (v_r = right eigenvector of A on the soft mode), so with
     v = (a2a3, a3c2, c2c3) and Delta = g* - g:
        S(g) ~ (chat/Delta) v v^T + O(1).
     Circulant hand check: chat = s2/2, Tr(S) ~ s2||v||^2/(2 Delta) — for the
     (1,1,1) slice cell chat = 1/2 (matches probe-5 trace 1500 at Delta 1e-3).

 (3) PRECISION LIMIT. S -> infinity along v; the INVERSE never diverges.
     Block inverse of S = [[a/Delta + b, c^T],[c, C]] in the {v, W} basis:
     every Schur-cross term enters the W-block only at O(Delta), so
        Lambda* := lim S^-1 = W (W^T S0 W)^-1 W^T,  Lambda* v = 0 EXACTLY
     (rank 2), and Lambda* satisfies the LIMIT RICCATI
        Lambda* A* + A*^T Lambda* + Lambda*^2 = 0     (Q = I slice).
     Circulant hand check: Lambda* = 3a (I - 11^T/3) (diag 2a, off -a).

 (4) COST LIMIT. sigma = T1 + 2Tr(A) + Tr(D S^-1):
     - 2Tr(A) = -2K exact;
     - Tr(D S^-1) -> Tr(D Lambda*) finite (the inverse of the state-divergent
       S LOSES the soft direction; run-#8's raw "S^-1 ~ 1/lam" was backwards);
     - T1's divergent part dies: v^T A*^T D^-1 A* v = ||A*v||^2_D = O(lam^2);
       moreover B* = A*^T D^-1 A* annihilates v ROW AND COLUMN, so the
       v-gauge of the finite part S0 is invisible to T1 entirely:
          sigma* = Tr(B~ C) + Tr(D Lambda*) - 2 Tr(A*),
       B~ = W^T B* W,  C = (W^T Lambda* W)^-1.
     Hand-verified: circulant -> a (Tr(B~C) = 4a + Tr(DL*) = 3a - 6a);
     (1,1,1) slice -> 1 (probe-5 target 1.0000).

SECTIONS:
  S0  identity check sigma = T1 + 2Tr(A) + Tr(D S^-1): rotating trap
      (literature anchor 2w^2/k), decoupled triple (0), chain c4=0, loop
      mid-gain, circulant law cells.
  S1  Lambda* extraction: 3-pt Lagrange extrapolation over the three
      smallest Delta; circulant certificate (diag 2a, off -a);
      ansatz ||Lambda* v||.
  S2  limit-Riccati residuals of the extrapolated Lambda* (ansatz +
      limit-equation validation, general and circulant).
  S3  sigma* three ways per cell: direct 3-pt extrapolation of sigma(Delta),
      formula-via-Lambda*, probe-5 targets; chain premium cross-check
      (equal-rate ratio target 8/9 exactly).
  S5  soft-amplitude law: Vandermonde fit Tr(S) = u0 + b/Delta + u1 Delta
      vs the closed chat*||v||^2 (six cells).

Locked-constant convention guard: 2-node half-corner 1.8878.
Outputs: tic-critlimit-exact-results.json
"""
import json
import math
import importlib.util
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent


def load(name, fname):
    spec = importlib.util.spec_from_file_location(name, str(HERE / fname))
    assert spec is not None and spec.loader is not None
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


tl = load("tl", "tic-ou-loop.py")
cd = load("cd", "tic-ledger-chain-depth.py")
t3 = load("t3", "tic-ou-three-node.py")

OUT_JSON = HERE / "tic-critlimit-exact-results.json"

RELS = (0.9, 0.99, 0.999, 0.9999, 0.99999, 0.999999)


def A_loop(a1, a2, a3, c2, c3, c4):
    return np.array([[-a1, 0.0, c4], [c2, -a2, 0.0], [0.0, c3, -a3]])


def circ_A(a, c):
    P = np.zeros((3, 3))
    P[0, 2] = P[1, 0] = P[2, 1] = 1.0
    return -a * np.eye(3) + c * P


def cell_S(A, s_list):
    Q = np.diag([si * si for si in s_list])
    S = tl.stationary_kron(A, Q)
    R = A @ S + S @ A.T + Q
    scale = max(float(np.max(np.abs(S))), 1e-12)
    lyap = float(np.max(np.abs(R))) / scale
    return S, lyap


def sigma_parts(A, S, s_list):
    """(sigma_via_M, T1, TrDS^-1, 2TrA) for the identity check."""
    D = np.diag([si * si / 2.0 for si in s_list])
    Dinv = np.diag([1.0 / d for d in np.diag(D)])
    Lam = np.linalg.inv(S)
    sig, _, _ = cd.sigma_split(A, S, s_list)
    return (float(sum(sig)), float(np.trace(A @ S @ A.T @ Dinv)),
            float(np.trace(D @ Lam)), 2.0 * float(np.trace(A)))


def extrap3v(d1, f1, d2, f2, d3, f3):
    """3-pt Lagrange value at Delta = 0 (f analytic in Delta)."""
    L1 = (0.0 - d2) * (0.0 - d3) / ((d1 - d2) * (d1 - d3))
    L2 = (0.0 - d1) * (0.0 - d3) / ((d2 - d1) * (d2 - d3))
    L3 = (0.0 - d1) * (0.0 - d2) / ((d3 - d1) * (d3 - d2))
    return L1 * f1 + L2 * f2 + L3 * f3


def nullvec_v(a1, a2, a3, c2, c3):
    return np.array([a2 * a3, a3 * c2, c2 * c3], dtype=float)


def complement_W(v):
    q, _ = np.linalg.qr(np.column_stack([v / np.linalg.norm(v), np.eye(3)]))
    return q[:, 1:3]


def sigma_star_formula(A_star, Lam_star, s_list, v):
    """sigma* = Tr(B~ C) + Tr(D Lambda*) - 2 Tr(A*)."""
    D = np.diag([si * si / 2.0 for si in s_list])
    Dinv = np.diag([1.0 / d for d in np.diag(D)])
    B = A_star.T @ Dinv @ A_star
    W = complement_W(v)
    Bt = W.T @ B @ W
    C = np.linalg.inv(W.T @ Lam_star @ W)
    t1 = float(np.trace(Bt @ C))
    t2 = float(np.trace(D @ Lam_star))
    t3n = 2.0 * float(np.trace(A_star))
    return t1 + t2 + t3n, dict(T1_lim=t1, TrDLam=t2, neg2TrA=t3n)


def extrapolate_matrix(lams):
    """lams: list of (Delta, 3x3). Primary: three SMALLEST deltas;
    spread vs the window shifted by one."""
    n = len(lams)
    m0 = np.zeros((3, 3))
    m1 = np.zeros((3, 3))
    for i in range(3):
        for j in range(3):
            m0[i, j] = extrap3v(lams[n - 3][0], lams[n - 3][1][i, j],
                                lams[n - 2][0], lams[n - 2][1][i, j],
                                lams[n - 1][0], lams[n - 1][1][i, j])
            m1[i, j] = extrap3v(lams[n - 4][0], lams[n - 4][1][i, j],
                                lams[n - 3][0], lams[n - 3][1][i, j],
                                lams[n - 2][0], lams[n - 2][1][i, j])
    spread = float(np.max(np.abs(m0 - m1)))
    return m0, m1, spread


def limit_riccati_residual(A_star, Lam):
    R = Lam @ A_star + A_star.T @ Lam + Lam @ Lam
    return float(np.max(np.abs(R)))


def A_star_from(A_of, deltas, s_list):
    """Stationary-limit matrix: the A at Delta -> 0, derived from the same
    gain schedule A_of by taking the most critical cell (last delta) and
    zeroing its determinant — A(det = 0) = A at g = g* for loop/circulant."""
    A_last = A_of(p1_last_rel_for(deltas))
    # scale the coupling that carries the gain so det -> 0:
    # loop family: c4 multiplies column 3 entry A[0,2]; det is linear in it.
    A_fix = A_last.copy()
    dA = (A_of(p1_last_rel_for(deltas) * (1 - 1e-9))
          - A_last)  # derivative proxy (zero here); do it directly instead
    # direct: det is linear in A[0,2] with coefficient (A[1,0]A[2,1]-A[1,1]A[2,0])
    coef = A_last[1, 0] * A_last[2, 1] - A_last[1, 1] * A_last[2, 0]
    det_last = float(np.linalg.det(A_last))
    A_fix[0, 2] = A_last[0, 2] - det_last / coef
    return A_fix


def p1_last_rel_for(deltas):
    return RELS[-1]


p1_rels = RELS


def run_cell(name, A_of, A_star, s_list, v):
    """Cell driver: extrapolate sigma / Lambda* from six deltas."""
    deltas = []
    sigs = []
    lams = []
    trs = []
    lyaps = []
    for rel in RELS:
        A = A_of(rel)
        S, lyap = cell_S(A, s_list)
        sg, T1, dSl, twoA = sigma_parts(A, S, s_list)
        ids_res = abs(sg - (T1 + dSl + twoA))
        deltas.append(-float(np.linalg.det(A)))  # Delta = g* - g = -det A
        sigs.append(dict(total=sg, T1=T1, dSl=dSl, twoA=twoA, id_res=ids_res))
        lams.append((deltas[-1], np.linalg.inv(S)))
        trs.append((deltas[-1], float(np.trace(S))))
        lyaps.append(lyap)
    ok = max(lyaps) < 1e-7 and max(r["id_res"] for r in sigs) < 1e-6
    sig_dir0 = extrap3v(deltas[3], sigs[3]["total"], deltas[4],
                        sigs[4]["total"], deltas[5], sigs[5]["total"])
    sig_dir1 = extrap3v(deltas[2], sigs[2]["total"], deltas[3],
                        sigs[3]["total"], deltas[4], sigs[4]["total"])
    L0, L1m, Lspread = extrapolate_matrix(lams)
    sig_f, parts = sigma_star_formula(A_star, L0, s_list, v)
    ric = limit_riccati_residual(A_star, L0)
    ansatz = float(np.linalg.norm(L0 @ v)) / max(1.0, float(np.linalg.norm(L0)))
    res = dict(name=name, deltas=[float(d) for d in deltas],
               sigmas=[float(r["total"]) for r in sigs],
               id_res=float(max(r["id_res"] for r in sigs)),
               sig_dir=float(sig_dir0), sig_dir_alt=float(sig_dir1),
               sig_dir_spread=float(abs(sig_dir0 - sig_dir1)),
               sig_formula=float(sig_f), sig_formula_parts=dict(parts),
               Lam_star=[[float(x) for x in row] for row in L0],
               Lam_spread=float(Lspread), riccati_res=float(ric),
               ansatz_res=float(ansatz),
               direct_vs_formula=float(abs(sig_dir0 - sig_f)))
    ok &= ansatz < 1e-5 and ric < 1e-3 * (1.0 + float(np.max(np.abs(L0))))
    return res, ok, trs, deltas


def main():
    ok = True
    out = {"sections": {}}

    g0 = t3.corner2_standalone(1.0, 1.0, 1.0, 0.5)
    assert abs(g0 - 1.88774) < 2e-3, f"convention drift {g0}"
    print(f"locked-constant guard: {g0:.4f} OK")

    # ---- S0: exact identity check (five constructions) -----------------
    print("\n== S0: identity sigma = T1 + 2Tr(A) + Tr(D S^-1) ==")
    s0_rows = []
    for (k, om, dd) in [(1.0, 0.5, 0.1), (2.0, 1.0, 0.05)]:
        A = np.array([[-k, -om], [om, -k]])
        sv = math.sqrt(2.0 * dd)
        S, _ = cell_S(A, [sv, sv])
        sg, T1, dSl, twoA = sigma_parts(A, S, [sv, sv])
        ref = 2.0 * om * om / k
        r1 = abs(sg - ref)
        r2 = abs(sg - (T1 + dSl + twoA))
        ok &= r1 < 1e-9 and r2 < 1e-12
        s0_rows.append(dict(cell=f"trap k={k} w={om}", sigma=float(sg),
                            ref=float(ref), identity_res=float(r2)))
        print(f"  trap(k={k},w={om}): sigma {sg:.6f} vs 2w^2/k {ref:.6f} | "
              f"id-res {r2:.1e}")
    A = A_loop(1.0, 2.0, 4.0, 0.0, 0.0, 0.0)
    S, _ = cell_S(A, [1.0, 1.0, 1.0])
    sg, T1, dSl, twoA = sigma_parts(A, S, [1.0, 1.0, 1.0])
    ok &= abs(sg) < 1e-12 and abs(T1 + dSl + twoA) < 1e-10
    s0_rows.append(dict(cell="decoupled (1,2,4)", sigma=float(sg),
                        identity_res=float(abs(T1 + dSl + twoA))))
    print(f"  decoupled (1,2,4): sigma {sg:.2e} (want 0) | "
          f"id-res {abs(T1 + dSl + twoA):.1e}")
    for (nm, cc4) in [("chain (1,2,4,c=(1,1))", 0.0),
                      ("loop (1,2,4,g=0.5g*)", 4.0)]:
        A = A_loop(1.0, 2.0, 4.0, 1.0, 1.0, cc4)
        S, _ = cell_S(A, [1.0, 1.0, 1.0])
        sg, T1, dSl, twoA = sigma_parts(A, S, [1.0, 1.0, 1.0])
        r2 = abs(sg - (T1 + dSl + twoA))
        ok &= r2 < 1e-9
        s0_rows.append(dict(cell=nm, sigma=float(sg), identity_res=float(r2)))
        print(f"  {nm}: sigma {sg:.6f} | id-res {r2:.1e}")
    circ_rows = []
    for (a, c) in [(1.0, 0.5), (1.0, 0.9), (2.0, 1.0)]:
        A = circ_A(a, c)
        S, _ = cell_S(A, [1.0, 1.0, 1.0])
        sg, T1, dSl, twoA = sigma_parts(A, S, [1.0, 1.0, 1.0])
        want = 3.0 * c * c / (2.0 * a + c)
        r1 = abs(sg - want)
        r2 = abs(sg - (T1 + dSl + twoA))
        ok &= r1 < 1e-10 and r2 < 1e-9
        circ_rows.append(dict(a=a, c=c, sigma=float(sg), law=float(want),
                              law_res=float(r1), identity_res=float(r2)))
        print(f"  circulant(a={a},c={c}): sigma {sg:.10f} vs law {want:.10f} "
              f"| id-res {r2:.1e}")
    out["sections"]["s0_identity"] = dict(rows=s0_rows, circulant=circ_rows)

    # ---- S1/S2/S3/S5: seven cells at criticality -----------------------
    print("\n== S1-S3: critical-limit cells ==")
    cells = [
        ("circulant a=1 (c_i=a)", "circ", (1.0, 1.0, 1.0), (1.0, 1.0)),
        ("(1,1,1) slice", "slice", (1.0, 1.0, 1.0), (1.0, 1.0)),
        ("(2,1,0.5) slice", "slice", (2.0, 1.0, 0.5), (1.0, 1.0)),
        ("(1,2,4) slice", "slice", (1.0, 2.0, 4.0), (1.0, 1.0)),
        ("(1,3,9) slice", "slice", (1.0, 3.0, 9.0), (1.0, 1.0)),
        ("(2,2,2) slice", "slice", (2.0, 2.0, 2.0), (1.0, 1.0)),
        ("(2,1,0.5) gen c", "slice", (2.0, 1.0, 0.5), (0.5, 2.0)),
    ]
    targets = {"(1,1,1) slice": 1.0000, "(2,1,0.5) slice": 0.9592,
               "(1,2,4) slice": 12.3877, "(1,3,9) slice": 70.8263,
               "(2,2,2) slice": 15.1250}
    cell_rows = []
    amp_rows = []
    for (name, kind, rates, coups) in cells:
        a1, a2, a3 = rates
        c2, c3 = coups
        gstar = a1 * a2 * a3

        def A_of(rel, a1=a1, a2=a2, a3=a3, c2=c2, c3=c3, kind=kind,
                 gstar=gstar):
            if kind == "circ":
                am = (a1 + a2 + a3) / 3.0
                if abs(a1 - am) > 1e-12 or abs(a3 - am) > 1e-12:
                    raise ValueError("circ cell needs equal rates")
                return circ_A(am, rel)
            c4 = rel * gstar / (c2 * c3)
            return A_loop(a1, a2, a3, c2, c3, c4)

        if kind == "circ":
            A_star = circ_A(1.0, 1.0)
        else:
            A_star = A_loop(a1, a2, a3, c2, c3, gstar / (c2 * c3))
        s_list = [1.0, 1.0, 1.0]
        v = nullvec_v(-A_star[0, 0], -A_star[1, 1], -A_star[2, 2],
                      A_star[1, 0], A_star[2, 1])
        row, cell_ok, trs, deltas = run_cell(name, A_of, A_star, s_list, v)
        ok &= cell_ok
        # S5: Vandermonde fit Tr(S) = u0 + b/Delta + u1 Delta on 3 smallest
        Vm = np.array([[1.0, 1.0 / d, d] for d in deltas[3:6]])
        yv = np.array([t[1] for t in trs[3:6]])
        coef = np.linalg.solve(Vm, yv)
        b_val = float(coef[1])
        if kind == "circ":
            chat_v2 = 0.5 * float(np.dot(v, v))
        else:
            wv = np.array([c2 * c3, a1 * c3, a1 * a2], dtype=float)
            Sig2 = a1 * a2 + a1 * a3 + a2 * a3
            chat_v2 = (float(np.dot(wv, wv)) * Sig2) / (
                2.0 * float(np.dot(wv, v)) ** 2) * float(np.dot(v, v))
        amp_rows.append(dict(name=name, b_fit=b_val, closed=chat_v2,
                             rel_err=abs(b_val - chat_v2) / chat_v2))
        row["amp_fit"] = dict(b=float(b_val), closed=float(chat_v2))
        tgt = targets.get(name)
        tgt_dev = abs(row["sig_formula"] - tgt) if tgt is not None else None
        row["probe5_target"] = tgt
        row["target_dev"] = float(tgt_dev) if tgt_dev is not None else None
        cell_rows.append(row)
        print(f"  {name}: sig* direct {row['sig_dir']:.6f} formula "
              f"{row['sig_formula']:.6f} (spread {row['sig_dir_spread']:.1e}; "
              f"Lam spread {row['Lam_spread']:.1e}) target {tgt} "
              f"T1lim {row['sig_formula_parts']['T1_lim']:.4f} "
              f"TrDLam {row['sig_formula_parts']['TrDLam']:.4f} "
              f"| ric {row['riccati_res']:.1e} ans {row['ansatz_res']:.1e} "
              f"| amp b {b_val:.4f} vs closed {chat_v2:.4f}")
        if tgt_dev is not None:
            ok &= tgt_dev < 5e-4 * max(1.0, tgt)
        L0 = np.array(row["Lam_star"])
        if name.startswith("circulant"):
            wantL = 2.0 * np.eye(3) - 1.0 * (np.ones((3, 3)) - np.eye(3))
            devL = float(np.max(np.abs(L0 - wantL)))
            ok &= devL < 1e-5
            print(f"    circulant certificate: max|Lam*-want| {devL:.2e} (a=1)")

    # ---- S4: chain premium at criticality ------------------------------
    print("\n== S4: chain premium at criticality (sigma*/chain(c4=0)) ==")
    prem = []
    for rates in [(1.0, 1.0, 1.0), (2.0, 1.0, 0.5), (1.0, 2.0, 4.0),
                  (1.0, 3.0, 9.0), (2.0, 2.0, 2.0)]:
        a1, a2, a3 = rates
        A = A_loop(a1, a2, a3, 1.0, 1.0, 0.0)
        S, _ = cell_S(A, [1.0, 1.0, 1.0])
        sg, _, _, _ = sigma_parts(A, S, [1.0, 1.0, 1.0])
        prem.append(dict(rates=list(rates), chain_total=float(sg)))
        print(f"  chain {rates}: total {sg:.6f}")
    eq = next(p for p in prem if p["rates"] == [1.0, 1.0, 1.0])
    ratio = 1.0 / eq["chain_total"]
    print(f"  equal-rate premium ratio sigma*/chain = {ratio:.6f} "
          f"(run-#8 claim: 8/9 = {8.0 / 9.0:.6f})")
    ok &= abs(ratio - 8.0 / 9.0) < 2e-6

    out["sections"]["cells"] = cell_rows
    out["sections"]["amplitudes"] = amp_rows
    out["sections"]["chain_premium"] = dict(rows=prem, equal_ratio=float(ratio))

    verdict = "OK" if ok else "CHECKS_FAILED"
    OUT_JSON.write_text(json.dumps(out, indent=1, default=float))
    print(f"\n{verdict} — saved {OUT_JSON}")
    if not ok:
        raise SystemExit(1)


if __name__ == "__main__":
    main()