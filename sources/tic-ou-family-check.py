#!/usr/bin/env python3
"""Verify the FULL closed-form window-response family for the 2-rate OU cascade:

  claim: MI(Delta) = 0.5*log(1/(1 - rho(Delta)^2))  EXACTLY, for all Delta,
  where rho(Delta) = Cov(Y_0, Z_Delta)/sqrt(Var Y Var Z), and
  Cov(Y_0, Z_Delta) = S12*e^{-a2 D} + (c*s1^2/(2*a1)) * (e^{-a1 D}-e^{-a2 D})/(a2-a1)
  (limit c*Ds*e^{-a1 D} when a1==a2 with Ds=1/a1? no: c*s1^2/(2a1) * Ds * e^{-a1 D},
   derived from l'Hopital on (e^{-a1 D}-e^{-a2 D})/(a2-a1) -> D*e^{-a D}*(1) ... careful.)

Test cells: equal rates (1,1), (0.5,0.5), asymmetric (1,2),(2,1),(0.5,1),(1,0.5);
c in {0.5, 1, 2}; Delta in {0.05, 0.2, 0.5, 1.0, 2.0, 5.0} (per-rate scaled).
MI via exact 4x4 covariance construction (from tic-ou-exact-probe machinery,
two-rates version); compare with closed form.
"""
import math, json
import numpy as np
from pathlib import Path

def stationary2(a1, a2, c, s1, s2):
    S11 = s1**2 / (2*a1)
    S12 = c * S11 / (a1 + a2)
    S22 = (c * S12 + s2**2 / 2) / a2
    return [[S11, S12], [S12, S22]]

def C_cross(a1, a2, c, s1, d):
    """Cov(Y_0, Z_d) closed form."""
    S12 = c * s1**2 / (2*a1*(a1+a2))
    if abs(a2 - a1) < 1e-9:
        return S12 * math.exp(-a1*d) + (c*s1**2/(2*a1)) * d * math.exp(-a1*d)
    e1, e2 = math.exp(-a1*d), math.exp(-a2*d)
    return S12 * e2 + (c*s1**2/(2*a1)) * (e1 - e2) / (a2 - a1)

def mi_numeric(a1, a2, c, s1, s2, d):
    S = np.array(stationary2(a1, a2, c, s1, s2))
    e1, e2 = math.exp(-a1*d), math.exp(-a2*d)
    off = c*d*math.exp(-a1*d) if abs(a2-a1) < 1e-9 else c*(e1-e2)/(a2-a1)
    M = np.array([[e1, 0.0], [off, e2]])
    ts = np.linspace(0, d, 3000)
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
    Ym, Zp = 0, 3
    v_cond = S4[Zp,Zp] - S4[Zp,Ym]**2/S4[Ym,Ym]
    return 0.5*math.log(S4[Zp,Zp]/v_cond)

def mi_closed(a1, a2, c, s1, s2, d):
    S = stationary2(a1, a2, c, s1, s2)
    S11, S12, S22 = S[0][0], S[0][1], S[1][1]
    C = C_cross(a1, a2, c, s1, d)
    rho = C / math.sqrt(S11*S22)
    if abs(rho) >= 1:
        return float('inf')
    return 0.5*math.log(1.0/(1.0-rho*rho))

if __name__ == "__main__":
    rows = []
    worst = 0.0
    print(f"{'a1':>5} {'a2':>5} {'c':>4} {'d':>6} {'MI_num':>10} {'MI_closed':>10} {'diff':>10}")
    for (a1,a2) in [(1,1),(0.5,0.5),(1,2),(2,1),(0.5,1),(1,0.5)]:
        for c in [0.5, 1.0, 2.0]:
            for d in [0.05, 0.2, 0.5, 1.0, 2.0, 5.0]:
                mn = mi_numeric(a1,a2,c,1.0,1.0,d)
                mc = mi_closed(a1,a2,c,1.0,1.0,d)
                diff = mn - mc
                worst = max(worst, abs(diff))
                rows.append(dict(a1=a1,a2=a2,c=c,d=d,mi_num=mn,mi_closed=mc,diff=diff))
                if abs(diff) > 1e-4:
                    print(f"{a1:5.2f} {a2:5.2f} {c:4.1f} {d:6.2f} {mn:10.6f} {mc:10.6f} {diff:10.2e}")
    print(f"\nWORST |diff| over {len(rows)} cells: {worst:.3e} nats")
    Path(__file__).with_name("tic-ou-family-closedform.json").write_text(json.dumps(rows, indent=1))
    print("saved family closed-form check")