#!/usr/bin/env python3
"""Run #6, probe A — THE CHAIN-DEPTH THERMODYNAMIC LEDGER (bets 3 & 4).

System: N-node OU cascade, node 1 = root/ultimate driver:
  dX_1 = -a1 X_1 dt + s1 dW_1
  dX_i = (c_i X_{i-1} - a_i X_i) dt + s_i dW_i,  i = 2..N

CLAIMS UNDER TEST (hand-derived this run; machine = changed-path checks):

 T1 (edge locality). For ANY stationary linear-Gaussian system with constant
    diagonal D:  (A S + S A^T)_{ii} = 2 (A S)_{ii} = -Q_{ii}  =>
    (M S)_{ii} = 0 with M = A + D S^{-1}. Hence entropy production is
    EDGE-LOCAL:
        sigma_i = (M S M^T)_{ii}/D_i = sum_{k != i} (M S)_{ik} M_{ik} / D_i
    (a sum of per-edge current terms, individually possibly signed).

 T2 (ROOT-PAYS-THE-SUBTREE). If node i is a ROOT (A row i = -a_i e_i^T:
    no feedback into its drift from any other node), then
        sigma_i = d/dD I(X_i,t ; X_rest,t+D) |_{D=0}
                = a_i (S_ii - Var(X_i | X_rest)) / Var(X_i | X_rest)
                = a_i (S_ii * Lambda_ii - 1),   Lambda = S^{-1}
    Derivation sketch: (MS)_{ik} = -a_i S_ik, M_ik = D_i Lambda_ik (k != i)
    => sigma_i = -a_i S_i:.Lambda_:.i = a_i Lambda_ii Q, Q = C0^T V^-1 C0
    (precision block identity Lambda_{i,rest} = -Lambda_ii C0^T V^-1);
    Gaussian conditioning: S_ii - Var(X_i|rest) = Q; and the MI-derivative
    telescopes on a chain: (S A^T)_{ik} = a_i S_ik for every downstream k
    (from S_1k = c_k S_1,k-1/(a_i+a_k)), so Woodbury gives
    dI/dD = a_i Q/(S_ii - Q) = sigma_i. Full derivation in NOTES run #6.

 T3 (logged bet 3 REFUTED in its marginal form; repaired form = T2).
    The bet said sigma_root = ell_{Y->Z} (the 2-NODE pair learning rate) at
    chain depth 3. But the (X1,X2) marginal covariance is DEPTH-INVARIANT
    in a chain (Lyapunov rows 1,2 close on themselves), so ell_marginal is;
    sigma_root is NOT. Hand arithmetic, equal-rate cell (1,1,1,c=1):
    sigma_1 = 22/109 vs ell = 1/5 (ratio 115/109).

 T2b (MIDDLEMAN). A non-root node's EP splits over its edges (upstream +
    downstream edge terms): reception + transmission costs.

VERIFICATION LADDER (each check a different inference path):
  v1 rotating-trap anchor sigma = 2 w^2/k, split w^2/k each    [literature]
  v2 c = 0 (all couplings) => sigma = 0 exactly                [limit]
  v3 Lyapunov residual of S (closed N=3; kron N=4)             [defining eqn]
  v4 (MS)_{ii} = 0, all nodes, all cells                       [T1 direct]
  v5 sigma_root(trace) vs Richardson MI-rate (expm+dets)       [T2, path A/B]
  v6 sigma_root vs closed a_i(S_ii Lambda_ii - 1)              [T2, path C]
  v7 pairwise ell_marginal (machine) vs 2-node closed form     [T3, invariance]
  v8 sigma_i >= 0 all cells; edge-sum == sigma_i               [T1 consistency]
  v9 expm3 vs eigendecomposition exp (one cell per N)          [exp guard]

Outputs: tic-ledger-chain-depth-results.json
"""
import json
import math
import importlib.util
import numpy as np
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(name, fname):
    spec = importlib.util.spec_from_file_location(name, str(HERE / fname))
    assert spec is not None and spec.loader is not None
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


tl = load("tl", "tic-ou-loop.py")        # expm3, stationary_kron
led = load("led", "tic-pa-ou-ledger.py")  # analytic_triplet (2-node closed)


def chain_A(rates, coups):
    n = len(rates)
    A = np.diag([-float(a) for a in rates])
    for i in range(n - 1):
        A[i + 1, i] = float(coups[i])
    return A


def sigma_split(A, S, s_list):
    """sigma_i via the anchor-validated trace split; edge terms (MS)_ik M_ik/D_i."""
    n = A.shape[0]
    D = np.diag([si * si / 2.0 for si in s_list])
    Sinv = np.linalg.inv(S)
    M = A + D @ Sinv
    MS = M @ S
    Q = MS @ M.T
    dS = Q @ np.linalg.inv(D)
    sig = [float(dS[i, i]) for i in range(n)]
    edges = [[float(MS[i, k] * M[i, k] / D[i, i]) if k != i else 0.0
              for k in range(n)] for i in range(n)]
    ms_diag = [float(MS[i, i]) for i in range(n)]
    return sig, edges, ms_diag


def subtree_I(root, A, S, d):
    """I(X_root(0); X_rest(d)) for the stationary N-node Gaussian."""
    n = A.shape[0]
    rest = [i for i in range(n) if i != root]
    V = S[np.ix_(rest, rest)]
    E = tl.expm3(A, d)
    C = (S @ E.T)[root, rest]
    Vc = V - np.outer(C, C) / S[root, root]
    _, ldV = np.linalg.slogdet(V)
    _, ldVc = np.linalg.slogdet(Vc)
    return 0.5 * (ldV - ldVc)


def richardson(fn, h):
    """f'(0)-capable central estimate; kills the d^2 term exactly:
    (4 s(h) - s(2h))/3 with s(h) = (f(h)-f(-h))/(2h)."""
    s1 = (fn(h) - fn(-h)) / (2.0 * h)
    s2 = (fn(2.0 * h) - fn(-2.0 * h)) / (4.0 * h)
    return (4.0 * s1 - s2) / 3.0, s1, s2


def pair_I(i, j, A, S, d):
    E = tl.expm3(A, d)
    c = float((S @ E.T)[i, j])
    return 0.5 * math.log(S[j, j] / (S[j, j] - c * c / S[i, i]))


def run_cell(rates, coups, s_list, N_label):
    t3 = load("t3b", "tic-ou-three-node.py")  # verified closed N=3 covariance machinery
    n = len(rates)
    A = chain_A(rates, coups)
    Qv = np.diag([si * si for si in s_list])
    if n == 3:
        S = t3.stationary3(rates[0], rates[1], rates[2],
                           coups[0], coups[1],
                           s_list[0], s_list[1], s_list[2])
    else:
        S = tl.stationary_kron(A, Qv)
    # v3 Lyapunov
    R = A @ S + S @ A.T + Qv
    scale = max(float(np.max(np.abs(S))), 1e-12)
    lyap = float(np.max(np.abs(R))) / scale
    sig, edges, ms_diag = sigma_split(A, S, s_list)
    D = np.diag([si * si / 2.0 for si in s_list])
    Lam = np.linalg.inv(S)
    h = 5e-4 / max(rates)
    rate_rich, rate_h, rate_2h = richardson(lambda d: subtree_I(0, A, S, d), h)
    closed_a = rates[0] * (float(S[0, 0] * Lam[0, 0]) - 1.0)
    # pairwise marginal learning rate (nodes 0,1)
    ell_mach, ph, p2h = richardson(lambda d: pair_I(0, 1, A, S, d), h)
    ell_closed = led.analytic_triplet(rates[0], rates[1], coups[0],
                                      s_list[0], s_list[1])["ell"]
    var_y_rest = float(S[0, 0] - (S[0, 0] - 1.0 / Lam[0, 0]))  # = 1/Lam00
    q_val = float(S[0, 0] - 1.0 / Lam[0, 0])
    cell = dict(N=N_label, rates=list(rates), coups=list(coups), s=list(s_list),
                lyap=lyap, sigma=sig, edges=edges, ms_diag_maxabs=max(abs(v) for v in ms_diag),
                ms_diag_scale=scale,
                rate_root=rate_rich, rate_root_h=rate_h, rate_root_2h=rate_2h,
                closed_a_SiiLam=closed_a,
                ell_marg_machine=ell_mach, ell_marg_closed=ell_closed,
                ratio=sig[0] / ell_closed if ell_closed > 0 else None,
                Var_root_given_rest=var_y_rest, Q_val=q_val,
                S00=float(S[0, 0]), Lam00=float(Lam[0, 0]))
    return cell, A, S


def main():
    ok = True
    t3 = load("t3", "tic-ou-three-node.py")  # verified closed N=3 covariance

    # ---- v1: rotating-trap anchor ------------------------------------------
    rows = []
    for (k, om, d) in [(1.0, 0.5, 0.1), (1.0, 0.7, 0.1), (2.0, 1.0, 0.05)]:
        A = np.array([[-k, -om], [om, -k]])
        sv = math.sqrt(2.0 * d)
        S = tl.stationary_kron(A, np.diag([sv * sv, sv * sv]))
        sig, edges, msd = sigma_split(A, S, [sv, sv])
        ref = 2.0 * om * om / k
        good = abs(sig[0] - ref / 2) < 1e-9 and abs(sig[0] + sig[1] - ref) < 1e-9
        ok &= good
        rows.append(dict(k=k, om=om, sig=sig, ref=ref, ok=good))
        print(f"v1 trap (k={k}, w={om}): sigma {sig[0]:.6f}+{sig[1]:.6f} "
              f"vs {ref:.6f} {'PASS' if good else 'FAIL'}")

    # ---- v9: expm3 vs eig (one cell per N) ---------------------------------
    for (rates, coups) in [((1.0, 2.0, 4.0), (1.0, 1.0)), ((1.0, 2.0, 4.0, 8.0), (1.0, 1.0, 1.0))]:
        A = chain_A(rates, coups)
        Lv, V = np.linalg.eig(A)
        E1 = tl.expm3(A, 1.3)
        E2 = V @ np.diag(np.exp(Lv * 1.3)) @ np.linalg.inv(V)
        err = float(np.max(np.abs(E1 - E2)) / max(1e-12, float(np.max(np.abs(E2)))))
        print(f"v9 expm3 vs eig N={len(rates)}: worst rel err {err:.3e}")
        ok &= err < 1e-9

    # ---- N=3 grid -----------------------------------------------------------
    print("\n== N=3 chain grid: root ledger, subtree identity, marginal refutation ==")
    n3_cells = []
    for rates in [(1, 1, 1), (1, 2, 4), (1, 4, 2), (1, 0.5, 2), (2, 1, 0.5),
                  (1, 2, 2), (1, 1, 4), (0.5, 2, 1)]:
        for coups in [(1.0, 1.0), (0.5, 2.0), (2.0, 1.0)]:
            n3_cells.append((rates, coups, (1.0, 1.0, 1.0)))
    n3_cells += [((1, 1, 1), (1.0, 1.0), (2.0, 1.0, 1.0)),
                 ((1, 4, 2), (1.0, 1.0), (2.0, 1.0, 1.0)),
                 ((1, 1, 1), (0.5, 2.0), (1.0, 2.0, 0.7))]
    cells3 = []
    print(f"{'rates':>13} {'c':>9} | {'sig1':>8} {'sig2':>8} {'sig3':>8} | "
          f"{'rate_sub':>8} {'a(SiiL-1)':>9} | {'ell_m':>8} {'ratio':>7} {'medEdge':>8}")
    for (rates, coups, s_list) in n3_cells:
        cell, A, S = run_cell(rates, coups, s_list, 3)
        cells3.append(cell)
        # v4: (MS)_ii = 0
        v4 = cell["ms_diag_maxabs"] < 1e-9 * (1.0 + cell["ms_diag_scale"])
        ok &= v4
        # v8: sigmas >= 0, edge sum
        v8 = all(s >= -1e-12 for s in cell["sigma"])
        for i in range(3):
            ssum = sum(cell["edges"][i])
            if abs(ssum - cell["sigma"][i]) > 1e-9 * (1.0 + abs(cell["sigma"][i])):
                v8 = False
        ok &= v8
        # v5: trace vs Richardson
        e5 = abs(cell["rate_root"] - cell["sigma"][0])
        tol5 = 3e-7 * (1.0 + abs(cell["sigma"][0]))
        ok &= e5 < tol5
        # v6: closed form a1(S11 L11 - 1)
        e6 = abs(cell["closed_a_SiiLam"] - cell["sigma"][0])
        ok &= e6 < 2e-7 * (1.0 + abs(cell["sigma"][0]))
        # v7: marginal invariance
        e7 = abs(cell["ell_marg_machine"] - cell["ell_marg_closed"])
        ok &= e7 < 3e-7 * (1.0 + abs(cell["ell_marg_closed"]))
        # v2 not needed per-cell (c=0 handled below)
        cell["v4_pass"] = v4; cell["v5_err"] = e5; cell["v6_err"] = e6
        cell["v7_err"] = e7; cell["v8_pass"] = v8
        print(f"{str(rates):>13} {str(tuple(round(cv,2) for cv in coups)):>9} | "
              f"{cell['sigma'][0]:8.5f} {cell['sigma'][1]:8.5f} {cell['sigma'][2]:8.5f} | "
              f"{cell['rate_root']:8.5f} {cell['closed_a_SiiLam']:9.5f} | "
              f"{cell['ell_marg_closed']:8.5f} {cell['ratio']:7.4f} "
              f"{cell['edges'][0][2]:+8.5f}")
    # hand-arithmetic targets (from NOTES derivation): exact rational checks
    tgt = {}
    for cell in cells3:
        if cell["rates"] == [1, 1, 1] and cell["coups"] == [1.0, 1.0] and cell["s"] == [1.0, 1.0, 1.0]:
            tgt["equal_sigma1"] = cell["sigma"][0]      # expect 22/109 = .2018349
            tgt["equal_ell"] = cell["ell_marg_closed"]  # expect 1/5
            tgt["equal_edge01"] = cell["edges"][0][1]   # expect 23/109
            tgt["equal_edge02"] = cell["edges"][0][2]   # expect -1/109
            tgt["equal_sig2"] = cell["sigma"][1]        # expect 123/218
            tgt["equal_med_up"] = cell["edges"][1][0]   # expect 63/218
            tgt["equal_med_dn"] = cell["edges"][1][2]   # expect 60/218
    hand = {"equal_sigma1": 22/109, "equal_ell": 0.2, "equal_edge01": 23/109,
            "equal_edge02": -1/109, "equal_sig2": 123/218,
            "equal_med_up": 63/218, "equal_med_dn": 60/218}
    for key, want in hand.items():
        got = tgt.get(key)
        d = abs(got - want) if got is not None else float("nan")
        print(f"  hand-check {key}: {got if got is not None else float('nan'):.7f} "
              f"vs {want:.7f}  |diff| {d:.2e}")
        ok &= d < 1e-9
    # c=0 reversibility
    A0 = chain_A((1.0, 2.0, 4.0), (0.0, 0.0))
    S0 = np.array(t3.stationary3(1.0, 2.0, 4.0, 0.0, 0.0, 1.0, 1.0, 1.0))
    sig0, _, _ = sigma_split(A0, S0, [1.0, 1.0, 1.0])
    rev = max(abs(s) for s in sig0) < 1e-12
    ok &= rev
    print(f"v2 c=0 reversibility: max |sigma| = {max(abs(s) for s in sig0):.2e} "
          f"{'PASS' if rev else 'FAIL'}")

    # ---- N=4 grid -----------------------------------------------------------
    print("\n== N=4 chain grid ==")
    n4_cells = [((1, 2, 4, 8), (1.0, 1.0, 1.0), (1.0, 1.0, 1.0, 1.0)),
                ((1, 1.5, 2, 3), (1.0, 1.0, 1.0), (1.0, 1.0, 1.0, 1.0)),
                ((1, 0.5, 2, 0.5), (1.0, 1.0, 1.0), (1.0, 1.0, 1.0, 1.0)),
                ((2, 1, 0.5, 1), (1.0, 1.0, 1.0), (1.0, 1.0, 1.0, 1.0)),
                ((1, 0.25, 4, 0.5), (1.0, 1.0, 1.0), (1.0, 1.0, 1.0, 1.0)),
                ((1, 1, 1, 1), (1.0, 1.0, 1.0), (1.0, 1.0, 1.0, 1.0)),
                ((1, 2, 4, 8), (0.5, 2.0, 1.0), (1.0, 1.0, 1.0, 1.0)),
                ((1, 2, 4, 8), (1.0, 1.0, 1.0), (2.0, 1.0, 1.0, 1.0))]
    cells4 = []
    print(f"{'rates':>18} | {'sig1':>8} {'rate_sub':>8} {'a(S11L-1)':>9} | "
          f"{'ell_m':>8} {'ratio':>7} | edges(1->2,1->3,1->4)")
    for (rates, coups, s_list) in n4_cells:
        cell, A, S = run_cell(rates, coups, s_list, 4)
        cells4.append(cell)
        ok &= cell["ms_diag_maxabs"] < 1e-9 * (1.0 + cell["ms_diag_scale"])
        ok &= all(s >= -1e-12 for s in cell["sigma"])
        ok &= abs(cell["rate_root"] - cell["sigma"][0]) < 3e-7 * (1.0 + abs(cell["sigma"][0]))
        ok &= abs(cell["closed_a_SiiLam"] - cell["sigma"][0]) < 2e-7 * (1.0 + abs(cell["sigma"][0]))
        ok &= abs(cell["ell_marg_machine"] - cell["ell_marg_closed"]) < 3e-7 * (1.0 + abs(cell["ell_marg_closed"]))
        Lv, V = np.linalg.eig(A)
        R = A @ S + S @ A.T + np.diag([si * si for si in s_list])
        scale = max(float(np.max(np.abs(S))), 1e-12)
        lyap = float(np.max(np.abs(R))) / scale
        ok &= lyap < 1e-10
        cell["lyap"] = lyap
        print(f"{str(rates):>18} | {cell['sigma'][0]:8.5f} {cell['rate_root']:8.5f} "
              f"{cell['closed_a_SiiLam']:9.5f} | {cell['ell_marg_closed']:8.5f} "
              f"{cell['ratio']:7.4f} | "
              f"{cell['edges'][0][1]:+7.4f} {cell['edges'][0][2]:+7.4f} {cell['edges'][0][3]:+7.4f}")

    # ratios summary (T3: refutation quantified)
    ratios3 = sorted(c["ratio"] for c in cells3)
    ratios4 = sorted(c["ratio"] for c in cells4)
    neg_med3 = [c for c in cells3 if c["edges"][0][2] < -1e-12]
    print(f"\nT3 refutation summary: sigma_root/ell_marginal over N=3 cells: "
          f"min {ratios3[0]:.4f} max {ratios3[-1]:.4f} (1.0 = bet 3 as logged)")
    print(f"  over N=4 cells: min {ratios4[0]:.4f} max {ratios4[-1]:.4f}")
    print(f"  N=3 cells with NEGATIVE mediated edge term (0->3): {len(neg_med3)}")

    out = dict(status="OK" if ok else "CHECKS_FAILED",
               rotating_trap=rows, cells_N3=cells3, cells_N4=cells4,
               ratio_summary=dict(n3=dict(min=ratios3[0], max=ratios3[-1]),
                                  n4=dict(min=ratios4[0], max=ratios4[-1]),
                                  neg_mediated_N3=len(neg_med3)),
               hand_checks=tgt)
    p = HERE / "tic-ledger-chain-depth-results.json"
    p.write_text(json.dumps(out, indent=1, default=float))
    print("saved", p)
    if not ok:
        raise SystemExit(1)


if __name__ == "__main__":
    main()