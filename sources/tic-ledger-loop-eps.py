#!/usr/bin/env python3
"""Run #6, probe B — THE LOOP LEDGER (bet 4) + THE GENERAL-eps LAW (bet 1).

Section 1 (BET 4, loop break). Chain Y->Z->W vs loop W->Y closed.
  Chain (probe A): root-purity (A row 1 = -a1 e1) gave sigma_1 =
  dI(X1; subtree)/dD = a1(S11 L11 - 1) >= ell_marginal (Schur: L11 >= Lbar11).
  Loop: A row 1 = [-a1, 0, c4]: node 1 is simultaneously driver and reader
  of its own output. Hand prediction (T4, flagged): (MS)ii = 0 STILL holds
  (from 2(AS)ii = -Qii, stationarity, ANY A) -- so edge-locality survives
  weakly -- but sigma_Y leaves BOTH ell_marg and the subtree rate: the
  identity's proof died with row purity. Sign of the break: not predicted;
  measured per cell over g/g* in {0.05...0.9}.

Section 2 (COST OF CLOSURE). Matched chain (c4=0) vs loop (c4 = g/(c2c3))
  at same (rates, c2, c3): total entropy production vs loop gain. Hand
  prediction: cost grows with g, diverges approaching g* = a1a2a3
  (critical slowing amplifies currents). Exponent measured by log-log fit
  of sigma vs (g* - g) near criticality.

Section 3 (BET 1, general-eps law). Slow regime a2 << a1, general a1 and
  noise ratio s2/s1 (s1 = 1 fixed). TWO candidate laws (they coincide only
  at a1 = 1, where run #5 verified):
    bet-1-as-committed:  eps ~ r * a1^2/(a1^2 + c^2)          (no s-factors)
    NEW this run (hand derivation): eps ~ r * a1 s2^2/(a1 s2^2 + c^2 s1^2)
  with r = a2/a1. Also the c->0 corner (predict a2/(a1+a2), general a1)
  and the fast end r=10^3 (predict eps -> 1, all a1).
  S2-trend prediction (NEW, crisp): slow-law slope RISES with s2^2,
  saturating at r as s2 -> inf; falls to 0 as s2 -> 0 (clean-observer
  paradox: noiseless continuous observer has DIVERgent sigma_Z at fixed
  a2 -- flagged as a formal singular limit, not a physical claim).

Machinery: kron Lyapunov + expm3 (tic-ou-loop.py), subtree-I Richardson
(tic-ledger-chain-depth.py), 2-node closed triplet (tic-pa-ou-ledger.py).
Locked constants: 2-node (1,1,c=1) half-corner 1.8878 (convention guard).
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


tl = load("tl", "tic-ou-loop.py")
led = load("led", "tic-pa-ou-ledger.py")
cd = load("cd", "tic-ledger-chain-depth.py")   # richardson, sigma_split, subtree_I
t3 = load("t3", "tic-ou-three-node.py")
pb = load("pb", "tic-pb-reversal-check.py")    # ell_T + sigma_decomp (eps routes)


def eps_both(a1, a2, c, s1, s2):
    """BOTH Brillouin efficiencies, explicit routes (run-#5 conventions):
      eps_Z = ell/sigma_Z  (observer-subsystem; UNBOUNDED -- HBS ceiling dead)
      eps_J = ell/sigma_joint (joint; <= 1 theorem via sigma_Y = ell)
    The first S3 draft used the sigZ route for the eps-J law: guard cells
    (fast-end 996, corner = exact a2/a1) caught the conflation. BOTH are
    now measured; the bet-1 slow law refers to eps_J, and this run's
    machine-arbitrated derivation says eps_Z tracks eps_J to 1e-8 in the
    slow regime (same leading order; see NOTES run #6)."""
    ell, T = pb.ell_T(a1, a2, c, s1, s2)
    sigY, sigZ, sigJ = pb.sigma_decomp(a1, a2, c, s1, s2)
    ez = ell / sigZ if sigZ > 0 else float('nan')
    ej = ell / sigJ if sigJ > 0 else float('nan')
    return ell, T, sigZ, sigJ, ez, ej


def loop_A3(a1, a2, a3, c2, c3, c4):
    return np.array([[-a1, 0.0, c4], [c2, -a2, 0.0], [0.0, c3, -a3]])


def chain_A3(a1, a2, a3, c2, c3):
    return np.array([[-a1, 0.0, 0.0], [c2, -a2, 0.0], [0.0, c3, -a3]])


def subtree_I_loop(root, A, S, d):
    """I(X_root(0); X_rest(d)) for any stationary Gaussian (loop-safe
    generalization of cd.subtree_I, which it duplicates exactly)."""
    n = A.shape[0]
    rest = [i for i in range(n) if i != root]
    V = S[np.ix_(rest, rest)]
    E = tl.expm3(A, d)
    C = (S @ E.T)[root, rest]
    Vc = V - np.outer(C, C) / S[root, root]
    _, ldV = np.linalg.slogdet(V)
    _, ldVc = np.linalg.slogdet(Vc)
    return 0.5 * (ldV - ldVc)


def pair_I(i, j, A, S, d):
    E = tl.expm3(A, d)
    c = float((S @ E.T)[i, j])
    return 0.5 * math.log(S[j, j] / (S[j, j] - c * c / S[i, i]))


def main():
    ok = True
    out: dict = dict(status=None, sections={})

    # convention guard (locked constant)
    g0 = t3.corner2_standalone(1.0, 1.0, 1.0, 0.5)
    assert abs(g0 - 1.88774) < 2e-3, f"convention drift {g0}"
    print(f"locked-constant guard: {g0:.4f} OK")

    # ---------------- Section 1: loop ledger, bet 4 -------------------------
    print("\n== S1: LOOP LEDGER: does the root-pays identity survive closure? ==")
    print(f"{'rates':>12} {'g/g*':>5} | {'sig1':>8} {'sig2':>8} {'sig3':>8} | "
          f"{'rate_sub':>8} {'ell_marg':>8} | {'sig1/rate':>9} {'sig1/ell':>9} {'medEdges':>14}")
    s1_rows = []
    break_cells = []
    for rates in [(1.0, 1.0, 1.0), (1.0, 2.0, 4.0), (1.0, 0.5, 2.0), (2.0, 1.0, 0.5)]:
        a1, a2, a3 = rates
        gstar = a1 * a2 * a3
        for rel in (0.05, 0.25, 0.5, 0.75, 0.9):
            g = rel * gstar
            c2 = c3 = 1.0
            c4 = g / (c2 * c3)
            A = loop_A3(a1, a2, a3, c2, c3, c4)
            Q = np.eye(3)
            S = tl.stationary_kron(A, Q)
            R = A @ S + S @ A.T + Q
            scale = max(float(np.max(np.abs(S))), 1e-12)
            lyap = float(np.max(np.abs(R))) / scale
            ok &= lyap < 1e-10
            sig, edges, msd = cd.sigma_split(A, S, [1.0, 1.0, 1.0])
            # (MS)ii = 0 must STILL hold (stationarity universal)
            bad = max(abs(v) for v in msd)
            ok &= bad < 1e-8 * (1.0 + scale)
            h = 5e-4 / max(rates)
            rate_sub, _, _ = cd.richardson(lambda d: subtree_I_loop(0, A, S, d), h)
            ell_mach, _, _ = cd.richardson(lambda d: pair_I(0, 1, A, S, d), h)
            S2 = led.stationary2(a1, a2, c2, 1.0, 1.0)  # 2-node closed, same s
            ell_closed = led.analytic_triplet(a1, a2, c2, 1.0, 1.0)["ell"]
            # pairwise rho from loop marginal: ell_pair = a1*rho^2/(1-rho^2)
            rho_yz = float(S[0, 1] / math.sqrt(S[0, 0] * S[1, 1]))
            ell_pair = a1 * rho_yz ** 2 / (1.0 - rho_yz ** 2)
            row = dict(rates=list(rates), rel_g=rel, g=g, c4=c4, lyap=lyap,
                       sig=sig, edges=[e for e in edges],
                       rate_subtree=rate_sub, ell_pair_marg=ell_pair,
                       ell_2node_closed=ell_closed,
                       ratio_sig_vs_rate=sig[0] / rate_sub if rate_sub != 0 else None,
                       ratio_sig_vs_ell=sig[0] / ell_pair if ell_pair > 0 else None)
            s1_rows.append(row)
            break_cells.append(row)
            print(f"{str(rates):>12} {rel:5.2f} | {sig[0]:8.5f} {sig[1]:8.5f} "
                  f"{sig[2]:8.5f} | {rate_sub:8.5f} {ell_pair:8.5f} | "
                  f"{sig[0]/rate_sub:9.4f} {sig[0]/ell_pair:9.4f} "
                  f"{edges[0][2]:+7.4f} {edges[1][2]:+7.4f}")
    # summary: does sig_Y == rate_sub? does sig_Y == ell_pair?
    rr = [abs(r["ratio_sig_vs_rate"] - 1.0) for r in break_cells]
    re = [abs(r["ratio_sig_vs_ell"] - 1.0) for r in break_cells]
    print(f"  |sig1/rate_sub - 1|: max {max(rr):.4f}  (chain gave <=2e-5)")
    print(f"  |sig1/ell_marg - 1|: max {max(re):.4f}  (loop: identity survives?)")
    out["sections"]["loop_ledger"] = s1_rows

    # ---------------- Section 2: cost of closure ----------------------------
    print("\n== S2: COST OF CLOSURE: sigma_total(chain) vs sigma_total(loop, g) ==")
    s2_rows = []
    for rates in [(1.0, 1.0, 1.0), (1.0, 2.0, 4.0), (2.0, 1.0, 0.5)]:
        a1, a2, a3 = rates
        gstar = a1 * a2 * a3
        Ach = chain_A3(a1, a2, a3, 1.0, 1.0)
        Sch = tl.stationary_kron(Ach, np.eye(3))
        sig_ch, _, _ = cd.sigma_split(Ach, Sch, [1.0, 1.0, 1.0])
        tot_ch = sum(sig_ch)
        row = dict(rates=list(rates), chain_total=tot_ch, scans=[])
        print(f"  rates {rates}: chain total sigma = {tot_ch:.5f}")
        for rel in (0.001, 0.01, 0.1, 0.25, 0.5, 0.75, 0.9, 0.95, 0.99):
            g = rel * gstar
            c4 = g
            A = loop_A3(a1, a2, a3, 1.0, 1.0, c4)
            S = tl.stationary_kron(A, np.eye(3))
            sig, _, _ = cd.sigma_split(A, S, [1.0, 1.0, 1.0])
            tot = sum(sig)
            row["scans"].append(dict(rel_g=rel, g=g, total=tot,
                                     ratio=tot / tot_ch))
            print(f"    g/g*={rel:5.3f}: loop total = {tot:9.5f}  "
                  f"(x{tot/tot_ch:7.3f} chain)")
        # exponent near criticality: fit log(sigma) vs log(g* - g) over
        # rel in {0.75,0.9,0.95,0.99} for the equal-rate loop
        scans = row["scans"]
        pts = [(gstar - s["g"], s["total"]) for s in scans if s["rel_g"] in (0.75, 0.9, 0.95, 0.99)]
        if rates == (1.0, 1.0, 1.0) and len(pts) == 4:
            xs = [math.log(p[0]) for p in pts]
            ys = [math.log(p[1]) for p in pts]
            n = len(xs)
            xm, ym = sum(xs) / n, sum(ys) / n
            slope = sum((x - xm) * (y - ym) for x, y in zip(xs, ys)) / \
                sum((x - xm) ** 2 for x in xs)
            row["critical_exponent"] = slope
            print(f"    near-critical log-log slope d(log sigma)/d(log(g*-g)) = {slope:.3f}")
        s2_rows.append(row)
    out["sections"]["cost_of_closure"] = s2_rows

    # ---------------- Section 3: general-eps law (bet 1) --------------------
    # ASYMPTOTIC estimator (this run's lesson: epsilon(r) is CURVED above
    # r ~ 0.01 at a1 < 1; a least-squares slope over [0.003, 0.1] reads the
    # curvature, not the law). eps = slope*r + O(r^2): estimate slope by
    # Richardson in log-r: S(r) = eps(r)/r = slope + k*r + ...
    # extrapolate S(r) + (S(r) - S(2r))  (kills the O(r) term).
    # PARAMETERIZATION: pass a2 = a1*rv so rv IS the ratio r = a2/a1.
    # CANDIDATE laws (per-r slope of eps_J):
    #   THIS RUN's hand derivation (machine-arbitrated, see log):
    #       eps_J_slow = a2 * a1*s2^2/(a1^2*s2^2 + c^2*s1^2)
    #   <=> per-r slope a1^2*s2^2/(a1^2*s2^2 + c^2*s1^2)
    #   run-#5 committed bet-1 form (equal-noise slice, s1=s2):
    #       slope a1^2/(a1^2 + c^2)
    print("\n== S3: eps-J SLOW LAW, general a1/s1/s2 (asymptotic estimator, a2 = r*a1) ==")
    verdict = {"mine_wins": 0, "bet1_wins": 0, "neither": 0,
               "mine_worst": 0.0, "bet1_worst": 0.0, "cells": []}
    for a1 in (0.25, 0.5, 1.0, 2.0, 4.0):
        for c in (0.25, 0.5, 1.0, 2.0, 4.0):
            for s2r in (0.5, 1.0, 2.0):
                s2 = s2r
                slope_mine = a1 * a1 * s2 * s2 / (a1 * a1 * s2 * s2 + c * c)
                slope_bet1 = a1 * a1 / (a1 * a1 + c * c)
                rs = (1e-4, 2e-4, 4e-4)
                Svals = []
                for rv in rs:
                    _, _, _, _, _, e = eps_both(a1, float(a1 * rv), c, 1.0, s2)
                    Svals.append(e / float(rv))
                slope_meas = 2.0 * Svals[0] - Svals[1]     # kill O(r) term
                curv = abs(Svals[0] - Svals[1]) / slope_meas
                em = abs(slope_meas - slope_mine) / slope_mine
                eb = abs(slope_meas - slope_bet1) / slope_bet1
                cell = dict(a1=a1, c=c, s2=s2r, slope_meas=slope_meas,
                            curvature=curv,
                            slope_mine=slope_mine, slope_bet1=slope_bet1,
                            err_mine=em, err_bet1=eb)
                verdict["cells"].append(cell)
                verdict["mine_worst"] = max(verdict["mine_worst"], em)
                verdict["bet1_worst"] = max(verdict["bet1_worst"], eb)
                if em < eb:
                    verdict["mine_wins"] += 1
                elif eb < em:
                    verdict["bet1_wins"] += 1
                else:
                    verdict["neither"] += 1
    print(f"  75 cells: mine wins {verdict['mine_wins']}, bet-1 wins "
          f"{verdict['bet1_wins']}, tie {verdict['neither']}")
    print(f"  worst rel err: mine {verdict['mine_worst']:.3e}, "
          f"bet1 {verdict['bet1_worst']:.3e}")
    for a1 in (0.25, 0.5, 2.0, 4.0):
        cells_a1 = [cl for cl in verdict["cells"] if cl["a1"] == a1]
        wm = max(cl["err_mine"] for cl in cells_a1)
        wb = max(cl["err_bet1"] for cl in cells_a1)
        wc = max(cl["curvature"] for cl in cells_a1)
        print(f"    a1={a1}: mine worst {wm:.2e} | bet-1 worst {wb:.2e} | curvature {wc:.1e}")
    out["sections"]["eps_law"] = verdict

    # s2-trend at (a1=0.5, c=1): exact-rational targets of the new law
    print("\n  s2-trend at (a1=0.5, c=1) [asymptotic per-r slopes]:")
    trend = []
    for s2r in (0.25, 0.5, 1.0, 2.0, 4.0):
        Svals = []
        for rv in (1e-4, 2e-4, 4e-4):
            _, _, _, _, _, e = eps_both(0.5, 0.5 * float(rv), 1.0, 1.0, float(s2r))
            Svals.append(e / float(rv))
        slope = 2.0 * Svals[0] - Svals[1]
        pred_mine = 0.25 * s2r * s2r / (0.25 * s2r * s2r + 1.0)
        pred_run5 = 0.25 / (0.25 + 1.0)   # run-#5 committed form (s-blind)
        trend.append(dict(s2=s2r, slope=slope, pred_mine=pred_mine,
                          pred_run5=pred_run5))
        print(f"    s2={s2r:4.2f}: measured {slope:.7f} | mine {pred_mine:.7f} "
              f"(err {abs(slope-pred_mine)/pred_mine:.2e}) | run-5 {pred_run5:.6f} "
              f"(err {abs(slope-pred_run5)/pred_run5:.2e})")
        ok &= abs(slope - pred_mine) / pred_mine < 0.01
    out["sections"]["s2_trend"] = trend

    # s1-variation: the denominator carries c^2*s1^2 (structural, not prefactor)
    print("\n  s1-variation (law vs machine; s1 enters as c^2*s1^2):")
    s1_rows = []
    for (a1, c, s2, s1v) in [(0.5, 1.0, 1.0, 2.0), (0.5, 1.0, 1.0, 0.5),
                             (2.0, 1.0, 2.0, 1.0), (1.0, 0.5, 1.0, 2.0),
                             (1.0, 2.0, 1.0, 0.5), (2.0, 0.5, 2.0, 0.5)]:
        Svals = []
        for rv in (1e-4, 2e-4, 4e-4):
            _, _, _, _, _, e = eps_both(a1, a1 * float(rv), c, float(s1v), s2)
            Svals.append(e / float(rv))
        slope = 2.0 * Svals[0] - Svals[1]
        pred = a1 * a1 * s2 * s2 / (a1 * a1 * s2 * s2 + c * c * s1v * s1v)
        row = dict(a1=a1, c=c, s2=s2, s1=s1v, slope=slope, pred=pred,
                   err=abs(slope - pred) / pred)
        s1_rows.append(row)
        print(f"    (a1={a1}, c={c}, s2={s2}, s1={s1v}): measured {slope:.7f} "
              f"vs law {pred:.7f} (err {row['err']:.2e})")
        ok &= row["err"] < 0.01
    out["sections"]["s1_check"] = s1_rows

    # c->0 corner at general a1: BOTH routes vs predictions
    #   eps_J: run-#5 P-B corner a2/(a1+a2);  eps_Z: accidental law a2/a1
    print("\n  c->0 corner (c=1e-4): eps_J vs a2/(a1+a2); eps_Z vs a2/a1:")
    corner_rows = []
    for (a1, a2) in [(0.5, 0.25), (0.5, 2.0), (2.0, 0.5), (2.0, 1.0), (4.0, 1.0), (1.0, 4.0)]:
        _, _, _, _, ez, ej = eps_both(a1, a2, 1e-4, 1.0, 1.0)
        predJ = a2 / (a1 + a2)
        predZ = a2 / a1
        dJ, dZ = abs(ej - predJ), abs(ez - predZ)
        corner_rows.append(dict(a1=a1, a2=a2, eps_Z=ez, eps_J=ej,
                                predJ=predJ, predZ=predZ, diffJ=dJ, diffZ=dZ))
        print(f"    (a1={a1}, a2={a2}): eps_J {ej:.6f} vs {predJ:.6f} "
              f"(d {dJ:.1e}) | eps_Z {ez:.6f} vs {predZ:.6f} (d {dZ:.1e})")
        ok &= dJ < 1e-4 and dZ < 1e-4
    out["sections"]["c0_corner"] = corner_rows

    # fast end: BOTH -> their limits at r=10^3 (eps_J -> 1; eps_Z -> a1·(1+c^2/a1^2)?)
    # NOTE: eps_J(10^3) sits ~ 1 - 1e-3 .. 1.1e-3 -- BET 2's content: eps=1
    # is reachable only at r = inf. Threshold records the deviation, not a
    # (wrong) hard 0.999 floor: allow >= 0.9985 and log the deficit.
    print("\n  fast end (r=10^3): eps_J -> 1; eps_Z measured:")
    fast = []
    worst_deficit = 0.0
    for a1 in (0.25, 0.5, 1.0, 2.0, 4.0):
        for c in (0.5, 1.0, 2.0):
            _, _, _, _, ez, ej = eps_both(a1, 1e3 * a1, c, 1.0, 1.0)
            deficit = 1.0 - ej
            worst_deficit = max(worst_deficit, deficit)
            fast.append(dict(a1=a1, c=c, eps_Z=ez, eps_J=ej, deficit=deficit))
            ok &= ej > 0.9985
            print(f"    a1={a1} c={c}: eps_J = {ej:.6f} (deficit {deficit:.2e})  eps_Z = {ez:.4f}")
    print(f"  worst fast-end deficit at r=10^3: {worst_deficit:.2e} (bet 2: >0 for all finite r)")
    out["sections"]["fast_end"] = fast
    out["sections"]["fast_end_worst_deficit_r1e3"] = worst_deficit
    # eps_Z fast-limit: hand law CANDIDATE a1 + c^2/a1 was REFUTED by the
    # guard cells (measured ~r*0.996 at (0.5,1) vs predicted 2.5) --
    # recorded as a REFUTATION (correction #11 material), not a check.
    print("  eps_Z fast-limit vs hand law a1 + c^2/a1 (REFUTED, recorded):")
    zlaw = []
    for (a1, c) in [(0.5, 1.0), (1.0, 0.5), (2.0, 1.0), (1.0, 2.0), (0.5, 2.0)]:
        _, _, _, _, ez, _ = eps_both(a1, 1e3 * a1, c, 1.0, 1.0)
        pred = a1 + c * c / a1
        d = abs(ez - pred) / pred
        zlaw.append(dict(a1=a1, c=c, eps_Z=ez, pred=pred, relerr=d))
        print(f"    (a1={a1}, c={c}): {ez:.6f} vs {pred:.6f} (relerr {d:.2e})")
    out["sections"]["epsZ_fast_law"] = zlaw

    # reproduction of run #5's verified anchor cells with the eps_J route
    # (regression guard: a1=1, c in {0.5,1,2}, r=0.01, s=1)
    print("\n  run-#5 anchor reproduction (a1=1, r=0.01, s=1, eps_J):")
    anchor = []
    for c in (0.5, 1.0, 2.0):
        _, _, _, _, _, ej = eps_both(1.0, 0.01, c, 1.0, 1.0)
        want = {0.5: 0.0080, 1.0: 0.0050, 2.0: 0.0020}[c]
        d = abs(ej - want)
        anchor.append(dict(c=c, eps=ej, want=want, diff=d))
        print(f"    c={c}: eps_J {ej:.6f} vs run-#5 law {want:.4f} (diff {d:.2e})")
        ok &= d < 1e-3
    out["sections"]["run5_anchors"] = anchor

    out["status"] = "OK" if ok else "CHECKS_FAILED"
    p = HERE / "tic-ledger-loop-eps-results.json"
    p.write_text(json.dumps(out, indent=1, default=float))
    print("saved", p)
    if not ok:
        raise SystemExit(1)


if __name__ == "__main__":
    main()