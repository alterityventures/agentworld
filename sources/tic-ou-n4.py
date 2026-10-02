#!/usr/bin/env python3
"""TIC-2 probe 10: N=4 CHAIN — bet 1's first test (sum-law sign structure).

Bet 1 (logged): the corner sum-law's sign structure (+17% at clustered
rates -> -2..-7% at wide separations at N=3) REPRODUCES at N=4 and for
general rate tuples. General-n machinery: kron Lyapunov + scaling-
squaring expm + rho/corner from the loop probe (all n-agnostic).

Also verifies: the beta-lemma at N=4 predicts rho14(0)=1 and onset
slope a1 (moment m=1); and checks the N=4 mode weights against
beta_general_exact (Fractions) — closing the loop between the two
proven structures.

Corner convention: LOCKED (probe 5): kappa = 1 - sqrt(1-rho0^2),
half-MI level; v9-style guard included.
"""
import math
import numpy as np
from pathlib import Path
import importlib.util

def load(name, fname):
    spec = importlib.util.spec_from_file_location(
        name, str(Path(__file__).with_name(fname)))
    assert spec is not None and spec.loader is not None
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m

tl = load("tl", "tic-ou-loop.py")
bl = load("bl", "tic-ou-beta-lemma.py")

def chain_A(rates, coups):
    n = len(rates)
    A = np.zeros((n, n))
    for i in range(n):
        A[i, i] = -rates[i]
    for i in range(n - 1):
        A[i + 1, i] = coups[i]
    return A

# LOCAL index-parameterized window-response (tl.rho_loop is hardcoded
# to [0,2] -- the 3-node indices; using it at N=4 measured the WRONG
# window (Y,Z) and was caught by the beta-lemma fit failing at 38x).
def rho_ij(A, S, d, i, j):
    M = tl.expm3(A, d)
    return float((S @ M.T)[i, j] / math.sqrt(S[i, i] * S[j, j]))

def corner_ij(A, S, i, j, kappa, dmax, n=2400):
    ds = np.geomspace(1e-4, dmax, n)
    r2 = np.empty_like(ds)
    for k, d in enumerate(ds):
        r = rho_ij(A, S, float(d), i, j)
        r2[k] = r * r
    g = r2 - kappa
    ncross = int(np.sum((g[:-1] > 0) != (g[1:] > 0)))
    last_dn = None
    for k in range(len(ds) - 1):
        if g[k] > 0 and g[k+1] <= 0:
            last_dn = k
    if last_dn is None:
        return ncross, float('nan')
    lo, hi = float(ds[last_dn]), float(ds[last_dn + 1])
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if rho_ij(A, S, mid, i, j) ** 2 > kappa:
            lo = mid
        else:
            hi = mid
    return ncross, 0.5 * (lo + hi)

def corner_chain(rates, coups, level=0.5):
    A = chain_A(rates, coups)
    S = tl.stationary_kron(A, np.eye(len(rates)))
    i, j = 0, len(rates) - 1
    r0 = S[i, j] / math.sqrt(S[i, i] * S[j, j])
    kap = 1.0 - math.sqrt(1.0 - r0 * r0)
    nc, c = corner_ij(A, S, i, j, kap, 200.0 / min(rates))
    return c, nc, r0, A, S

def corner2(a1, a2, c=1.0):
    """2-node stage corner, LOCKED convention (reuse t3.standalone)."""
    return t3cor2(a1, a2, c)

def t3cor2(a1, a2, c):
    import importlib.util as iu
    spec = iu.spec_from_file_location("t3x", str(Path(__file__).with_name("tic-ou-three-node.py")))
    assert spec is not None and spec.loader is not None
    m = iu.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.corner2_standalone(a1, a2, c, 0.5)

def main():
    ok = True
    # guard: locked convention reproduces probe-5 Lambert-W at 2 nodes
    g0 = t3cor2(1.0, 1.0, 1.0)
    assert abs(g0 - 1.88774) < 2e-3, f"convention drift {g0}"
    print(f"locked-constant guard: 2-node (1,1) half-corner {g0:.4f} OK")

    print("\n== N=4 corner vs stage-sum (bet 1: sign structure persists?) ==")
    print(f"{'rates':>22} {'rho0^2':>8} {'D4':>8} {'sum(D2)':>8} {'relerr':>8} {'spread':>7}")
    rows = []
    cells = [(1.0, 2.0, 4.0, 8.0),      # wide, driver slowest
             (1.0, 1.5, 2.0, 3.0),     # clustered
             (1.0, 2.0, 3.0, 4.0),     # arithmetic
             (1.0, 1.2, 1.5, 2.0),     # very clustered
             (1.0, 4.0, 2.0, 8.0),     # scrambled
             (2.0, 1.0, 4.0, 2.0),     # alternating
             (1.0, 8.0, 2.0, 4.0),     # very wide
             (1.0, 0.5, 0.5, 0.5),     # downstream all SLOWER (N=3 +17% regime)
             (1.0, 0.5, 2.0, 0.5),      # mixed, downstream slow
             (2.0, 1.0, 0.5, 1.0),      # driver fastest, downstream slow
             (1.0, 0.25, 4.0, 0.5)]     # extreme mixed
    for rates in cells:
        coups = (1.0, 1.0, 1.0)
        D4, nc, r0, A, S = corner_chain(rates, coups)
        stages = [t3cor2(rates[i], rates[i + 1], 1.0) for i in range(3)]
        ssum = sum(stages)
        rel = (D4 - ssum) / D4
        spread = max(rates) / min(rates)
        print(f"{str(rates):>22} {r0*r0:8.5f} {D4:8.4f} {ssum:8.4f} {rel:+8.3f} {spread:7.1f}")
        rows.append(dict(rates=list(rates), rho0_sq=r0*r0, D4=D4,
                         stages=stages, sum=ssum, rel=rel, spread=spread))

    # N=3 comparison at same convention for continuity
    print("\n== N=3 continuity cells (same machinery, n=3) ==")
    for rates in [(1.0, 2.0, 4.0), (1.0, 1.5, 2.0), (1.0, 4.0, 2.0)]:
        coups = (1.0, 1.0)
        D3, nc, r0, A, S = corner_chain(rates, coups)
        stages = [t3cor2(rates[i], rates[i+1], 1.0) for i in range(2)]
        rel = (D3 - sum(stages)) / D3
        print(f"{str(rates):>18} D3={D3:8.4f} sum={sum(stages):8.4f} rel={rel:+.3f}")

    # beta-lemma at N=4: onset slope from moments
    print("\n== beta-lemma N=4 cross-check: onset = a1 (moment m=1) ==")
    for rates in [(1.0, 2.0, 4.0, 8.0), (1.0, 1.5, 2.0, 3.0)]:
        A = chain_A(rates, (1.0, 1.0, 1.0))
        S = tl.stationary_kron(A, np.eye(4))
        onset = float((S @ A.T)[0, 3] / S[0, 3])
        print(f"  rates {rates}: onset {onset:+.6f} vs a1 {rates[0]}")
        ok &= abs(onset - rates[0]) < 1e-9
        # mode fit vs beta_general_exact: lags scaled to 1/amax for
        # Vandermonde conditioning (first pass at fixed lags [0.05..1.5]
        # with rates to 8 gave cond ~1e7, fit error 38 -- the fit was
        # garbage, not the lemma)
        amax = max(rates)
        ds_lags = [0.03/amax, 0.08/amax, 0.2/amax, 0.5/amax]
        V = np.array([[math.exp(-ak*d) for ak in rates] for d in ds_lags])
        rhs = np.array([rho_ij(A, S, d, 0, 3) * math.sqrt(S[0,0]*S[3,3])
                        / S[0, 3] for d in ds_lags])
        Bfit = np.linalg.solve(V, rhs)
        bex = bl.beta_general_exact(*[float(r) for r in rates])
        err = max(abs(Bfit[k] - float(bex[k])) for k in range(4))
        # residual at an extra lag (family exactness) -- on the CORRECT
        # window (node 0 -> node 3), unlike the first pass (wrong index)
        dext = 2.0/amax
        fit = sum(Bfit[k]*math.exp(-rates[k]*dext) for k in range(4))
        resid = abs(fit - rho_ij(A, S, dext, 0, 3) * math.sqrt(S[0,0]*S[3,3]) / S[0, 3])
        print(f"    beta fit vs exact: worst |diff| {err:.2e}, extra-lag resid {resid:.2e}")
        ok &= err < 1e-9 and resid < 1e-9

    out = dict(rows=rows)
    Path(__file__).with_name("tic-ou-n4-results.json").write_text(
        __import__("json").dumps(out, indent=1))
    print("\nN=4 PROBE:", "OK" if ok else "ISSUES")
    raise SystemExit(0 if ok else 1)

if __name__ == "__main__":
    main()