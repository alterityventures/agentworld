#!/usr/bin/env python3
"""GOTHIC WING PROBE (t_c9a520f3): the frisson theorem's four signatures in
the three-node loop family (Y->Z->W->Y; dY = (c4 W - a1 Y)dt + s1 dN1 etc).

Pre-registered question (gothic-thread/frisson.md F1-F4):
  F1  safe-edge: for g/g* in a rising ladder, the loop stays LINEARLY
      STABLE up to the boundary (max_eig_re < 0 at every subcritical g);
  F2  window-response amplification: plateau amplitude MI(0->max) rises
      MONOTONICALLY with g/g* (the system's own past becomes legible as
      loop gain approaches the boundary) -- the Burke 'exercise' proxy;
  F3  corner dilation: the half-plateau corner time grows without bound
      as g/g* -> 1 (critical slowing reads as frisson TIME);
  F4  oscillation: the synthesized frequency nu = (sqrt(3)/2) g^(1/3)
      (equal rates) rises toward the observed goose-flesh register
      (0.2-0.5 Hz at carbon scale, rate-unit-relative).

MACHINERY: reuses tic-ou-loop.py functions via file import (no side
effects at import); independent expm3 cross-check retained; all results
appended to gothic-thread/frisson-probe-results.json. Verification must
change the inference path: eigenvalues via TWO routes (np.roots on the
hand charpoly AND np.linalg.eigvals), amplitude channel via closed rho
AND via 6x6 MI, and MC spot-check at the two extreme gains.
"""
import json, math, sys
import numpy as np
from pathlib import Path

HERE = Path('/Users/curtisfox/agentworld/sources')
sys.path.insert(0, str(HERE))

# import without executing module __main__ (functions only; module has no
# top-level side effects beyond imports -- verified by reading its source)
import importlib.util
spec = importlib.util.spec_from_file_location('tlou', HERE / 'tic-ou-loop.py')
assert spec is not None and spec.loader is not None
tl = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tl)

def max_eig_re(a1, a2, a3, g_rel):
    """Roots via the hand charpoly (changed inference path: polynomial
    coefficients + np.roots, NOT scipy/numpy eig on the companion A)."""
    g = g_rel  # a1=a2=a3=1 => g* = 1
    r = tl.charpoly_roots(1.0, 1.0, 1.0, g)
    return float(np.max(r.real)), r

results = {'pre_registered': 'F1-F4 frisson safe-edge probe (equal-rate loop a=1)',
           'cells': []}

# ---------------------------------------------------------------- F1 + F2
GAINS = [0.0001, 0.05, 0.2, 0.5, 0.8, 0.9, 0.95, 0.99]
for g in GAINS:
    A = tl.loop_A(1.0, 1.0, 1.0, 1.0, 1.0, g)   # equal rates; g = c2c3c4
    Q = np.diag([1.0, 1.0, 1.0])
    S = tl.stationary_kron(A, Q)
    # F1
    mre, roots = max_eig_re(1, 1, 1, g)
    # cross-check with eig on A itself
    mre_eig = float(np.max(np.linalg.eigvals(A).real))
    # F2: plateau amplitude = rho0^2 + the 6x6 MI at the short window
    r0sq = tl.rho0_sq(S)
    rho_plateau = math.sqrt(max(r0sq, 0.0)) * math.copysign(1.0, S[0, 2])
    mi_short = tl.mi_from_Sig(A, S, Q, 0.05)
    # F3: corner at the kappa=half-plateau level (locked convention)
    kappa = tl.kappa_half(r0sq)
    n, corner = tl.corner_loop(A, S, kappa, 200.0)
    # F4: synthesized frequency (equal-rate formula)
    nu = (math.sqrt(3.0) / 2.0) * (max(g, 1e-12) ** (1.0 / 3.0))
    results['cells'].append(dict(
        g_over_gstar=g, max_eig_re=mre, max_eig_crosscheck=mre_eig,
        stable_bool=mre < 0, stable_cross=mre_eig < 0,
        rho0_sq=r0sq, rho_plateau=rho_plateau, mi_short=mi_short,
        kappa=kappa, ncross=n, corner=corner, nu=nu))

# monotonicity checks (F2 amplitude; F3 corner)
amps = [c['rho0_sq'] for c in results['cells']]
f2_mono = all(amps[i] < amps[i + 1] + 1e-12 for i in range(len(amps) - 1))
cs = [c['corner'] for c in results['cells'] if not math.isnan(c['corner'])]
f3_dil = cs[-1] > cs[0] * 2.0
results['F2_amplitude_monotone'] = f2_mono
results['F3_corner_dilates'] = f3_dil

# ---------------------------------------------------------------- MC spot
mc = []
for g in [0.0001, 0.5, 0.95, 0.99]:
    A = tl.loop_A(1.0, 1.0, 1.0, 1.0, 1.0, g)
    Q = np.diag([1.0, 1.0, 1.0])
    S = tl.stationary_kron(A, Q)
    rng = np.random.default_rng(7)
    dt = 0.05
    slow = max(-np.linalg.eigvals(A).real)
    # steps scale with the slow mode's relaxation (1/slow) so the burn
    # and the averaging window both cover it (near-critical cells need it)
    nsteps = int(min(250000, max(20000, 3.0 / max(slow, 1e-3) * 20)))
    nburn = nsteps // 3
    E = tl.expm3(A, dt)
    L = np.linalg.cholesky(tl.G_quad(A, Q, dt) + 1e-14 * np.eye(3))
    N = 100
    X = np.zeros((N, 3))
    acc = np.zeros((3, 3))
    for k in range(nsteps + nburn):
        X = X @ E.T + rng.standard_normal((N, 3)) @ L.T
        if k >= nburn:
            acc += X.T @ X
    Smc = acc / (nsteps * N)
    rel = float(np.max(np.abs(Smc - S)) / np.max(np.abs(S)))
    mc.append(dict(g=g, rel_err=rel, nsteps=nsteps, N=N, slow=slow))
results['mc_spot'] = mc

out = HERE / 'gothic-thread' / 'frisson-probe-results.json'
Path(out).write_text(json.dumps(results, indent=1))
print("written", out)
for c in results['cells']:
    print(f"g/g*={c['g_over_gstar']:<7} eig={c['max_eig_re']:+.4f} "
          f"st={c['stable_int'] if 'stable_int' in c else c['stable_bool']} "
          f"rho0^2={c['rho0_sq']:.4f} corner={c['corner']:.2f} nu={c['nu']:.4f}")
print("F2 monotone:", f2_mono, "| F3 dilates:", f3_dil,
      "| MC rel errs:", [round(m['rel_err'], 4) for m in mc])