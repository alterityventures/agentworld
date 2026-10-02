#!/usr/bin/env python3
"""Run #8, probe 5 — CRITICALITY COST LIMIT: does the loop total diverge
at g -> g*, or saturate? (closes the campaign's stated open item: the
"WHY the -0.15 branch grows" question, superseded by the exponent -> 0
finding of probes 3-4.)

THEORY UNDER TEST (hand, then machine):
  As g -> g*, the stationary S DIVERGES along the soft direction
  (circulant: S11 = 1/[2(a-c)] -> inf; the STATE diverges). But the
  DISSIPATION may not: M = A + D S^-1 annihilates the soft eigenchannel
  EXACTLY in the rotation-pure case (probe-2 identity), and in the
  general case |Mslow| ~ |lam| (locked kappa = 1.00, probe 1 S4b) -- so
  the soft-channel contribution to sigma = Tr(M S M^T D^-1) scales like
  |Mslow|^2 x S_soft ~ lam^2 x (1/lam^2) = O(1): BOUNDED.
  PREDICTION: sigma_total approaches a FINITE limit as g -> g* on every
  rate structure (no dissipation singularity; criticality is
  thermodynamically bounded in the loop), while S itself diverges
  (state singularity without a cost singularity).
MEASURES: total sigma, per-node sigma, trace(S), and the log-log slopes
  of BOTH vs slack = (g* - g)/g* over rel in {0.999, 0.9999, 0.99999,
  0.999999} for four cells. S diverges (slope ~ -1 or shallower); sigma
  slope -> 0 IF the prediction holds.
ALSO: the 2-NODE pair at gain-free criticality (a2 -> a1? no -- 2-node
  has no gain loop; instead the EQUAL-RATE CIRCULANT cell c = 0.9999 via
  the closed law 3c^2/(2a+c) as anchor of the limit value at c -> a).
Outputs: tic-loop-critlimit-results.json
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

OUT_JSON = HERE / "tic-loop-critlimit-results.json"


def A3(a1, a2, a3, c2, c3, c4):
    return np.array([[-a1, 0.0, c4], [c2, -a2, 0.0], [0.0, c3, -a3]])


def cell(rates, rel, c2=1.0, c3=1.0):
    a1, a2, a3 = rates
    gstar = a1 * a2 * a3
    c4 = rel * gstar / (c2 * c3)
    A = A3(a1, a2, a3, c2, c3, c4)
    S = tl.stationary_kron(A, np.eye(3))
    R = A @ S + S @ A.T + np.eye(3)
    lyap = float(np.max(np.abs(R))) / max(float(np.max(np.abs(S))), 1e-12)
    assert lyap < 1e-6, lyap
    sig, edges, msd = cd.sigma_split(A, S, [1.0, 1.0, 1.0])
    return dict(rel=rel, total=float(sum(sig)),
                sig=[float(x) for x in sig],
                S_trace=float(np.trace(S)), lyap=lyap)


def loglog_slope(pts):
    xs = [math.log(p[0]) for p in pts]
    ys = [math.log(p[1]) for p in pts]
    n = len(xs)
    xm, ym = sum(xs) / n, sum(ys) / n
    return (sum((x - xm) * (y - ym) for x, y in zip(xs, ys))
            / sum((x - xm) ** 2 for x in xs))


def main():
    ok = True
    out = {"sections": {}}

    g0 = t3.corner2_standalone(1.0, 1.0, 1.0, 0.5)
    assert abs(g0 - 1.88774) < 2e-3, f"convention drift {g0}"
    print(f"locked-constant guard: {g0:.4f} OK")

    # circulant anchor: closed-law limit as c -> a (sigma -> a), S diverges
    print("\n== circulant anchor (a=1): sigma -> 1 finite, S11 -> inf ==")
    a = 1.0
    anch = []
    for c in (0.999, 0.9999, 0.99999):
        P = np.zeros((3, 3))
        P[0, 2] = P[1, 0] = P[2, 1] = 1.0
        A = -a * np.eye(3) + c * P
        S = tl.stationary_kron(A, np.eye(3))
        lyap = float(np.max(np.abs(A @ S + S @ A.T + np.eye(3)))) \
            / float(np.max(np.abs(S)))
        ok &= lyap < 1e-6
        sig, _, _ = cd.sigma_split(A, S, [1.0, 1.0, 1.0])
        tot = float(sum(sig))
        want = 3.0 * c * c / (2.0 * a + c)
        dev = abs(tot - want) / want
        ok &= dev < 1e-12 * max(1.0, want / 1e-3) or dev < 1e-9
        anch.append(dict(c=c, S11=float(S[0, 0]), total=tot, want=want, dev=dev))
        print(f"  c = {c}: S11 = {S[0, 0]:.4e} (diverging) | sigma {tot:.10f} "
              f"vs law {want:.10f} (rel {dev:.1e}; limit a = 1)")
    out["sections"]["circulant_anchor"] = anch

    # the four cells: sigma vs slack; S vs slack
    print("\n== sigma_total and trace(S) vs slack (log-log slopes) ==")
    cells4 = [(1.0, 1.0, 1.0), (2.0, 1.0, 0.5), (1.0, 2.0, 4.0),
              (1.0, 3.0, 9.0), (2.0, 2.0, 2.0)]
    rels = (0.999, 0.9999, 0.99999, 0.999999)
    rows = []
    for rates in cells4:
        a1, a2, a3 = rates
        gstar = a1 * a2 * a3
        pts = []
        for rel in rels:
            c = cell(rates, rel)
            pts.append(c)
        slacks = [gstar * (1.0 - p["rel"]) for p in pts]
        sig_sl = loglog_slope(list(zip(slacks, [p["total"] for p in pts])))
        s_sl = loglog_slope(list(zip(slacks, [p["S_trace"] for p in pts])))
        # last-pair slopes (cleanest near-limit)
        sig_last = loglog_slope([(slacks[i], pts[i]["total"]) for i in (2, 3)])
        s_last = loglog_slope([(slacks[i], pts[i]["S_trace"]) for i in (2, 3)])
        row = dict(rates=list(rates),
                   totals=[p["total"] for p in pts],
                   sigmas=[p["sig"] for p in pts],
                   S_traces=[p["S_trace"] for p in pts],
                   slope_sigma_all=sig_sl, slope_sigma_last=sig_last,
                   slope_S_all=s_sl, slope_S_last=s_last)
        rows.append(row)
        print(f"  {str(rates):>14}: sigma "
              + " -> ".join(f"{p['total']:.4f}" for p in pts)
              + f" | slope(sigma) last-pair {sig_last:+.4f} | trace(S) "
              f"{pts[0]['S_trace']:.3e} -> {pts[3]['S_trace']:.3e} "
              f"| slope(S) last-pair {s_last:+.4f}")
    out["sections"]["critlimit"] = rows

    # interpretation guard: if sigma(last-pair slope) is drifting toward 0
    # or negative while slope(S) stays strongly negative, the finite-limit
    # prediction holds. NOT asserted; the numbers speak.
    verdict = "OK" if ok else "CHECKS_FAILED"
    OUT_JSON.write_text(json.dumps(out, indent=1, default=float))
    print(f"\n{verdict} — saved {OUT_JSON}")
    if not ok:
        raise SystemExit(1)


if __name__ == "__main__":
    main()