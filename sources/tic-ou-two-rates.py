#!/usr/bin/env python3
"""TIC-2 grid: distinct relaxation rates. Does the MI corner sit at the
SLOWER rate (logged bet) or the faster?

  dY = -a1 Y dt + s1 dW1
  dZ = (c Y - a2 Z) dt + s2 dW2

Closed forms (a1 != a2):
  expm(A d) = [[e^{-a1 d}, 0], [c (e^{-a1 d} - e^{-a2 d})/(a2 - a1), e^{-a2 d}]]
  S11 = s1^2/(2 a1);  S12 = c s1^2/(2 a1 (a1+a2));  S22 = (c S12 + s2^2/2)/a2
  G(d) via numerical quadrature (reused from the equal-rate probe's pattern).
MI(Delta) = I(Y_t; Z_{t+Delta}) exact Gaussian; Delta_half as before.
Grid a1 x a2 in {0.5,1,2}^2 (+equal-rate diagonal from prior run), c=1.
Collapser test: Delta_half * min(a1,a2) vs Delta_half * max(a1,a2) vs
Delta_half * (a1+a2)/2.
"""
import json, math
import numpy as np
from pathlib import Path
import importlib.util

spec = importlib.util.spec_from_file_location(
    "ticprobe", str(Path(__file__).with_name("tic-ou-exact-probe.py")))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
gauss_mi = mod.gauss_mi

def stationary2(a1, a2, c, s1, s2):
    S11 = s1**2 / (2*a1)
    S12 = c * S11 / (a1 + a2)
    S22 = (c * S12 + s2**2 / 2) / a2
    return np.array([[S11, S12], [S12, S22]], float)

def expA2(a1, a2, c, d):
    e1, e2 = math.exp(-a1*d), math.exp(-a2*d)
    off = c * d * e1 if abs(a2 - a1) < 1e-9 else c * (e1 - e2) / (a2 - a1)
    return np.array([[e1, 0.0], [off, e2]], float)

def G2(a1, a2, c, s1, s2, d, npts=6000):
    ts = np.linspace(0.0, d, npts)
    dtq = d / (npts - 1)
    Q = np.diag([s1*s1, s2*s2])
    acc = np.zeros((2,2))
    for t in ts:
        E = expA2(a1, a2, c, t)
        acc += E @ Q @ E.T
    return acc * dtq

def mi_window_2r(a1, a2, c, s1, s2, d):
    S = stationary2(a1, a2, c, s1, s2)
    M = expA2(a1, a2, c, d)
    G = G2(a1, a2, c, s1, s2, d)
    Vp = M @ S @ M.T + G
    Cp = S @ M.T
    S4 = np.zeros((4,4))
    S4[:2,:2] = S
    S4[2:,2:] = Vp
    S4[:2,2:] = Cp
    S4[2:,:2] = Cp.T
    Ym, Zm, Zp = 0, 1, 3
    v_cond_y = S4[Zp, Zp] - S4[Zp, Ym]**2 / S4[Ym, Ym]
    return gauss_mi(S4[Zp, Zp], v_cond_y)

def delta_half(a1, a2, c=1.0, s1=1.0, s2=1.0, npts=200):
    dmax = 40.0 / min(a1, a2)
    ds = np.geomspace(0.001, dmax, npts)
    ms = [mi_window_2r(a1, a2, c, s1, s2, float(d)) for d in ds]
    plateau = float(np.mean(ms[:5]))
    if not np.isfinite(plateau) or plateau <= 0:
        return float('nan'), plateau
    half = plateau / 2.0
    for (d0, m0), (d1, m1) in zip(zip(ds, ms), list(zip(ds, ms))[1:]):
        if m0 >= half and m1 < half:
            f = (m0 - half) / (m0 - m1)
            return float(np.exp(np.log(d0) + f * (np.log(d1) - np.log(d0)))), plateau
    return float('nan'), plateau

if __name__ == "__main__":
    rows = []
    print(f"{'a1':>5} {'a2':>5} {'Delta_half':>11} {'d*min':>8} {'d*max':>8} {'d*avg2':>8} {'plateau':>9}")
    for a1 in [0.5, 1.0, 2.0]:
        for a2 in [0.5, 1.0, 2.0]:
            dh, pl = delta_half(a1, a2)
            mn, mx, av = min(a1, a2), max(a1, a2), (a1+a2)/2
            r = dict(a1=a1, a2=a2, c=1.0, delta_half=dh, plateau=pl,
                     d_min=dh*mn, d_max=dh*mx, d_avg=dh*av)
            rows.append(r)
            print(f"{a1:5.1f} {a2:5.1f} {dh:11.4f} {r['d_min']:8.3f} {r['d_max']:8.3f} {r['d_avg']:8.3f} {pl:9.4f}")
    Path(__file__).with_name("tic-ou-two-rates-results.json").write_text(json.dumps(rows, indent=1))
    print("saved", Path(__file__).with_name("tic-ou-two-rates-results.json"))