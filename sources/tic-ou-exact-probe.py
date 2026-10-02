#!/usr/bin/env python3
"""OU-window probe (exact): does directed information per unit time peak at
the observer's window matching the dynamical (relaxation) time scale?

Tests the TIC sketch's core scaling claim (NOTES.md carbon prompt, H1/H3):
"the information an observer extracts from a process depends on the
observer's temporal window, peaking near the process's intrinsic scale."

Linear Gaussian system, no sampling error (exact covariances):
  dY = -a*Y dt + s1 dW1
  dZ = (c*Y - a*Z) dt + s2 dW2      (Z driven by Y, both relax at rate a)

Everything is exactly Gaussian. For an observation window Delta, define:
  TE(Delta) = I(Z_{t+Delta}; Y_t | Z_t)          (directed flow, per window)
  MI(Delta) = I(Z_{t+Delta}; Y_t)                (undirected dependence)
  R(Delta)  = TE(Delta)/Delta                    (directed flow RATE)

4x4 stationary covariance of (Y_t, Z_t, Y', Z') built from
  Sigma_inf   (Lyapunov solution, elementary for this bidiagonal A)
  M(Delta)    = expm(A*Delta)  (2x2, elementary: distinct eigenvalues)
  G(Delta)    = int_0^Delta e^{A tau} Q e^{A' tau} dtau   (numerical quadrature)

Gaussian MI = 1/2 log det-ratio of conditional variances. Scan Delta; find
argmax of R; repeat over a in {0.5,1,2,4} (relaxation rates) and over
coupling c. Prediction (TIC): Delta*.a ~ constant; c should NOT move the
peak much (the peak time scale should be the relaxation time, not the
coupling strength). Result either way is a real micro-result for the
throughline: verified or refuted in the exactly-solvable case.
"""
import json, math
import numpy as np
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT_JSON = HERE / "tic-ou-exact-results.json"

def stationary(a, c, s1, s2):
    """Lyapunov: A Sg + Sg A' + Q = 0 for A=[[-a,0],[c,-a]].
    Itô product rule: dE[YZ]/dt = c*S11 - 2a*S12 -> S12 = c*S11/(2a).
    (Earlier rev had S21 = c*S11/a — wrong by 2; corrected 2026-10-02.)"""
    S11 = s1**2 / (2*a)
    S21 = c * S11 / (2*a)                   # Cov(Z,Y)
    S22 = (s2**2 + 2*c*S21) / (2*a)
    return np.array([[S11, S21], [S21, S22]], float)

def expA_delta(a, c, d):
    """expm([[ -a,0],[c,-a]]*d) for the special bidiagonal case."""
    e = math.exp(-a*d)
    # diagonal blocks exp(-a d); (2,1) entry: c * int_0^d e^{-a(d-t)} e^{-a t} dt = c d e^{-a d}
    return np.array([[e, 0.0], [c*d*e, e]], float)

def G_delta(a, c, s1, s2, d, npts=4000):
    """int_0^d E(t) Q E(t)' dt with E(t)=expm(A t). Numerical (Simpson-ish mid)."""
    ts = np.linspace(0.0, d, npts)
    dt = d / (npts - 1)
    Q = np.diag([s1*s1, s2*s2])
    acc = np.zeros((2,2))
    for t in ts:
        E = expA_delta(a, c, t)
        acc += E @ Q @ E.T
    return acc * dt

def gauss_mi(var_marginal, var_cond):
    """1-D Gaussian MI in nats."""
    if var_cond <= 0 or var_marginal <= 0:
        return float('nan')
    return 0.5 * math.log(var_marginal / var_cond)

def te_mi_window(a, c, s1, s2, d):
    S = stationary(a, c, s1, s2)                 # Cov(u_t)
    M = expA_delta(a, c, d)                      # mean transition
    G = G_delta(a, c, s1, s2, d)                 # increment noise cov
    Vp = M @ S @ M.T + G                         # Cov(u')
    Cp = S @ M.T                                 # Cov(u_t, u')
    # 4x4 with order [Y, Z, Y', Z']
    S4 = np.zeros((4,4))
    S4[:2,:2] = S
    S4[2:,2:] = Vp
    S4[:2,2:] = Cp
    S4[2:,:2] = Cp.T
    Zm, Ym, Zp = 1, 0, 3
    # Var(Z' | Z_t):
    v_zp_t = S4[Zp, Zp] - S4[Zp, Zm]**2 / S4[Zm, Zm]
    # Var(Z' | Y_t, Z_t): condition on 2-vector
    B = S4[np.ix_([Ym, Zm], [Ym, Zm])]
    b = S4[Zp, [Ym, Zm]]
    v_zp_ty = S4[Zp, Zp] - b @ np.linalg.solve(B, b)
    te = gauss_mi(S4[Zp, Zp], v_zp_ty)
    # MI(Z'; Y_t) = 1/2 log( Var(Z')/Var(Z'|Y_t) )
    v_cond_y = S4[Zp, Zp] - S4[Zp, Ym]**2 / S4[Ym, Ym]
    mi = gauss_mi(S4[Zp, Zp], v_cond_y)
    return te, mi, v_zp_t

def scan(a, c=1.0, s1=1.0, s2=1.0, dmin=0.01, dmax=None, npts=140):
    if dmax is None:
        dmax = 8.0 / a
    ds = np.geomspace(dmin, dmax, npts)
    rows = []
    for d in ds:
        dd = float(d)
        te, mi, _v = te_mi_window(a, c, s1, s2, dd)
        rows.append((dd, te, te / dd, mi, mi / dd))
    best = max(rows, key=lambda r: r[2])
    i = rows.index(best)
    # parabolic refinement around the grid argmax
    if 0 < i < len(rows) - 1:
        d0, r0 = rows[i-1][0], rows[i-1][2]
        d1, r1 = rows[i][0], rows[i][2]
        d2, r2 = rows[i+1][0], rows[i+1][2]
        denom = r0 - 2*r1 + r2
        delta = 0.5 * (r0 - r2) / denom if denom != 0 else 0.0
        dstar = 0.5 * (d0 + d2) + delta * (d2 - d0) / 2
    else:
        dstar = rows[i][0]
    return dict(a=a, c=c, dstar=float(dstar), rate_max=float(rows[i][2]),
                rows=rows)

if __name__ == "__main__":
    out = {}
    print("== rate-peak vs relaxation rate a (coupling c=1 fixed) ==")
    print(f"{'a':>5s} {'Delta*':>10s} {'Delta*·a':>10s} {'maxrate':>9s}")
    peaks = []
    for a in [0.5, 1.0, 2.0, 4.0]:
        r = scan(a)
        peaks.append(r)
        print(f"{a:5.1f} {r['dstar']:10.4f} {r['dstar']*a:10.4f} {r['rate_max']:9.4f}")
    out["a_scan_c1"] = [{k: v for k, v in r.items() if k != 'rows'} for r in peaks]
    print("\n== rate-peak vs coupling c (a=1 fixed) ==")
    print(f"{'c':>6s} {'Delta*':>10s} {'Delta*·a':>10s}")
    cp = []
    for c in [0.05, 0.2, 0.5, 1.0, 2.0]:
        r = scan(1.0, c=c)
        cp.append(r)
        print(f"{c:6.2f} {r['dstar']:10.4f} {r['dstar']*1.0:10.4f}")
    out["c_scan_a1"] = [{k: v for k, v in r.items() if k != 'rows'} for r in cp]
    # sanity: TE(Delta)->0 as Delta->inf; TE small-Delta behavior
    print("\n== sample curves (a=1, c=1) ==")
    r = scan(1.0)
    for d, te, rate, mi, mir in r["rows"][::14]:
        print(f"  d={d:7.4f}  TE={te:.5f}  TE/d={rate:.5f}  MI={mi:.5f}  MI/d={mir:.5f}")
    Path(OUT_JSON).write_text(json.dumps(out, indent=1, default=float))
    print("\nsaved", OUT_JSON)