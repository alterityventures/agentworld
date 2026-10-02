#!/usr/bin/env python3
"""Thread 1(c): directed window-response TE(Delta) = I(Z_{t+Delta}; Y_t | Z_t)
in the two-rate OU cascade, from exact 4x4 Gaussian covariances.

Bet (HANDOFF, mine): the DIRECTED corner sits EARLIER than the undirected
corner (nearer the driven rate a2), i.e. Delta_dhalf < Delta_half on
matched definitions. Definitions here:
  undirected Delta_half: MI(Delta) falls to half its plateau (prior probes).
  directed Delta_dhalf:  TE(Delta) falls to half its small-window value
                         (TE(0.01)); TE has no plateau (rate pathology),
                         so the matched definition is a half-of-reference.
Also reports the TE(0.01) value itself (divergent as Delta->0, the
continuous-time rate pathology, confirmed on exact covariances).
"""
import math, json
import numpy as np
from pathlib import Path

def stationary2(a1, a2, c, s1=1.0, s2=1.0):
    S11 = s1**2/(2*a1); S12 = c*S11/(a1+a2); S22 = (c*S12 + s2**2/2)/a2
    return [[S11, S12], [S12, S22]]

def build_S4(a1, a2, c, s1, s2, d, npts=3000):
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
    v1 = S4[Zd,Zd] - S4[Zd,Z0]**2/S4[Z0,Z0]                    # | Z0
    b = S4[Zd,[Y0,Z0]]
    v2 = S4[Zd,Zd] - b @ np.linalg.solve(S4[np.ix_([Y0,Z0],[Y0,Z0])], b)  # | Y0,Z0
    return 0.5*math.log(v1/v2)

def mi_d(a1, a2, c, d):
    S4 = build_S4(a1, a2, c, 1.0, 1.0, d)
    Y0, Zd = 0, 3
    v = S4[Zd,Zd] - S4[Zd,Y0]**2/S4[Y0,Y0]
    return 0.5*math.log(S4[Zd,Zd]/v)

def crossing(fn, target, lo=1e-3, hi=50.0/ min(a1,a2) if False else 60.0):
    # fn decreasing toward 0; find first x with fn(x) < target
    flo, fhi = fn(lo), fn(hi)
    if fhi > target:
        return float('nan')
    for _ in range(120):
        mid = math.sqrt(lo*hi)
        if fn(mid) > target:
            lo = mid
        else:
            hi = mid
    return math.sqrt(lo*hi)

if __name__ == "__main__":
    DREF = 0.01
    rows = []
    print(f"{'a1':>5} {'a2':>5} {'TE(0.01)':>9} {'Dir DH':>8} {'DirDH*a2':>9} {'UnDir DH':>9} {'UnDH*a2':>9}")
    for (a1,a2) in [(1,1),(0.5,0.5),(2,2),(0.5,1),(1,2),(2,1),(0.5,2),(2,0.5)]:
        te_ref = te_d(a1,a2,1.0,DREF)
        dhalf_d = crossing(lambda dd: te_d(a1,a2,1.0,dd), te_ref/2, hi=200.0/max(a1,a2))
        # undirected half: needs plateau; use analytic rho0 (verified) -> target
        S = stationary2(a1,a2,1.0)
        r0sq = (S[0][1]*S[0][1])/(S[0][0]*S[1][1])
        P = 0.5*math.log(1/(1-r0sq))
        dhalf_u = crossing(lambda dd: mi_d(a1,a2,1.0,dd), P/2, hi=200.0/max(a1,a2))
        rows.append(dict(a1=a1,a2=a2,c=1.0,te_ref=te_ref,dir_dhalf=dhalf_d,
                         undir_dhalf=dhalf_u))
        print(f"{a1:5.2f} {a2:5.2f} {te_ref:9.4f} {dhalf_d:8.4f} {dhalf_d*a2:9.4f} {dhalf_u:9.4f} {dhalf_u*a2:9.4f}")
    Path(__file__).with_name("tic-ou-directed-results.json").write_text(json.dumps(rows, indent=1))
    print("\nsaved directed results")
    print("BET CHECK (dir corner earlier than undir?):")
    for r in rows:
        verdict = "YES" if r["dir_dhalf"] < r["undir_dhalf"] else "NO"
        print(f"  a1={r['a1']},a2={r['a2']}: {r['dir_dhalf']:.3f} vs {r['undir_dhalf']:.3f} -> {verdict}")