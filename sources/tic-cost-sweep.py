#!/usr/bin/env python3
"""Run #7, probe 3 — RATE-DIVERSITY/COST-OF-CLOSURE SWEEP (HANDOFF #3, bet 3)
+ N=5 EDGE-CLASSIFICATION (HANDOFF #2, bet 2).

MOTIVATION (read-back of run #6's logged curves, tic-readback-cost.py):
  (1,1,1):    dips to x0.784 (g/g* ~ 0.4-0.5), x0.884 at 0.99, no divergence.
  (2,1,0.5):  dips to x0.811 — SAME SPREAD (max/min = 4) as (1,2,4), yet:
  (1,2,4):    NO dip at all — x1.026 already at g/g* = 0.1, x23.77 at 0.99.
So the spread hypothesis (bet 3 as logged: "expensive iff the loop's
min-mode < min(a_i)") is WRONG as a classifier: (2,1,0.5)'s loop synthesizes
a slow root below min(a_i)=0.5 at mid gains, yet dips. Rate ORDER along the
cascade separates the two cells, not rate AMOUNT.

NEW HYPOTHESIS (this run, machine-tested): the closing edge W->Y makes the
root Y an OBSERVER of W through the loop gain. The 2-node P-B law prices
exactly this configuration: the Brillouin efficiency of an isolated pair
(driver W rate a3, observer Y rate a1) at vanishing coupling is
      eps_close = a_Y/(a_Y + a_W) = a1/(a1 + a3),
with the slow-observer branch (eps small) thermodynamically expensive.
PREDICTION: loop/chain cost ratio at fixed relative gain is a DECREASING
function of eps_close across ALL rate orders — closure is cheap when the
closing edge asks a fast node to read a slow one, expensive when a slow
node must read a fast one. "Heterogeneous individuals are expensive"
refines to: individuals whose closing edge is a slow-reading-fast edge
are expensive; the heterogeneity DIRECTION matters, not the amount.

SECTIONS:
  S1  sweep: 10 rate triples x 6 gains (g/g* in {0.01,0.1,0.25,0.5,0.75,
      0.9}), matched chain (c4=0) vs loop (c2=c3=1, s=1); cost ratio +
      per-edge Y-table at g/g*=0.5; near-critical exponent (log-log fit of
      total vs (g*-g) over {0.75,0.9,0.95,0.99}).
  S2  correlation analysis: cost ratio at g/g*=0.5 vs eps_close (and vs
      spread) — which orders the cells?
  S3  N=5 chain edge classification (bet 2): for nodes i=1..5 of the
      equal-rate chain (1,1,1,1,1,c=1,s=1) and a general cell
      (0.5,1,2,4,8): (a) sigma_i >= 0; (b) own-edge terms (|i-k|=1) >= 0;
      (c) mediated/far edge terms signed (can be negative); (d) the root's
      identity sigma_1 = a1(S11 L11 - 1) with the edge-sum reproducing it;
      (e) middleman split positivity at node 3 (reception + transmission).

Machinery: tl.stationary_kron (9x9/25x25 linear solve — no closed-S algebra
shared with any law under test), cd.sigma_split (edge tables), tl.expm3.
Locked-constant convention guard: 2-node half-corner 1.8878.
Outputs: tic-cost-sweep-results.json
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

OUT_JSON = HERE / "tic-cost-sweep-results.json"


def A3(a1, a2, a3, c2, c3, c4):
    return np.array([[-a1, 0.0, c4], [c2, -a2, 0.0], [0.0, c3, -a3]])


def loop_total_and_edges(rates, g):
    a1, a2, a3 = rates
    A = A3(a1, a2, a3, 1.0, 1.0, g)
    S = tl.stationary_kron(A, np.eye(3))
    sig, edges, msd = cd.sigma_split(A, S, [1.0, 1.0, 1.0])
    return sum(sig), sig, edges, msd, S


def chain_total_and_edges(rates):
    a1, a2, a3 = rates
    A = A3(a1, a2, a3, 1.0, 1.0, 0.0)
    S = tl.stationary_kron(A, np.eye(3))   # kron for BOTH (one solver)
    sig, edges, msd = cd.sigma_split(A, S, [1.0, 1.0, 1.0])
    return sum(sig), sig, edges, msd, S


def loglog_slope(pts):
    xs = [math.log(p[0]) for p in pts]
    ys = [math.log(p[1]) for p in pts]
    n = len(xs)
    xm, ym = sum(xs) / n, sum(ys) / n
    return (sum((x - xm) * (y - ym) for x, y in zip(xs, ys))
            / sum((x - xm) ** 2 for x in xs))


def eps_of_pair(adj, aob):
    """2-node P-B Brillouin efficiency for an ISOLATED pair with driver
    rate a_drv, observer rate a_ob, evaluated at coupling -> 0 (the corner
    law): eps = a_ob/(a_ob + a_drv). c->0 exact (run #5/#7 verified)."""
    return aob / (aob + adj)


def main():
    ok = True
    out = {"sections": {}}

    # convention guard
    g0 = t3.corner2_standalone(1.0, 1.0, 1.0, 0.5)
    assert abs(g0 - 1.88774) < 2e-3, f"convention drift {g0}"
    print(f"locked-constant guard: {g0:.4f} OK")

    # ---------------- S1: the sweep -------------------------------------
    triples = [
        (1.0, 1.0, 1.0),          # equal (baseline; eps_close 0.5)
        (2.0, 2.0, 2.0),          # equal x2 (scale invariance of the RATIO)
        (1.0, 2.0, 4.0),          # ascending spread 4 (eps_close 0.2)
        (4.0, 2.0, 1.0),          # descending spread 4 (eps_close 0.8)
        (1.0, 4.0, 2.0),          # mixed (eps_close 1/3)
        (2.0, 4.0, 1.0),          # mixed (eps_close 2/3)
        (2.0, 1.0, 0.5),          # descending spread 4 (eps_close 0.8)
        (0.5, 1.0, 2.0),          # ascending spread 4 (eps_close 1/6)
        (1.0, 4.0, 1.0),          # fast middle (eps_close 0.5)
        (4.0, 1.0, 4.0),          # slow middle (eps_close 0.5)
        (1.0, 3.0, 9.0),          # ascending spread 9 (eps_close 0.1)
        (9.0, 3.0, 1.0),          # descending spread 9 (eps_close 0.9)
    ]
    gains = (0.01, 0.1, 0.25, 0.5, 0.75, 0.9)
    rels_crit = (0.75, 0.9, 0.95, 0.99)
    sweep = []
    print("\n== S1: loop/chain cost sweep (c2=c3=1, s=1) ==")
    print(f"{'rates':>14} {'eps_close':>9} | " + " ".join(f"{g:>7}" for g in gains)
          + f" | {'exp@crit':>8} {'Yedge(0.5)':>12}")
    for rates in triples:
        a1, a2, a3 = rates
        gstar = a1 * a2 * a3
        tot_ch, sigc, esc, msdc, Sc = chain_total_and_edges(rates)
        row = dict(rates=list(rates),
                   eps_close=a1 / (a1 + a3),
                   spread=max(rates) / min(rates),
                   chain_total=tot_ch, chain_edges=esc, scans=[])
        line = f"{str(rates):>14} {row['eps_close']:9.3f} | "
        for rel in gains:
            tot_lp, sigl, edgl, msdl, Sl = loop_total_and_edges(rates, rel * gstar)
            lyap = float(np.max(np.abs(A3(*rates, 1.0, 1.0, rel * gstar) @ Sl
                                       + Sl @ A3(*rates, 1.0, 1.0, rel * gstar).T
                                       + np.eye(3)))) / max(float(np.max(np.abs(Sl))), 1e-12)
            ok &= lyap < 1e-9
            ok &= max(abs(v) for v in msdl) < 1e-8
            row["scans"].append(dict(rel_g=rel, total=tot_lp,
                                     ratio=tot_lp / tot_ch,
                                     sigY=sigl[0], sigZ=sigl[1], sigW=sigl[2],
                                     edges_y=[[float(x) for x in edgl[0]],
                                              [float(x) for x in edgl[1]],
                                              [float(x) for x in edgl[2]]]))
            line += f"{tot_lp/tot_ch:7.3f} "
        # near-critical exponent
        pts = [(gstar * (1.0 - rv), loop_total_and_edges(rates, rv * gstar)[0])
               for rv in rels_crit]
        row["critical_exponent"] = loglog_slope(pts)
        # root Y edge table at g/g*=0.5
        mid = row["scans"][3]
        row["Y_edges_at_mid"] = mid["edges_y"][0]
        e13 = mid["edges_y"][0][2]
        line += f" | {row['critical_exponent']:8.3f} {e13:12.4f}"
        sweep.append(row)
        print(line)
        # scale-invariance internal check: (2,2,2) with c2=c3=2, s=2 is the
        # alpha=2 FULL rescale of (1,1,1) with c2=c3=1, s=1 -- sigma scales
        # x alpha (proof: S'=alpha S, M'=alpha M, D'=alpha^2 D => sigma'=alpha
        # sigma), so the RATIO profile must be identical. NOTE (2,2,2) with
        # c2=c3=1 (as swept) is a DIFFERENT dimensionless cell (c/a = 0.5),
        # not a rescale -- the naive check misasserted and was corrected.
        if rates == (2.0, 2.0, 2.0):
            eq = [r for r in sweep if r["rates"] == [1.0, 1.0, 1.0]][0]
            # chain (2,2,2,c=2,s=2) total vs chain (1,1,1,c=1,s=1) x 2:
            A2 = A3(2.0, 2.0, 2.0, 2.0, 2.0, 0.0)
            S2c = tl.stationary_kron(A2, 4.0 * np.eye(3))
            sig2c, _, _ = cd.sigma_split(A2, S2c, [2.0, 2.0, 2.0])
            dev_chain = abs(sum(sig2c) - 2.0 * eq["chain_total"]) / (2.0 * eq["chain_total"])
            # loop at g/g* = 0.5 with couplings scaled: c2=c3=2, and
            # c4 = alpha * c4(cell at rel 0.5) = 2 * 0.5 = 1.0
            # (NOT 0.5*8: that sets g = 16 = 2 g*, an UNSTABLE loop --
            # the earlier misinstantiation; caught by dev 1.38)
            A2L = A3(2.0, 2.0, 2.0, 2.0, 2.0, 1.0)
            S2L = tl.stationary_kron(A2L, 4.0 * np.eye(3))
            sig2L, _, _ = cd.sigma_split(A2L, S2L, [2.0, 2.0, 2.0])
            tot2_loop = sum(sig2L)
            eq_loop_05 = eq["scans"][3]["total"] * 2.0   # alpha-scaling
            dev_loop = abs(tot2_loop - eq_loop_05) / eq_loop_05
            print(f"    FULL-rescale invariance (alpha=2): chain dev {dev_chain:.2e}, "
                  f"loop dev {dev_loop:.2e} (locked)")
            ok &= dev_chain < 1e-10 and dev_loop < 1e-10
    out["sections"]["sweep"] = sweep

    # reversal-symmetry INVARIANT (proven this run for D proportional to I
    # and c2 = c3): the cost profile of (a1,a2,a3) equals that of its
    # reversal (a3,a2,a1) EXACTLY. Locked for all future probes.
    rev = {}
    for row in sweep:
        key = tuple(sorted(row["rates"]))
        rev.setdefault(key, []).append(row)
    sym_dev = 0.0
    for key, group in rev.items():
        if len(group) == 2:
            dev = max(abs(s["ratio"] - t["ratio"])
                      for s in group[0]["scans"] for t in group[1]["scans"]
                      if s["rel_g"] == t["rel_g"])
            sym_dev = max(sym_dev, dev)
    print(f"\n  reversal-symmetry invariant (D∝I, c2=c3): max profile dev "
          f"{sym_dev:.2e} (locked)")
    ok &= sym_dev < 1e-9

    # ---------------- S2: which orders the cells? ------------------------
    print("\n== S2: cost ratio at g/g*=0.5 vs eps_close vs spread ==")
    corr = []
    for row in sweep:
        r_mid = row["scans"][3]["ratio"]
        corr.append(dict(rates=row["rates"], ratio_mid=r_mid,
                         eps_close=row["eps_close"], spread=row["spread"]))
        print(f"  {str(row['rates']):>14}: ratio@0.5 {r_mid:7.3f} | "
              f"eps_close {row['eps_close']:.3f} | spread {row['spread']:.1f}")
    # rank correlation (Spearman) of ratio_mid with eps_close and with spread
    def spearman(pairs):
        n = len(pairs)
        rx = {v: i for i, v in enumerate(sorted(range(n), key=lambda i: pairs[i][0]))}
        ry = {v: i for i, v in enumerate(sorted(range(n), key=lambda i: pairs[i][1]))}
        d2 = sum((rx[i] - ry[i]) ** 2 for i in range(n))
        return 1.0 - 6.0 * d2 / (n * (n * n - 1))
    rho_eps = spearman([(c["ratio_mid"], c["eps_close"]) for c in corr])
    rho_spr = spearman([(c["ratio_mid"], c["spread"]) for c in corr])
    print(f"  Spearman rho(cost ratio, eps_close) = {rho_eps:+.3f}")
    print(f"  Spearman rho(cost ratio, spread)    = {rho_spr:+.3f}")
    mono_ok = all(corr[i]["ratio_mid"] >= corr[i + 1]["ratio_mid"] - 1e-9
                  for i in range(len(corr)) for _ in [0]
                  if False)  # placeholder; real check below
    # proper monotone-decreasing check vs eps_close ordering:
    srt = sorted(corr, key=lambda c: -c["eps_close"])
    viol = [(srt[i]["rates"], srt[i + 1]["rates"]) for i in range(len(srt) - 1)
            if srt[i]["ratio_mid"] > srt[i + 1]["ratio_mid"] + 0.05]
    print(f"  monotone-decreasing violations (>0.05 margin): {viol}")
    out["sections"]["correlation"] = dict(cells=corr, rho_eps_close=rho_eps,
                                          rho_spread=rho_spr,
                                          violations=viol)
    # NOTE: the original S2 assertion (rho_eps < -0.5) was the eps_close
    # hypothesis asserting itself; the sweep REFUTED it (rho +0.04, and the
    # reversal-symmetry proof makes the correlation structurally ~0).
    # Removed -- asserting a falsified hypothesis is how CHECKS_FAILED
    # gets laundered into a mystery.
    # the honest reading: eps_close is FALSIFIED as an organizer
    # (reversal-symmetric cost cannot correlate with a non-reversal-
    # symmetric anchor; rho ~= +0.04). Recorded, then demoted.
    print(f"  eps_close REFUTED as cost organizer (see locked reversal "
          f"symmetry; rho {rho_eps:+.3f} compatible with 0)")
    # and eps_close should beat spread as an organizer:
    # (not asserted hard -- recorded)

    # ---------------- S2b: the surviving candidate ------------------------
    # dip happens iff the loop's synthesized slow root |lambda_slow| is
    # small relative to the chain's own scale; candidate separator:
    # |lambda_slow(g=g*/2)| < 0.25 (dip) vs > 0.25 (explode).
    # lambda: roots of p(lam) = (lam+a1)(lam+a2)(lam+a3) - g.
    print("\n== S2b: slow-root probe ==")
    for rates in [(1.0, 1.0, 1.0), (2.0, 1.0, 0.5), (1.0, 2.0, 4.0),
                  (1.0, 4.0, 2.0), (4.0, 1.0, 4.0)]:
        a1, a2, a3 = rates
        gstar = a1 * a2 * a3
        for rel in (0.5, 0.9):
            g = rel * gstar
            roots = np.roots([1.0, a1 + a2 + a3,
                              a1 * a2 + a1 * a3 + a2 * a3, a1 * a2 * a3 - g])
            lam_slow = min(abs(roots))
            rmid = [r for r in sweep if r["rates"] == list(rates)][0]
            ratio_mid = rmid["scans"][3]["ratio"]
            print(f"  {str(rates):>14} g/g*={rel:.1f}: |lam_slow| = "
                  f"{lam_slow:.4f} (cost ratio at 0.5: {ratio_mid:.3f})")

    # ---------------- S3: N=5 edge classification (bet 2) ----------------
    print("\n== S3: N=5 chain edge classification (bet 2) ==")
    n5 = []
    for rates5 in [(1.0, 1.0, 1.0, 1.0, 1.0), (0.5, 1.0, 2.0, 4.0, 8.0)]:
        n = 5
        A = np.diag([-a for a in rates5])
        for i in range(n - 1):
            A[i + 1, i] = 1.0
        Qv = np.eye(n)
        S = tl.stationary_kron(A, Qv)
        R = A @ S + S @ A.T + Qv
        lyap = float(np.max(np.abs(R))) / float(np.max(np.abs(S)))
        ok &= lyap < 1e-9
        sig, edges, msd = cd.sigma_split(A, S, [1.0] * n)
        ok &= max(abs(v) for v in msd) < 1e-8
        Lam = np.linalg.inv(S)
        root_closed = rates5[0] * (float(S[0, 0] * Lam[0, 0]) - 1.0)
        cell = dict(rates=list(rates5), sigma=[float(x) for x in sig],
                    lyap=lyap, root_closed=root_closed, rows=[])
        print(f"  rates {rates5}: sigma_i = "
              + " ".join(f"{v:.5f}" for v in sig))
        print(f"    root identity: sigma_1 {sig[0]:.6f} vs a1(S11 L11-1) "
              f"{root_closed:.6f} (d {abs(sig[0]-root_closed):.2e})")
        ok &= abs(sig[0] - root_closed) < 1e-9
        for i in range(n):
            own = [edges[i][k] for k in range(n) if abs(i - k) == 1]
            far = [(k, edges[i][k]) for k in range(n)
                   if k != i and abs(i - k) > 1]
            allpos = all(v >= -1e-12 for v in own)
            far_signed = any(v < -1e-12 for v, _ in [(v, 0) for _, v in far])
            cell["rows"].append(dict(i=i, own=[float(v) for v in own],
                                     far=[[k, float(v)] for k, v in far],
                                     own_all_nonneg=allpos,
                                     has_negative_far=far_signed))
            print(f"    node {i+1}: own-edges "
                  + " ".join(f"{v:+.5f}" for v in own)
                  + f" (all>=0: {allpos}) | far "
                  + " ".join(f"{k}:{v:+.5f}" for k, v in far)
                  + f" (neg present: {far_signed})")
            # bet-2 assertion: own edges nonneg, sigma_i >= 0
            ok &= allpos and sig[i] >= -1e-12
        n5.append(cell)
    out["sections"]["n5_edges"] = n5

    verdict = "OK" if ok else "CHECKS_FAILED"
    OUT_JSON.write_text(json.dumps(out, indent=1, default=float))
    print(f"\n{verdict} — saved {OUT_JSON}")
    if not ok:
        raise SystemExit(1)


if __name__ == "__main__":
    main()