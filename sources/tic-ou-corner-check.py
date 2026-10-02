#!/usr/bin/env python3
"""Verify the corner invariant: Delta_half (window at which MI(Delta) falls to
half its small-Delta plateau) scales as 1/a and is insensitive to c.
Uses the exact linear-Gaussian machinery from tic-ou-exact-probe.
"""
import sys, json, importlib.util
import numpy as np
from pathlib import Path
_spec = importlib.util.spec_from_file_location(
    "ticprobe", str(Path(__file__).with_name("tic-ou-exact-probe.py")))
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
te_mi_window = _mod.te_mi_window

def mi_curve(a, c, s1=1.0, s2=1.0, dmin=0.005, dmax=None, npts=200):
    if dmax is None:
        dmax = 30.0 / a
    ds = np.geomspace(dmin, dmax, npts)
    out = [(float(d), te_mi_window(a, c, s1, s2, float(d))[1]) for d in ds]
    return out

def half_width(a, c):
    curve = mi_curve(a, c)
    head = [m for _d, m in curve[:5]]
    plateau = float(np.mean(head))
    half = plateau / 2.0
    # first crossing below half
    for (d0, m0), (d1, m1) in zip(curve, curve[1:]):
        if m0 >= half and m1 < half:
            # linear interp in log d
            f = (m0 - half) / (m0 - m1)
            return float(np.exp(np.log(d0) + f * (np.log(d1) - np.log(d0)))), plateau
    # never crosses half in range
    return float('nan'), plateau

if __name__ == "__main__":
    print("== Delta_half(a) at c=1 ==")
    print(f"{'a':>5s} {'Delta_half':>11s} {'Delta_half*a':>13s} {'plateau(nats)':>14s}")
    res = []
    for a in [0.5, 1.0, 2.0, 4.0]:
        dh, pl = half_width(a, 1.0)
        res.append(dict(a=a, c=1.0, dh=dh, plateau=pl, dh_a=dh * a))
        print(f"{a:5.1f} {dh:11.4f} {dh*a:13.4f} {pl:14.4f}")
    print("\n== Delta_half(c) at a=1 ==")
    for c in [0.05, 0.2, 1.0, 2.0]:
        dh, pl = half_width(1.0, c)
        res.append(dict(a=1.0, c=c, dh=dh, plateau=pl, dh_a=dh))
        print(f"c={c:5.2f}  Delta_half={dh:9.4f}  plateau={pl:.4f}")
    Path(__file__).with_name("tic-ou-corner-results.json").write_text(json.dumps(res, indent=1))
    print("saved corner results")