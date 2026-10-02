#!/usr/bin/env python3
"""Probe 6: TRUE directed rate TE(Delta)/Delta over a window grid.

Background (this run's correction cascade): probe 1's 'TE' was actually
I(Z_{t+Delta}; Y_t, Z_t jointly) = half log Var(Z')/Var(Z'|Y,Z) — Z's own
increment self-information, which diverges as log(1/Delta); its 'rate
pathology' and 'strictly decreasing rate' conclusions were artifacts of
that mislabel. TRUE directed TE = I(Z_{t+Delta}; Y_t | Z_t)
  = 0.5 log( Var(Z'|Z_t) / Var(Z'|Y_t, Z_t) ),
which -> 0 LINEARLY at small Delta with finite rate limit
  lim TE/Delta = 0.5 * c^2 * Var(Y_t|Z_t) / s2^2   (derived; verify numerically).
Question: does the TRUE directed rate have an INTERIOR peak in Delta
(naive TIC revived for the directed channel), or is it monotone?
Outputs the analytic limit constant vs numeric, and the full curve.
"""
import math, json
import numpy as np
from pathlib import Path

def stationary2(a1, a2, c, s1=1.0, s2=1.0):
    S11 = s1**2/(2*a1); S12 = c*S11/(a1+a2); S22 = (c*S12 + s2**2/2)/a2
    return [[S11, S12], [S12, S22]]

def build_S4(a1, a2, c, s1, s2, d, npts=4000):
    S = np.array(stationary2(a1, a2, c, s1, s2))
    e1, e2 = math.exp(-a1*d), math.exp(-a2*d)
    off = c*d*math.exp(-a1*d) if abs(a2-a1) < 1e-9 else c*(e1-e2)/(a2-a1)
    M = np.array([[e1, 0.0], [off, e2]])
    ts = np.linspace(0, d, npts)
    Q = np.diag([s1*s1, s2*s2])
    G = np.zeros((2,2))
    for t in ts:
        et1, et2 = math.exp(-a1*t), math.exp(-a2*t)
        ot = c*t*math.exp(-a1*t) if abs(a2-a1) < 1e-9 else c*(et1-et2)/(a2-a1)
        E = np.array([[et1, 0.0], [ot, et2]])
        G += E @ Q @ E.T
    G *= d/(len(ts)-1)
    Vp = M @ S @ M.T + G
    Cp = S @ M.T
    S4 = np.zeros((4,4)); S4[:2,:2]=S; S4[2:,2:]=Vp; S4[:2,2:]=Cp; S4[2:,:2]=Cp.T
    return S4

def te_d(a1, a2, c, d):
    S4 = build_S4(a1, a2, c, 1.0, 1.0, d)
    Y0, Z0, Zd = 0, 1, 3
    v1 = S4[Zd,Zd] - S4[Zd,Z0]**2/S4[Z0,Z0]
    b = S4[Zd,[Y0,Z0]]
    v2 = S4[Zd,Zd] - b @ np.linalg.solve(S4[np.ix_([Y0,Z0],[Y0,Z0])], b)
    return 0.5*math.log(v1/v2)

def limit_rate(a1, a2, c, s1=1.0, s2=1.0):
    S = stationary2(a1, a2, c, s1, s2)
    vary_z = S[0][0] - S[0][1]**2 / S[1][1]
    return 0.5 * c*c * vary_z / (s2*s2)

if __name__ == "__main__":
    rows = []
    for (a1, a2) in [(1,1), (0.5,1), (1,0.5)]:
        c = 1.0
        lim = limit_rate(a1, a2, c)
        ds = np.geomspace(0.001, 60.0/max(a1,a2), 60)
        rates = [(float(d), te_d(a1,a2,c,float(d))/float(d)) for d in ds]
        rmax = max(rates, key=lambda r: r[1])
        i = rates.index(rmax)
        print(f"\n== a1={a1} a2={a2} c={c} ==")
        print(f"  analytic limit rate (Delta->0): {lim:.5f}")
        print(f"  numeric smallest-window rate:   {rates[0][1]:.5f}  (d={rates[0][0]})")
        print(f"  max rate on grid: {rmax[1]:.5f} at Delta={rmax[0]:.4f}")
        peak = "INTERIOR" if rmax[0] > rates[0][0]*5 else "AT/NEAR ZERO (monotone-declining)"
        print(f"  verdict: {peak}")
        for d, r in rates[::8]:
            print(f"    d={d:8.4f}  TE/d={r:.5f}")
        rows.append(dict(a1=a1,a2=a2,c=c,limit_rate=lim,
                         rates=rates, d_star=rmax[0], rate_max=rmax[1]))
    Path(__file__).with_name("tic-ou-directed-rate-results.json").write_text(json.dumps(rows, indent=1))
    print("\nsaved directed-rate results")