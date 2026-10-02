#!/usr/bin/env python3
"""Run #7 micro-diag: per-d trapezoid-G residuals (why 5.3e-3?)."""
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


led = load("led", "tic-pa-ou-ledger.py")

for (a1, a2, c, s1, s2) in [(1.0, 1.0, 1.0, 1.0, 1.0), (4.0, 400.0, 1.0, 1.0, 1.0)]:
    S = led.stationary2(a1, a2, c, s1, s2)
    scale = float(np.max(np.abs(S)))
    print(f"\n({a1},{a2},{c}) scale {scale}")
    for d in (1e-7, 1e-5, 1e-3, 0.1, 1.0, 10.0):
        M = led.expA(a1, a2, c, d)
        Vp_c = M @ S @ M.T + led.G_closed(a1, a2, c, s1, s2, d)
        Vp_q = M @ S @ M.T + led.G_of(a1, a2, c, s1, s2, d)
        Vp_q2 = M @ S @ M.T + led.G_of(a1, a2, c, s1, s2, d, npts=60000)
        e1 = float(np.max(np.abs(Vp_c - S))) / scale
        e2 = float(np.max(np.abs(Vp_q - S))) / scale
        e3 = float(np.max(np.abs(Vp_q2 - S))) / scale
        print(f"  d={d:8.1e}: closed {e1:.2e} | trapz(n3000) {e2:.2e} | "
              f"trapz(n60000) {e3:.2e}")
    # which entry is worst?
    d = 10.0
    M = led.expA(a1, a2, c, d)
    Vp_q = M @ S @ M.T + led.G_of(a1, a2, c, s1, s2, d)
    print("  residual matrix at d=10 (trapz n3000):")
    print(Vp_q - S)