#!/usr/bin/env python3
"""TIC-2 probe 9: THE LOOP (thread 1(e) in HANDOFF; bet 3 in the log).

System (chain Y -> Z -> W, loop closes W -> Y):
  dY = (c4 W - a1 Y) dt + s1 dN1
  dZ = (c2 Y - a2 Z) dt + s2 dN2
  dW = (c3 Z - a3 W) dt + s3 dN3
A = [[-a1, 0, c4], [c2, -a2, 0], [0, c3, -a3]]

HANDOFF instruction executed: characteristic polynomial derived BY HAND:
  p(lam) = det(lam I - A) = (lam+a1)(lam+a2)(lam+a3) - g,  g = c2 c3 c4
Stability (Routh-Hurwitz, all a>0): coefficients
  s1c = a1+a2+a3 > 0, s2c = a1a2+a1a3+a2a3 > 0, s3c = a1a2a3 - g,
  need s3c > 0 and s1c*s2c > s3c. But
  s1c*s2c - a1a2a3 = sum_sym(a_i^2 a_j) + 2 a1a2a3 > 0,
  so stability <=> g < a1a2a3. Loop-gain geometric mean vs rate
  geometric mean. At g = a1a2a3: zero eigenvalue (marginal).

Equal-rate loop (a_i = a): B := A + aI = [[0,0,c4],[c2,0,0],[0,c3,0]],
B^2 = [[0,c3c4,0],[0,0,c2c4],[c2c3,0,0]], B^3 = g I.
Eigenvalues lam_k = -a + g^(1/3) w_k (w = cube roots of unity):
  ONE REAL mode -a+g^(1/3) (slow -- decays at rate a - g^(1/3))
  ONE CONJUGATE PAIR -a - g^(1/3)/2 +- i (sqrt(3)/2) g^(1/3)
=> the loop SYNTHESIZES A FREQUENCY nu = (sqrt(3)/2) g^(1/3) that
   matches NO nodal rate (new scale from loop gain alone).
   exp(B d) = f0(d) I + f1(d) B + f2(d) B^2 with
   f_j(x) = (1/3) sum_k w_k^(-j) e^(w_k x)  [exact, closed form].

BET 3 REFINEMENT TO TEST: rho_13(d) = (S e^{A^T d})_13 STAYS a finite
3-exponential sum (any 3x3 exp is), but over the ROOTS OF THE CUBIC,
not the nodal rates. Triangularity's gift was never finiteness -- it
was (i) exponents = component rates, (ii) coupling-free amplitudes
(beta-lemma, proven this run in tic-ou-beta-lemma.py), (iii) rise-rate
invariant = a1. Test which of these die under loop closure.

VERIFICATION LADDER (verification must change the inference path):
  v1  eigvals(A) (QR) vs np.roots(charpoly) (companion)  [two algorithms]
  v2  expm3 (scaling-squaring Taylor) vs eigendecomposition exp
  v3  equal-rate closed exp (B^3=gI root-of-unity filters) vs expm3
  v4  Lyapunov residual of kron-solved S (9x9 linear system)
  v5  S by quadrature of expm3 (formula-redundancy guard)
  v6  EXACT-transition MC on the LOOP dynamics (samples the SDE)
  v7  6x6 joint-covariance MI vs closed rho-family
  v8  c4->0: loop machinery reproduces the VERIFIED 3-node chain family
  v9  LOCKED-CONSTANT convention guard: 2-node (1,1) half-corner
      must reproduce probe 5's Lambert-W 1.8878 (c=1 convention).
"""
import json, math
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

t3 = load("t3", "tic-ou-three-node.py")     # functions only; no side effects
fam = load("fam", "tic-ou-family-check.py")

# ------------------------------------------------------------------ system
def loop_A(a1, a2, a3, c2, c3, c4):
    return np.array([[-a1, 0.0, c4], [c2, -a2, 0.0], [0.0, c3, -a3]])

def charpoly_coeffs(a1, a2, a3, g):
    """[1, s1c, s2c, s3c] for p(lam) = (lam+a1)(lam+a2)(lam+a3) - g."""
    return [1.0, a1 + a2 + a3, a1*a2 + a1*a3 + a2*a3, a1*a2*a3 - g]

def charpoly_roots(a1, a2, a3, g):
    return np.roots(charpoly_coeffs(a1, a2, a3, g))

# ------------------------------------------------------------ matrix exp
def expm3(A, d):
    """Scaling-and-squaring + Taylor (generic; same algorithm family as
    three-node's, kept independent of the eigendecomposition path)."""
    x = A * d
    n = 0
    while np.linalg.norm(x, np.inf) > 0.25:
        x = x / 2.0
        n += 1
    E = np.eye(A.shape[0])
    term = np.eye(A.shape[0])
    for k in range(1, 30):
        term = term @ x / k
        E = E + term
    for _ in range(n):
        E = E @ E
    return E

def exp_eig(A, d):
    """exp(A d) via eigendecomposition (independent of expm3)."""
    lam, V = np.linalg.eig(A)
    return V @ np.diag(np.exp(lam * d)) @ np.linalg.inv(V)

W3 = [np.exp(2j * math.pi * k / 3) for k in range(3)]

def froots(x, j):
    """f_j(x) = (1/3) sum_k w_k^{-j} e^{w_k x} = sum_{m = j mod 3} x^m/m!."""
    return sum(W3[k] ** (-j) * np.exp(W3[k] * x) for k in range(3)) / 3.0

def expB_equalrate(c2, c3, c4, d, g=None):
    """exp(B d), B = [[0,0,c4],[c2,0,0],[0,c3,0]], via B^3 = g I:
    exp(Bd) = f0(wd) I + f1(wd)/w B + f2(wd)/w^2 B^2, w = g^(1/3)."""
    if g is None:
        g = c2 * c3 * c4
    w = g ** (1.0 / 3.0)
    B = np.array([[0.0, 0.0, c4], [c2, 0.0, 0.0], [0.0, c3, 0.0]])
    B2 = B @ B
    x = w * d
    E = (froots(x, 0).real * np.eye(3)
         + (froots(x, 1).real / w) * B
         + (froots(x, 2).real / (w * w)) * B2)
    return E

def expA_equalrate_loop(a, c2, c3, c4, d):
    """exp(A d) = e^{-a d} exp(B d) for the equal-rate loop."""
    return math.exp(-a * d) * expB_equalrate(c2, c3, c4, d)

# ------------------------------------------------------------ stationary
def stationary_kron(A, Q):
    """Solve A S + S A^T + Q = 0 as a 9x9 linear system (kron).
    Row-major vec: vec(A S B) = (B^T kron A) vec(S).
      A S = A S I    -> (I kron A) vec(S)
      S A^T = I S A^T -> (A kron I) vec(S)   [since (A^T)^T = A]
    """
    n = A.shape[0]
    M = np.kron(np.eye(n), A) + np.kron(A, np.eye(n))
    rhs = -Q.reshape(-1)          # row-major vec
    s = np.linalg.solve(M, rhs)
    return s.reshape(n, n)

def stationary_loop(a1, a2, a3, c2, c3, c4, s1, s2, s3):
    A = loop_A(a1, a2, a3, c2, c3, c4)
    Q = np.diag([s1*s1, s2*s2, s3*s3])
    return stationary_kron(A, Q)

def G_quad(A, Q, d, dt_max=0.001):
    """G(d) = int_0^d e^{At} Q e^{A^T t} dt by fine quadrature (expm3).
    Density matched to three-node's v5 (npts ~ 400*amax*d, floor 3000);
    the first run at dt_max=0.004/floor-64 left 7e-4 nats of quadrature
    error in v7 -- caught by the ladder, not by inspection."""
    amax = max(1.0, float(np.max(np.abs(np.diag(A)))))
    npts = max(3000, int(math.ceil(d * amax / dt_max)) + 1)
    ts = np.linspace(0.0, d, npts)
    dtq = d / (npts - 1)
    acc = np.zeros((A.shape[0],)*2)
    for t in ts:
        E = expm3(A, float(t))
        acc += E @ Q @ E.T
    return acc * dtq

def S_quad(A, Q, T):
    return G_quad(A, Q, T, dt_max=0.004)

# -------------------------------------------------------- window response
def cov_Y0_Wd_loop(A, S, d, expfn=expm3):
    M = expfn(A, d)
    return float((S @ M.T)[0, 2])

def rho_loop(A, S, d, expfn=expm3):
    C = cov_Y0_Wd_loop(A, S, d, expfn)
    return C / math.sqrt(S[0, 0] * S[2, 2])

def rho0_sq(S):
    return S[0, 2] ** 2 / (S[0, 0] * S[2, 2])

def mi_from_Sig(A, S, Q, d):
    M = expm3(A, d)
    G = G_quad(A, Q, d)
    Vp = M @ S @ M.T + G
    C = S @ M.T
    Sig = np.zeros((6, 6))
    Sig[:3, :3] = S
    Sig[3:, 3:] = Vp
    Sig[:3, 3:] = C
    Sig[3:, :3] = C.T
    j1, i0 = 5, 0
    v = Sig[j1, j1] - Sig[j1, i0] ** 2 / Sig[i0, i0]
    return 0.5 * math.log(Sig[j1, j1] / v)

# ----------------------------------------------------------- corners
def kappa_half(r0sq):
    """LOCKED convention (probe 5 / three-node mi_level_kappa):
    half-MI level kappa = 1 - sqrt(1 - rho0^2). Guarded in v9."""
    return 1.0 - math.sqrt(1.0 - r0sq)

def rho_sq_grid(A, S, dmax, n=2400, expfn=expm3):
    ds = np.geomspace(1e-4, dmax, n)
    r2 = np.empty_like(ds)
    for i, d in enumerate(ds):
        r = rho_loop(A, S, float(d), expfn)
        r2[i] = r * r
    return ds, r2

def crossings(A, S, ds, r2, level):
    """Count down/up crossings of rho^2 through `level`, and locate the
    LAST downcross (the tail corner: where the window response finally
    falls below the level and stays)."""
    g = r2 - level
    ncross = int(np.sum((g[:-1] > 0) != (g[1:] > 0)))
    last_dn = None
    for i in range(len(ds) - 1):
        if g[i] > 0 and g[i+1] <= 0:
            last_dn = i
    if last_dn is None:
        return ncross, float('nan')
    lo, hi = float(ds[last_dn]), float(ds[last_dn + 1])
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if rho_loop(A, S, mid) ** 2 > level:
            lo = mid
        else:
            hi = mid
    return ncross, 0.5 * (lo + hi)

def corner_loop(A, S, level_kappa, dmax):
    ds, r2 = rho_sq_grid(A, S, dmax)
    n, c = crossings(A, S, ds, r2, level_kappa)
    return n, c

# --------------------------------------------------------------- checks
def run_checks():
    ok = True
    cells = [  # (a1,a2,a3,c2,c3,c4,s1,s2,s3) -- ALL STABLE (g < a1a2a3)
        (1.0, 1.0, 1.0, 1.0, 1.0, 0.5, 1, 1, 1),
        (1.0, 2.0, 4.0, 1.0, 1.0, 2.0, 1, 1, 1),
        (1.0, 0.5, 2.0, 0.5, 2.0, 0.5, 1, 1, 1),
        (2.0, 1.0, 0.5, 1.0, 1.0, 0.5, 1, 1, 1),
        (1.0, 1.0, 2.0, 1.0, 2.0, 0.25, 1, 1, 1),
    ]
    # v1: eigvals vs charpoly roots (match by sorted (re, im))
    worst = 0.0
    for (a1, a2, a3, c2, c3, c4, *_rest) in cells:
        A = loop_A(a1, a2, a3, c2, c3, c4)
        g = c2 * c3 * c4
        r1 = np.linalg.eigvals(A)
        r2 = charpoly_roots(a1, a2, a3, g)
        k1 = sorted(r1, key=lambda z: (round(z.real, 9), round(z.imag, 9)))
        k2 = sorted(r2, key=lambda z: (round(z.real, 9), round(z.imag, 9)))
        worst = max(worst, max(abs(x - y) for x, y in zip(k1, k2)))
    print(f"v1 eigvals vs charpoly roots: worst |diff| {worst:.3e}")
    ok &= worst < 1e-9

    # v2: expm3 vs eig exp
    worst = 0.0
    for (a1, a2, a3, c2, c3, c4, *_r) in cells:
        A = loop_A(a1, a2, a3, c2, c3, c4)
        for d in [0.05, 0.5, 2.0, 8.0]:
            E1 = expm3(A, d)
            E2 = exp_eig(A, d)
            worst = max(worst, float(np.max(np.abs(E1 - E2)) /
                                     max(1e-12, np.max(np.abs(E2)))))
    print(f"v2 expm3 vs eigendecomposition exp: worst rel err {worst:.3e}")
    ok &= worst < 1e-9

    # v3: equal-rate closed form vs expm3
    worst = 0.0
    for (c2, c3, c4) in [(1, 1, 0.5), (0.5, 2, 2), (2, 0.5, 0.5), (1, 4, 0.5)]:
        A = loop_A(1.0, 1.0, 1.0, c2, c3, c4)
        for d in [0.05, 0.5, 1.0, 4.0]:
            E1 = expA_equalrate_loop(1.0, c2, c3, c4, d)
            E2 = expm3(A, d)
            worst = max(worst, float(np.max(np.abs(E1 - E2)) /
                                     max(1e-12, np.max(np.abs(E2)))))
    print(f"v3 equal-rate B^3=gI closed exp vs expm3: worst rel err {worst:.3e}")
    ok &= worst < 1e-10

    # v4: Lyapunov residual of kron-solved S
    worst = 0.0
    for (a1, a2, a3, c2, c3, c4, s1, s2, s3) in cells:
        A = loop_A(a1, a2, a3, c2, c3, c4)
        Q = np.diag([s1*s1, s2*s2, s3*s3])
        S = stationary_kron(A, Q)
        R = A @ S + S @ A.T + Q
        scale = max(float(np.max(np.abs(S))), 1e-9)
        worst = max(worst, float(np.max(np.abs(R))) / scale)
    print(f"v4 Lyapunov residual (kron-solved S, relative): worst {worst:.3e}")
    ok &= worst < 1e-10

    # v5: S by quadrature vs kron
    worst = 0.0
    for (a1, a2, a3, c2, c3, c4, s1, s2, s3) in cells[:3]:
        A = loop_A(a1, a2, a3, c2, c3, c4)
        Q = np.diag([s1*s1, s2*s2, s3*s3])
        S = stationary_kron(A, Q)
        slow = max(-np.linalg.eigvals(A).real)  # slowest decay rate (>0 stable)
        T = min(120.0, 40.0 / slow)
        Sq = S_quad(A, Q, T)
        worst = max(worst, float(np.max(np.abs(Sq - S))) /
                    max(float(np.max(np.abs(S))), 1e-12))
    print(f"v5 S quadrature vs kron solve: worst rel err {worst:.3e}")
    ok &= worst < 5e-3

    # v6: exact-transition MC on the LOOP dynamics
    for (a1, a2, a3, c2, c3, c4) in [(1.0, 2.0, 4.0, 1.0, 1.0, 2.0),
                                      (1.0, 1.0, 1.0, 1.0, 1.0, 0.5)]:
        A = loop_A(a1, a2, a3, c2, c3, c4)
        Q = np.diag([1.0, 1.0, 1.0])
        S = stationary_kron(A, Q)
        rng = np.random.default_rng(11)
        dt = 0.15
        slow = max(-np.linalg.eigvals(A).real)
        nsteps = int(30000 * (0.2 / max(slow, 0.05)))  # scale to mixing
        nsteps = min(nsteps, 120000)
        nburn = nsteps // 10
        E_dt = expm3(A, dt)
        L = np.linalg.cholesky(G_quad(A, Q, dt) + 1e-14 * np.eye(3))
        N = 200
        X = np.zeros((N, 3))
        acc = np.zeros((3, 3))
        for k in range(nsteps + nburn):
            X = X @ E_dt.T + rng.standard_normal((N, 3)) @ L.T
            if k >= nburn:
                acc += X.T @ X
        Smc = acc / ((nsteps) * N)
        relerr = np.abs(Smc - S) / np.abs(S)
        print(f"v6 loop exact-transition MC (a={a1},{a2},{a3} g={c2*c3*c4:.2f}, "
              f"n={nsteps*N}): max rel err {relerr.max():.3e}")
        ok &= relerr.max() < 0.05

    # v7: 6x6 MI vs closed rho family (stable cells only -- S must be PSD)
    worst = 0.0
    n7 = 0
    for (a1, a2, a3, c2, c3, c4) in [(1.0, 1.0, 1.0, 1.0, 1.0, 0.5),
                                     (1.0, 2.0, 4.0, 1.0, 1.0, 2.0),
                                     (1.0, 0.5, 2.0, 0.5, 2.0, 0.5)]:
        A = loop_A(a1, a2, a3, c2, c3, c4)
        Q = np.eye(3)
        S = stationary_kron(A, Q)
        for d in [0.05, 0.3, 1.0, 3.0]:
            mn = mi_from_Sig(A, S, Q, d)
            r2 = rho_loop(A, S, d) ** 2
            mc = 0.5 * math.log(1.0 / (1.0 - r2))
            worst = max(worst, abs(mn - mc))
            n7 += 1
    print(f"v7 6x6 MI vs closed rho family: worst |diff| {worst:.3e} nats "
          f"over {n7} cells")
    ok &= worst < 2e-4

    # v8: c4 -> 0 reduces to the VERIFIED 3-node chain
    worst = 0.0
    for (a1, a2, a3, c2, c3) in [(1.0, 2.0, 4.0, 1.0, 1.0), (1.0, 0.5, 2.0, 1.0, 1.0)]:
        A = loop_A(a1, a2, a3, c2, c3, 1e-9)
        Q = np.eye(3)
        S = stationary_kron(A, Q)
        Schain = t3.stationary3(a1, a2, a3, c2, c3, 1, 1, 1)
        worst = max(worst, float(np.max(np.abs(S - Schain)) /
                                max(1e-12, np.max(np.abs(Schain)))))
        for d in [0.3, 1.5]:
            cl = cov_Y0_Wd_loop(A, S, d)
            cc = t3.cov_Y0_Wd(a1, a2, a3, c2, c3, 1, 1, 1, d)
            worst = max(worst, abs(cl - cc) / max(1e-12, abs(cc)))
    print(f"v8 c4->0 chain reduction (S AND cov): worst rel err {worst:.3e}")
    ok &= worst < 1e-5

    # v9: LOCKED-CONSTANT convention guard (probe 5 Lambert-W, c=1 cell)
    ch = t3.corner2_standalone(1.0, 1.0, 1.0, 0.5)
    assert abs(ch - 1.88774) < 2e-3, f"half-corner convention drift: {ch}"
    print(f"v9 locked constant: 2-node (1,1,c=1) half-corner {ch:.4f} "
          f"(probe-5 Lambert-W 1.8878) OK")

    # v10: BY-HAND perturbation eps_k = g / prod_{j!=k}(a_j - a_k)
    # (valid only for g << min_k prod; tested at g <= 0.01 g*)
    worst = 0.0
    for (a1, a2, a3) in [(1.0, 2.0, 4.0), (1.0, 0.5, 2.0), (2.0, 1.0, 0.5)]:
        gstar = a1 * a2 * a3
        for frac in [0.001, 0.01]:
            g = frac * gstar
            roots = charpoly_roots(a1, a2, a3, g)
            aa = [a1, a2, a3]
            eps = []
            for k in range(3):
                prod = 1.0
                for j in range(3):
                    if j != k:
                        prod *= (aa[j] - aa[k])
                eps.append(g / prod)
            pred = sorted([-aa[k] + eps[k] for k in range(3)])
            obs = sorted(roots, key=lambda z: z.real)
            worst = max(worst, max(abs(pred[k] - obs[k].real) / max(1e-12, abs(obs[k].real))
                                  for k in range(3)))
    print(f"v10 perturbation eps_k = g/prod(a_j-a_k) vs actual roots: "
          f"worst rel err {worst:.3e} (g <= 0.01 g*)")
    ok &= worst < 0.05

    return ok

# ---------------------------------------------------------------- science
def main():
    ok = run_checks()
    if not ok:
        print("CHECKS FAILED -- results not trusted")
        Path(__file__).with_name("tic-ou-loop-results.json").write_text(
            json.dumps(dict(status="CHECKS_FAILED")))
        raise SystemExit(1)
    print("ALL CHECKS PASSED\n")

    out: dict = dict(status="OK", sections={})

    # ---- S1: stability threshold g* = a1a2a3 ----------------------------
    print("== S1: stability threshold: stationary exists iff g < a1a2a3 ==")
    s1_rows: list = []
    for (a1, a2, a3) in [(1.0, 1.0, 1.0), (1.0, 2.0, 4.0), (1.0, 0.5, 2.0)]:
        gstar = a1 * a2 * a3
        row = dict(rates=[a1, a2, a3], gstar=gstar, probes=[])
        for rel in [0.95, 1.0, 1.05]:
            g = rel * gstar
            c2 = c3 = 1.0
            c4 = g / (c2 * c3)
            A = loop_A(a1, a2, a3, c2, c3, c4)
            maxre = float(np.max(np.linalg.eigvals(A).real))
            stable = maxre < 0
            Spd = None
            if stable:
                try:
                    S = stationary_kron(A, np.eye(3))
                    Spd = float(np.min(np.linalg.eigvalsh(S))) > 0
                except np.linalg.LinAlgError:
                    Spd = False
            elif maxre > 0:
                # unstable: the kron system is generically solvable but S
                # cannot be PSD; solve to check (and to show non-PSDness)
                try:
                    S = stationary_kron(A, np.eye(3))
                    Spd = float(np.min(np.linalg.eigvalsh(S))) > 0
                except np.linalg.LinAlgError:
                    Spd = None
            row["probes"].append(dict(rel_g=rel, g=g, max_eig_re=maxre,
                                      stable=stable, S_pd=Spd))
            print(f"  rates {a1},{a2},{a3}: g/g*={rel:.2f} "
                  f"max Re(lam)={maxre:+.4f} stable={stable} S_pd={Spd}")
        s1_rows.append(row)
    out["sections"]["stability"] = s1_rows

    # ---- S2: emergent frequency (equal rate) + eigen tables ------------
    print("\n== S2: eigen structure: nodal (chain) vs loop roots ==")
    print(f"{'rates':>14} {'g/g*':>6} {'lam (loop roots)':>34} {'nu_meas':>8} {'nu_pred':>8}")
    s2_rows = []
    for (a1, a2, a3) in [(1.0, 1.0, 1.0), (1.0, 2.0, 4.0), (1.0, 0.5, 2.0)]:
        gstar = a1 * a2 * a3
        for rel in [0.125, 0.5, 0.9]:
            g = rel * gstar
            c2 = c3 = 1.0
            c4 = g
            A = loop_A(a1, a2, a3, c2, c3, c4)
            roots = np.linalg.eigvals(A)
            nu = float(np.max(np.abs(roots.imag)))
            nu_pred = float('nan')
            if a1 == a2 == a3:
                nu_pred = math.sqrt(3.0) / 2.0 * g ** (1.0 / 3.0)
            rs = sorted(roots, key=lambda z: (z.real, z.imag))
            print(f"{str((a1,a2,a3)):>14} {rel:6.3f} "
                  f"{str([complex(round(z.real,4), round(z.imag,4)) for z in rs]):>34} "
                  f"{nu:8.4f} {nu_pred:8.4f}")
            s2_rows.append(dict(rates=[a1,a2,a3], rel_g=rel, g=g,
                                roots=[complex(z) for z in roots],
                                nu=nu, nu_pred=nu_pred,
                                nodal=[a1,a2,a3]))
    out["sections"]["eigen"] = s2_rows

    # ---- S3: mode fit over CUBIC ROOTS is exact; amplitudes ------------
    print("\n== S3: rho_13 as a finite sum over the CUBIC roots (not nodal) ==")
    print(f"{'cell':>22} {'fit_res':>9} {'gamma (normalized)':>34} {'nodal-fit res':>13}")
    s3_rows = []
    for (a1, a2, a3, c2, c3, c4) in [
            (1.0, 2.0, 4.0, 1.0, 1.0, 2.0),
            (1.0, 0.5, 2.0, 0.5, 2.0, 0.5),
            (1.0, 1.0, 1.0, 1.0, 1.0, 0.5),
            (2.0, 1.0, 0.5, 1.0, 1.0, 0.5)]:
        A = loop_A(a1, a2, a3, c2, c3, c4)
        S = stationary_kron(A, np.eye(3))
        g = c2 * c3 * c4
        roots = np.linalg.eigvals(A)
        # fit rho_13(d) = rho0 * sum_k g_k e^{lam_k d} at 3 lags (complex solve)
        dj = [0.2 / max(a1, a2, a3), 0.8 / max(a1, a2, a3), 2.5 / max(a1, a2, a3)]
        V = np.array([[np.exp(l * d) for l in roots] for d in dj], dtype=complex)
        rhs = np.array([rho_loop(A, S, d) for d in dj])
        gam = np.linalg.solve(V, rhs)
        # residual at extra lags
        res = 0.0
        for d in [1.5 / max(a1,a2,a3), 4.0 / max(a1,a2,a3)]:
            fit = sum(gam[k] * np.exp(roots[k] * d) for k in range(3))
            res = max(res, abs(fit - rho_loop(A, S, d)))
        # compare: fit over NODAL rates (would be exact for the chain)
        Vn = np.array([[math.exp(-a * d) for a in (a1, a2, a3)] for d in dj])
        try:
            gn = np.linalg.solve(Vn, rhs)
            resn = 0.0
            for d in [1.5 / max(a1,a2,a3), 4.0 / max(a1,a2,a3)]:
                fitn = sum(gn[k] * math.exp(-(a1,a2,a3)[k] * d) for k in range(3))
                resn = max(resn, abs(fitn - rho_loop(A, S, d)))
        except np.linalg.LinAlgError:
            resn = float('nan')
        print(f"{str((a1,a2,a3,c2,c3,c4)):>22} {res:9.2e} "
              f"{str([complex(round(z.real,3), round(z.imag,3)) for z in gam]):>34} {resn:13.2e}")
        s3_rows.append(dict(cell=[a1,a2,a3,c2,c3,c4], g=g,
                            roots=[complex(z) for z in roots],
                            gamma=[complex(z) for z in gam],
                            fit_res=res, nodal_fit_res=resn))
    out["sections"]["mode_fit"] = s3_rows

    # ---- S3b: are loop amplitudes coupling-free at fixed g? -------------
    print("\n== S3b: coupling-entanglement test (fixed g, varied c-vector) ==")
    print(f"{'rates':>12} {'g':>5} {'c-vector':>18} {'rho0^2':>8} "
          f"{'Phi(0.5/amax)':>13} {'Phi(2/amax)':>12}")
    s3b_rows = []
    for (a1, a2, a3) in [(1.0, 2.0, 4.0)]:
        g = 2.0
        base = None
        for (c2, c3, c4) in [(1.0, 1.0, 2.0), (0.5, 2.0, 2.0),
                              (2.0, 0.5, 2.0), (1.0, 4.0, 0.5), (4.0, 0.5, 1.0)]:
            assert abs(c2 * c3 * c4 - g) < 1e-12
            A = loop_A(a1, a2, a3, c2, c3, c4)
            S = stationary_kron(A, np.eye(3))
            r0 = rho0_sq(S)
            amax = max(a1, a2, a3)
            phis = []
            for d in [0.5 / amax, 2.0 / amax]:
                phis.append(rho_loop(A, S, d) / math.sqrt(r0))
            if base is None:
                base = phis
            spread = max(abs(phis[k] - base[k]) for k in range(len(phis)))
            print(f"{str((a1,a2,a3)):>12} {g:5.1f} {str((c2,c3,c4)):>18} "
                  f"{r0:8.5f} {phis[0]:13.6f} {phis[1]:12.6f}  spread {spread:.2e}")
            s3b_rows.append(dict(rates=[a1,a2,a3], g=g, cvec=[c2,c3,c4],
                                rho0_sq=r0, phis=phis, spread_vs_first=spread))
    out["sections"]["coupling_entanglement"] = s3b_rows

    # ---- S4: onset-rate invariant under loop closure ---------------------
    print("\n== S4: onset rate rho'(0)/rho0: chain gives a1 exactly; loop? ==")
    print(f"{'rates':>12} {'g/g*':>6} {'onset':>8} {'a1':>4}")
    s4_rows = []
    for (a1, a2, a3) in [(1.0, 2.0, 4.0), (1.0, 1.0, 1.0)]:
        gstar = a1 * a2 * a3
        for rel in [0.0, 0.05, 0.2, 0.5, 0.9]:
            g = rel * gstar
            c2 = c3 = 1.0
            c4 = g / (c2 * c3)
            A = loop_A(a1, a2, a3, c2, c3, c4)
            S = stationary_kron(A, np.eye(3))
            onset = float((S @ A.T)[0, 2] / S[0, 2])
            print(f"{str((a1,a2,a3)):>12} {rel:6.2f} {onset:8.4f} {a1:4.1f}")
            s4_rows.append(dict(rates=[a1,a2,a3], rel_g=rel, onset=onset, a1=a1))
    out["sections"]["onset"] = s4_rows

    # ---- S5: corner + plateau near criticality (equal-rate loop) --------
    print("\n== S5: corner & plateau vs g (equal-rate loop, a=1) ==")
    print(f"{'g':>6} {'omega':>7} {'a-om':>8} {'rho0^2':>8} {'plateau':>8} "
          f"{'ncross':>6} {'corner':>9} {'corner*(a-om)':>13}")
    s5_rows = []
    for g in [0.05, 0.2, 0.5, 0.8, 0.9, 0.95, 0.99]:
        a = 1.0
        c2 = c3 = 1.0
        c4 = g
        A = loop_A(a, a, a, c2, c3, c4)
        S = stationary_kron(A, np.eye(3))
        r0 = rho0_sq(S)
        kap = kappa_half(r0)
        w = g ** (1.0 / 3.0)
        gap = a - w
        dmax = min(20000.0, max(80.0, 15.0 / max(gap, 1e-6)))
        nc, corner = corner_loop(A, S, kap, dmax)
        plat = 0.5 * math.log(1.0 / (1.0 - r0))
        print(f"{g:6.3f} {w:7.4f} {gap:8.4f} {r0:8.5f} {plat:8.4f} "
              f"{nc:6d} {corner:9.3f} {corner*gap:13.4f}")
        s5_rows.append(dict(g=g, omega=w, gap=gap, rho0_sq=r0,
                            plateau=plat, ncross=nc, corner=corner,
                            corner_x_gap=corner * gap))
    out["sections"]["critical"] = s5_rows

    # ---- S6: multi-crossing scan (oscillatory window response?) --------
    print("\n== S6: level-crossing multiplicity at the half-MI level ==")
    s6_rows = []
    worst_mult = 0
    for (a1, a2, a3) in [(1.0, 1.0, 1.0), (1.0, 2.0, 4.0), (1.0, 0.5, 2.0),
                         (2.0, 1.0, 0.5)]:
        gstar = a1 * a2 * a3
        for rel in [0.5, 0.9, 0.99]:
            g = rel * gstar
            A = loop_A(a1, a2, a3, 1.0, 1.0, g)
            S = stationary_kron(A, np.eye(3))
            r0 = rho0_sq(S)
            kap = kappa_half(r0)
            amax = max(a1, a2, a3)
            dmax = 120.0 / min(a1, a2, a3) * (1.0 if rel < 0.9 else 10.0)
            nc, corner = corner_loop(A, S, kap, dmax)
            worst_mult = max(worst_mult, nc)
            s6_rows.append(dict(rates=[a1,a2,a3], rel_g=rel, ncross=nc,
                               corner=corner))
            print(f"  rates {a1},{a2},{a3} g/g*={rel:.2f}: crossings={nc} "
                  f"corner={corner:.4f}")
    print(f"  max crossings observed: {worst_mult}")
    out["sections"]["multiplicity"] = s6_rows

    # ---- S7: 2-node loop sign algebra (bonus; the dyad case) -----------
    print("\n== S7: 2-node loops: positive = slowing only; negative = frequency ==")
    s7_rows = []
    for (a1, a2, c2, c4) in [(1.0, 1.0, 1.0, 0.5), (1.0, 1.0, 1.0, 0.9),
                             (1.0, 1.0, 1.0, -0.9), (1.0, 2.0, 1.0, -2.0),
                             (1.0, 1.0, 2.0, -0.5)]:
        A2 = np.array([[-a1, c4], [c2, -a2]])
        lam = np.linalg.eigvals(A2)
        nu = float(np.max(np.abs(lam.imag)))
        osc = nu > 1e-12
        # predicted: complex iff (a1-a2)^2 + 4 c2 c4 < 0
        pred_osc = (a1 - a2) ** 2 + 4 * c2 * c4 < 0
        pred_nu = math.sqrt(max(0.0, -((a1 - a2) ** 2 + 4 * c2 * c4))) / 2.0
        print(f"  (a={a1},{a2} c={c2},{c4}): lam={sorted(lam, key=lambda z: z.real)} "
              f"nu={nu:.4f} pred_nu={pred_nu:.4f} osc={osc} pred={pred_osc}")
        s7_rows.append(dict(a=[a1,a2], c=[c2,c4], lam=[complex(z) for z in lam],
                            nu=nu, pred_nu=pred_nu, osc=osc, pred_osc=pred_osc))
    out["sections"]["two_node_loop"] = s7_rows

    p = Path(__file__).with_name("tic-ou-loop-results.json")
    def _cpx(o):
        if isinstance(o, complex):
            return [round(o.real, 12), round(o.imag, 12)]
        if isinstance(o, (np.complex128, np.complex64)):
            return [round(float(o.real), 12), round(float(o.imag), 12)]
        if isinstance(o, np.floating):
            return float(o)
        if isinstance(o, np.integer):
            return int(o)
        if isinstance(o, np.ndarray):
            return o.tolist()
        raise TypeError(f"unserializable {type(o)}")
    p.write_text(json.dumps(out, indent=1, default=_cpx))
    print("saved", p)

if __name__ == "__main__":
    main()