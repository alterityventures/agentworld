#!/usr/bin/env python3
"""Run #8, probe 4 — THE CORRECTED SEPARATOR (bet-1 replacement) + the
(2,2,2)-anomaly kill via the proper full-rescale cell.

CONTEXT (probes 1-3, this run): the run-#7 lam_slow separator is REFUTED
(cost ratio varies x2-8 at IDENTICAL lam under coupling splits); near-
critical exponents -> 0 on BOTH branches (no divergence anywhere; run-#7's
-0.15/-0.03 were window curvature). The dip/explode distinction must then
be the LEVEL of the loop's cost profile at fixed gain. Probe-1 S2 showed
the level responds to coupling distribution; the leading mechanical
candidate (mine): ROTATION PURITY OF M IN THE SLOW SECTOR -- the dip
branch's slow mode is annihilated by M (exact in the circulant case:
M·1 = 0), and the explode cells' |Mslow| ~ |lam| (locked, kappa ~ 1.00)
means their slow mode retains a FULL drift-scale current. The natural
dimensionless separator: rho_M := |mSoft| / |lam_slow| (fraction of the
slow mode's drift scale that survives as current).

PREDICTIONS (measured, then classified, NOT asserted):
  P1: sweep cells' dip/explode label (from run-#7 measured ratios at
      g/g* = 0.5, threshold ratio < 1.0 = dip) separates by rho_M with a
      clean gap: dip cells small rho_M (~0.14), explode large (~0.5-1.0).
  P2: the (2,2,2,c=1) cell explodes DESPITE equal rates because
      dimensionless c/a = 0.5 halves the loop-gain slack (g* rises with
      a^3); the PROPER alpha=2 full-rescale of (1,1,1,c=1) is
      (2,2,2,c=2,s=2) at matched g/g* -- its ratio profile should EQUAL
      the (1,1,1)-cell profile EXACTLY (locked full-rescale invariance).
  P3: on the 5 coupling splits ((2,2,2), matched split chains): rho_M
      varies monotonically with the split while lam is FIXED -- the
      per-node mechanism the separator must eventually reduce to.
Outputs: tic-loop-separator-results.json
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

OUT_JSON = HERE / "tic-loop-separator-results.json"


def A3(a1, a2, a3, c2, c3, c4):
    return np.array([[-a1, 0.0, c4], [c2, -a2, 0.0], [0.0, c3, -a3]])


def soft_pair(A):
    vals, vecs = np.linalg.eig(A)
    cands = [i for i in range(len(vals)) if abs(vals[i].imag) < 1e-8]
    assert cands, vals
    idx = min(cands, key=lambda i: abs(vals[i].real))
    v = np.array(vecs[:, idx].real).copy()
    vals2, vecs2 = np.linalg.eig(A.T)
    cands2 = [i for i in range(len(vals2)) if abs(vals2[i].imag) < 1e-8]
    assert cands2, vals2
    idx2 = min(cands2, key=lambda i: abs(np.real(vals2[i])))
    w = np.array(vecs2[:, idx2].real).copy()
    w = w / (w @ v)
    return v, w, float(np.real(vals[idx]))


def cell(rates, rel, c2, c3, s_list=None):
    a1, a2, a3 = rates
    gstar = a1 * a2 * a3
    c4 = rel * gstar / (c2 * c3)
    A = A3(a1, a2, a3, c2, c3, c4)
    s_list = s_list or [1.0, 1.0, 1.0]
    Q = np.diag([s * s for s in s_list])
    S = tl.stationary_kron(A, Q)
    R = A @ S + S @ A.T + Q
    lyap = float(np.max(np.abs(R))) / max(float(np.max(np.abs(S))), 1e-12)
    assert lyap < 1e-9, lyap
    sig, edges, msd = cd.sigma_split(A, S, s_list)
    chainA = np.array([[-a1, 0.0, 0.0], [c2, -a2, 0.0], [0.0, c3, -a3]])
    Sch = tl.stationary_kron(chainA, Q)
    sig_ch, _, msd_ch = cd.sigma_split(chainA, Sch, s_list)
    assert max(abs(x) for x in msd_ch) < 1e-8
    v, w, lam = soft_pair(A)
    D = np.diag([s * s / 2.0 for s in s_list])
    M = A + D @ np.linalg.inv(S)
    msoft = float(w @ (M @ v))
    return dict(rates=list(rates), c2=c2, c3=c3, rel=rel,
                total=float(sum(sig)), chain_total=float(sum(sig_ch)),
                ratio=float(sum(sig)) / float(sum(sig_ch)),
                lam=lam, msoft=msoft, rho_M=abs(msoft) / abs(lam),
                sig=[float(x) for x in sig],
                sig_chain=[float(x) for x in sig_ch], lyap=lyap)


def main():
    ok = True
    out = {"sections": {}}

    g0 = t3.corner2_standalone(1.0, 1.0, 1.0, 0.5)
    assert abs(g0 - 1.88774) < 2e-3, f"convention drift {g0}"
    print(f"locked-constant guard: {g0:.4f} OK")

    triples = [(1.0, 1.0, 1.0), (2.0, 2.0, 2.0), (1.0, 2.0, 4.0),
               (4.0, 2.0, 1.0), (1.0, 4.0, 2.0), (2.0, 4.0, 1.0),
               (2.0, 1.0, 0.5), (0.5, 1.0, 2.0), (1.0, 4.0, 1.0),
               (4.0, 1.0, 4.0), (1.0, 3.0, 9.0), (9.0, 3.0, 1.0)]
    rows = []
    print("\n== P1: separator across the 12 sweep cells (rel 0.5, c2=c3=1) ==")
    for rates in triples:
        c = cell(rates, 0.5, 1.0, 1.0)
        label = "dip" if c["ratio"] < 1.0 else "EXPLODE"
        rows.append(c | {"label": label})
        print(f"  {str(rates):>14}: ratio {c['ratio']:8.3f} [{label:7}] | "
              f"lam {c['lam']:.5f} | |msoft| {abs(c['msoft']):.5f} | "
              f"rho_M {c['rho_M']:.4f}")
    out["sections"]["sweep12"] = rows
    dips = sorted(c["rho_M"] for c in rows if c["label"] == "dip")
    explodes = sorted(c["rho_M"] for c in rows if c["label"] == "EXPLODE")
    print(f"  rho_M dip range: [{dips[0]:.4f}, {dips[-1]:.4f}] | explode: "
          f"[{explodes[0]:.4f}, {explodes[-1]:.4f}]")
    if dips and explodes:
        gap = explodes[0] - dips[-1]
        print(f"  gap between classes: {gap:+.4f} "
              f"({'CLEAN' if gap > 0 else 'OVERLAP/REFUTED'})")
        out["sections"]["gap"] = gap
    # NOT asserted: the separator's quality is a RESULT to report.

    # ---- P2: the proper alpha=2 full-rescale cell -------------------------
    print("\n== P2: (2,2,2,c=2,s=2) is the alpha=2 rescale of (1,1,1,c=1,s=1) ==")
    base = cell((1.0, 1.0, 1.0), 0.5, 1.0, 1.0)
    resc = cell((2.0, 2.0, 2.0), 0.5, 2.0, 2.0, s_list=[2.0, 2.0, 2.0])
    dev = abs(resc["ratio"] - base["ratio"])
    # sigma scales by alpha: total_2 = 2 * total_1 (proof: S'=aS, M'=aM, D'=a^2 D)
    dev_tot = abs(resc["total"] - 2.0 * base["total"]) / (2.0 * base["total"])
    print(f"  (1,1,1,c=1,s=1): total {base['total']:.6f} ratio {base['ratio']:.6f}")
    print(f"  (2,2,2,c=2,s=2): total {resc['total']:.6f} ratio {resc['ratio']:.6f} "
          f"| ratio dev {dev:.2e} | x2-total dev {dev_tot:.2e}")
    ok &= dev < 1e-9 and dev_tot < 1e-9
    naive = cell((2.0, 2.0, 2.0), 0.5, 1.0, 1.0)
    print(f"  (2,2,2,c=1,s=1) NAIVE (different dimensionless cell): ratio "
          f"{naive['ratio']:.6f} -- NOT a rescale (c/a = 0.5, the anomaly cell)")
    out["sections"]["rescale"] = dict(base=base, rescale=resc,
                                      naive=naive, dev=dev, dev_tot=dev_tot)

    # ---- P3: rho_M across coupling splits at fixed lam --------------------
    print("\n== P3: rho_M across (c2,c3) splits ((2,2,2), rel 0.5, lam fixed) ==")
    s3 = []
    for c2, c3 in [(1.0, 1.0), (0.5, 2.0), (2.0, 0.5), (0.25, 4.0), (4.0, 0.25)]:
        c = cell((2.0, 2.0, 2.0), 0.5, c2, c3)
        s3.append(c)
        print(f"  (c2,c3)=({c2:.2f},{c3:.2f}): ratio {c['ratio']:8.4f} | "
              f"rho_M {c['rho_M']:.4f} | lam {c['lam']:.5f} (fixed)")
    out["sections"]["split_rhom"] = s3

    verdict = "OK" if ok else "CHECKS_FAILED"
    OUT_JSON.write_text(json.dumps(out, indent=1, default=float))
    print(f"\n{verdict} — saved {OUT_JSON}")
    if not ok:
        raise SystemExit(1)


if __name__ == "__main__":
    main()