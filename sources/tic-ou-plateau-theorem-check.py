#!/usr/bin/env python3
"""Verify the general two-rate plateau theorem across the whole grid:
plateau MI(a1,a2,c) == 0.5*log(1/(1 - rho0^2)),
rho0^2 = a2*c^2 / ((a1+a2)*(c^2 + a1*(a1+a2)))
vs the exact numerical MI at a tiny window (d=1e-3).
"""
import math, json
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location(
    "tworates", str(Path(__file__).with_name("tic-ou-two-rates.py")))
# can't import two-rates directly (it runs __main__); import pieces instead
spec2 = importlib.util.spec_from_file_location(
    "ticprobe", str(Path(__file__).with_name("tic-ou-exact-probe.py")))
mod = importlib.util.module_from_spec(spec2)
spec2.loader.exec_module(mod)

# re-define the two-rates MI locally (closed-form stationary + expm + quadrature)
def stationary2(a1, a2, c, s1, s2):
    S11 = s1**2 / (2*a1)
    S12 = c * S11 / (a1 + a2)
    S22 = (c * S12 + s2**2 / 2) / a2
    return [[S11, S12], [S12, S22]]

def plateau_theory(a1, a2, c):
    rho2 = a2 * c**2 / ((a1 + a2) * (c**2 + a1 * (a1 + a2)))
    return 0.5 * math.log(1.0 / (1.0 - rho2)), rho2

rows = []
print(f"{'a1':>5} {'a2':>5} {'c':>5} {'plateau_num':>12} {'theory':>9} {'diff':>10}")
worst = 0.0
for a1 in [0.25, 0.5, 1.0, 2.0]:
    for a2 in [0.25, 0.5, 1.0, 2.0]:
        for c in [0.1, 1.0, 3.0]:
            s1 = s2 = 1.0
            # numerical plateau: tiny-window MI from the equal-rate module
            # need the 2-rate MI; approximate with small-d via generic path:
            # reuse te_mi_window only for equal rates; for general, do it here:
            import numpy as np
            S = np.array(stationary2(a1, a2, c, s1, s2))
            # expm(A d) generic for diag(-a1,-a2) with off-diagonal c:
            d = 1e-3
            e1, e2 = math.exp(-a1*d), math.exp(-a2*d)
            off = c * (e1 - e2) / (a2 - a1) if abs(a2-a1) > 1e-9 else c*d*math.exp(-a1*d)
            M = np.array([[e1, 0.0], [off, e2]])
            # G via quadrature
            ts = np.linspace(0, d, 800)
            Q = np.diag([s1*s1, s2*s2])
            G = np.zeros((2,2))
            for t in ts:
                et1, et2 = math.exp(-a1*t), math.exp(-a2*t)
                if abs(a2-a1) > 1e-9:
                    ot = c * (et1 - et2) / (a2 - a1)
                else:
                    ot = c * t * math.exp(-a1*t)
                E = np.array([[et1, 0.0], [ot, et2]])
                G += E @ Q @ E.T
            G *= d / (len(ts)-1)
            Vp = M @ S @ M.T + G
            Cp = S @ M.T
            S4 = np.zeros((4,4)); S4[:2,:2] = S; S4[2:,2:] = Vp
            S4[:2,2:] = Cp; S4[2:,:2] = Cp.T
            Ym, Zp = 0, 3
            var_zp = S4[Zp, Zp]
            v_cond = S4[Zp, Zp] - S4[Zp, Ym]**2 / S4[Ym, Ym]
            num = mod.gauss_mi(var_zp, v_cond)
            th, rho2 = plateau_theory(a1, a2, c)
            diff = num - th
            worst = max(worst, abs(diff))
            rows.append(dict(a1=a1, a2=a2, c=c, plateau_num=num, theory=th,
                             rho2=rho2, diff=diff))
            if abs(diff) > 1e-4 or c in (1.0,):
                print(f"{a1:5.2f} {a2:5.2f} {c:5.2f} {num:12.6f} {th:9.6f} {diff:10.2e}")
print(f"\nWORST |diff| over {len(rows)} cells: {worst:.3e} nats")
Path(__file__).with_name("tic-ou-plateau-theorem-v2.json").write_text(json.dumps(rows, indent=1))
print("saved v2 theorem results")