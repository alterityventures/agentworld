#!/usr/bin/env python3
"""TIC-probe: does information flow between coupled oscillators depend on the
observer's temporal measurement window, peaking near the coupling scale?

Tests the load-bearing claim of the Temporal Information Constraint sketch
(NOTES.md, carbon prompt 2026-10-02): the information an observer extracts
from a process depends on the observer's temporal window, peaking near the
process's intrinsic coupling scale (~1/K for near-synchronous Kuramoto).

System: stochastic Kuramoto, N oscillators, coupling K, unit noise,
  dtheta_i = omega_i dt + sigma dW + (K/N) sum_j sin(theta_j - theta_i) dt
K=0 -> independent phases, no flow. K>0 -> entrainment with relaxation ~1/K.

Observable per pair (i,j): dtheta = phase difference;
  y = sin(dtheta) (lag quadrature), z = cos(dtheta) (in-phase quadrature).

Scale operation: coarse-grain BOTH signals with a moving-average window of
w samples (non-overlapping), giving a coarse time series with effective
sample step w*dt. The observer at scale w sees only w-averaged quadratures.

Measures on the coarse series:
  TE   = I(Z_{t+1}; Y_t | Z_t)   directed flow, per coarse step
  MI   = I(Z_{t+1}; Y_t)         total dependence, per coarse step
  TEnt = TE with y's coarse sequence order-shuffled (null)
Reported both per coarse step and per second-rate. Prediction (TIC): TE per
step peaks at w* that moves with 1/K. K=0 should show no peak above null.

Estimator: 6-bin histograms over [-1,1]^2 quadratures, count-based,
fully vectorized, standard plug-in (biased at these lengths; null controls).
"""
import json
import numpy as np
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT_JSON = HERE / "tic-kuramoto-results.json"
DT = 0.1
BINS = 6

def simulate(N=150, K=1.0, sigma=1.0, T=100.0, dt=DT, seed=7, omega_sigma=1.0):
    rng = np.random.default_rng(seed)
    n = int(T / dt)
    omega = rng.normal(0.0, omega_sigma, N)
    theta = rng.uniform(0, 2 * np.pi, N)
    hist = np.empty((n, N), dtype=np.float32)
    sq = sigma * np.sqrt(dt)
    for t in range(n):
        d = theta[None, :] - theta[:, None]
        force = (K / N) * np.sin(d).sum(axis=1)
        theta = np.mod(theta + omega * dt + sq * rng.standard_normal(N) + force * dt,
                       2 * np.pi)
        hist[t] = theta
    return hist

def digitize(x):
    edges = np.linspace(-1.0, 1.0, BINS + 1)[1:-1]
    return np.clip(np.searchsorted(edges, x), 0, BINS - 1)

def te_mi_counts(ysym, zsym):
    """ TE = I(Z_{t+1}; Y_t | Z_t), MI = I(Z_{t+1}; Y_t), per coarse step.
    Joint histogram n3[zn, zt, yp] * bins^3 cells; count-based plug-in. """
    yp, zt, zn = ysym[:-1], zsym[:-1], zsym[1:]
    code = (zn.astype(np.int64) * BINS + zt) * BINS + yp
    n3 = np.bincount(code, minlength=BINS ** 3).reshape(BINS, BINS, BINS).astype(np.float64)
    n = n3.sum()
    if n < 2:
        return 0.0, 0.0
    n_xz = n3.sum(axis=2)          # [zn, zt]
    n_yz = n3.sum(axis=0)          # [zt, yp]
    n_z = n3.sum(axis=(0, 2))      # [zt]
    nz = n3 > 0
    with np.errstate(divide="ignore", invalid="ignore"):
        ratio = n3 * n_z[None, :, None] / (n_xz[:, :, None] * np.maximum(n_yz[None, :, :], 1e-30))
        te = float((n3[nz] / n) @ np.log(ratio[nz]))
    nxy = n3.sum(axis=1)           # [zn, yp]
    nx = nxy.sum(axis=1)
    ny = nxy.sum(axis=0)
    mz = nxy > 0
    with np.errstate(divide="ignore", invalid="ignore"):
        r2 = nxy * n / np.maximum(nx[:, None] * ny[None, :], 1e-30)
        mi = float((nxy[mz] / n) @ np.log(r2[mz]))
    return te, mi

def run_system(K, seed=7, N=150, T=100.0, windows=(1, 2, 4, 6, 10, 14, 20, 30),
               npair=50, nshuf_pairs=6, nshufs=5):
    hist = simulate(N=N, K=K, sigma=1.0, T=T, seed=seed)
    nb = hist.shape[0] // 10
    r = [abs(np.exp(1j * hist[b * 10:(b + 1) * 10].astype(np.float64)).mean())
         for b in range(nb)]
    r_mean = float(np.mean(r[10:]))
    n = hist.shape[0]
    rng = np.random.default_rng(seed + 1)
    pairs = [(a, b) for a in range(N) for b in range(a + 1, N)]
    sel = [pairs[x] for x in rng.choice(len(pairs), size=npair, replace=False)]
    shuf_sel = sel[:nshuf_pairs]
    res = []
    for w in windows:
        use = n // w * w
        y_all = np.empty((use // w, N * 0 + len(sel)), dtype=np.int8)  # unused; keeps shape honest
        del y_all
        te_acc = mi_acc = 0.0
        cnt = 0
        for (i, j) in sel:
            d = hist[:use, j].astype(np.float64) - hist[:use, i].astype(np.float64)
            s = np.sin(d)
            c = np.cos(d)
            if w > 1:
                s = s[:use // w * w].reshape(-1, w).mean(axis=1)
                c = c[:use // w * w].reshape(-1, w).mean(axis=1)
            yd, zd = digitize(s), digitize(c)
            te, mi = te_mi_counts(yd, zd)
            te_acc += te
            mi_acc += mi
            cnt += 1
        te_m = te_acc / cnt
        mi_m = mi_acc / cnt
        # null: shuffle coarse y sequence order
        te_sh = 0.0
        reps = 0
        for (i, j) in shuf_sel:
            d = hist[:use, j].astype(np.float64) - hist[:use, i].astype(np.float64)
            s = np.sin(d); c = np.cos(d)
            if w > 1:
                s = s[:use // w * w].reshape(-1, w).mean(axis=1)
                c = c[:use // w * w].reshape(-1, w).mean(axis=1)
            yd, zd = digitize(s), digitize(c)
            for _ in range(nshufs):
                te_s, _ = te_mi_counts(rng.permutation(yd), zd)
                te_sh += te_s
                reps += 1
        te_n = te_sh / reps if reps else 0.0
        res.append(dict(w=w, te=te_m, mi=mi_m, te_null=te_n,
                        te_rate=float(te_m / (w * DT)), mi_rate=float(mi_m / (w * DT))))
    return dict(K=K, r_mean=r_mean, windows=res)

if __name__ == "__main__":
    out = []
    for K in [0.0, 0.5, 1.0, 2.0]:
        d = run_system(K)
        out.append(d)
        print(f"\nK={K}  coherence_r={d['r_mean']:.3f}")
        print(f"  {'w':>4s} {'TE/step':>9s} {'nullTE':>9s} {'MI/step':>9s} {'TE/s':>9s}")
        for x in d["windows"]:
            print(f"  {x['w']:4d} {x['te']:9.5f} {x['te_null']:9.5f} {x['mi']:9.5f} {x['te_rate']:9.5f}")
    Path(OUT_JSON).write_text(json.dumps(out, indent=1))
    print("saved", OUT_JSON)