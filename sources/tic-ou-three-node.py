#!/usr/bin/env python3
"""TIC-2 probe 7: THREE-NODE chain (thread 1(b) in HANDOFF).

  dY = -a1 Y dt + s1 dN1
  dZ = (c2 Y - a2 Z) dt + s2 dN2
  dW = (c3 Z - a3 W) dt + s3 dN3

Questions:
  (i)  Does the window-response family stay EXACTLY solvable at three
       nodes? Claim: I(Y0; W_d) = 0.5*log(1/(1 - rho13(d)^2)) with
       rho13(d) = Cov(Y0, W_d)/sqrt(Var Y Var W) CLOSED FORM.
  (ii) HANDOFF: "do corners stack in a relaxation spectrum (additively?
       at the slowest mode?)" -- the Flack time-scales claim formalized.
       Predictors tested against the measured 3-node corner:
         corner2(Y,Z), corner2(Z,W), their SUM, their MAX, slowest 1/a1.
  (iii) Mode structure: rho13(d) = sum_k A_k e^{-a_k d} (distinct rates)
        -- which modes reach the output W? resonance annihilations?
  (iv) Multi-scale signature: corner ratio R = d_quarter/d_half
       (single-exponential baseline R = 2.0).

VERIFICATION LADDER (house rule: verification must change the inference
path -- each check below uses a DIFFERENT construction):
  v1 closed expA3 vs scaling-and-squaring expm3          [different path]
  v2 EXACT-transition MC: X' = E(dt)X + N(0,G(dt)) -- exact for OU at any
     dt; samples the DYNAMICS, not the algebra               [SDE as stated]
  v3 Lyapunov residual ||A S + S A^T + Q|| (all cells)    [defining eqn]
  v4 S by direct quadrature integral of e^{At} Q e^{A^Tt} [formula-redundancy
     only; algebra guard for S = v3, dynamics guard = v2]
  v5 6x6 joint-covariance MI vs closed family             [different path]
  v6 c3->0 reduction: I(Y0; Z_d) from 3-node machinery equals the
     verified 2-node closed family (family-check C_cross) [limit]
All asserts must pass or the script exits nonzero and results are not
trusted.
"""
import json, math
import numpy as np
from pathlib import Path
import importlib.util

spec = importlib.util.spec_from_file_location(
    "famcheck", str(Path(__file__).with_name("tic-ou-family-check.py")))
fam = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fam)

# ---------------------------------------------------------------- kernels
def K(u, v, d):
    """int_0^d e^{-v(d-t)} e^{-u t} dt  (u==v limit: d*e^{-u d})."""
    if abs(u - v) < 1e-9:
        return d * math.exp(-u * d)
    return (math.exp(-u * d) - math.exp(-v * d)) / (v - u)

def expA3(a1, a2, a3, c2, c3, d):
    """Closed exp(A d) for the chain. e31 = two-stage kernel
    c2 c3 [K(a1,a3) - K(a2,a3)]/(a2 - a1) with resonance limits."""
    e11, e22, e33 = math.exp(-a1*d), math.exp(-a2*d), math.exp(-a3*d)
    e21 = c2 * K(a1, a2, d)
    e32 = c3 * K(a2, a3, d)
    if abs(a1 - a2) < 1e-9 and abs(a2 - a3) < 1e-9:
        e31 = c2 * c3 * 0.5 * d * d * math.exp(-a1 * d)
    elif abs(a1 - a2) < 1e-9:
        # limit of (K(a1,a3)-K(a2,a3))/(a2-a1) = -dK/du|_{u=a1,v=a3}
        u, v = a1, a3
        e31 = c2 * c3 * (d*math.exp(-u*d)*(v-u) - (math.exp(-u*d)-math.exp(-v*d))) / (v-u)**2
    else:
        e31 = c2 * c3 * (K(a1, a3, d) - K(a2, a3, d)) / (a2 - a1)
    return np.array([[e11, 0.0, 0.0], [e21, e22, 0.0], [e31, e32, e33]])

def expm3(A, d):
    """Scaling-and-squaring + Taylor. Independent of expA3."""
    x = A * d
    n = 0
    while np.linalg.norm(x, np.inf) > 0.25:
        x = x / 2.0
        n += 1
    E = np.eye(3)
    term = np.eye(3)
    for k in range(1, 30):
        term = term @ x / k
        E = E + term
    for _ in range(n):
        E = E @ E
    return E

def stationary3(a1, a2, a3, c2, c3, s1, s2, s3):
    S11 = s1*s1 / (2*a1)
    S12 = c2 * S11 / (a1 + a2)
    S13 = c3 * S12 / (a1 + a3)
    S22 = (c2*S12 + s2*s2/2.0) / a2
    S23 = (c2*S13 + c3*S22) / (a2 + a3)
    S33 = (c3*S23 + s3*s3/2.0) / a3
    return np.array([[S11, S12, S13], [S12, S22, S23], [S13, S23, S33]])

def A_mat(a1, a2, a3, c2, c3):
    return np.array([[-a1, 0.0, 0.0], [c2, -a2, 0.0], [0.0, c3, -a3]])

# ------------------------------------------------------------- family
def cov_Y0_Wd(a1, a2, a3, c2, c3, s1, s2, s3, d):
    """Closed Cov(Y_0, W_d) = (S M^T)_{13} = S11 M31 + S12 M32 + S13 M33."""
    S = stationary3(a1, a2, a3, c2, c3, s1, s2, s3)
    M = expA3(a1, a2, a3, c2, c3, d)
    return S[0,0]*M[2,0] + S[0,1]*M[2,1] + S[0,2]*M[2,2]

def rho_sq_closed(a1, a2, a3, c2, c3, s1, s2, s3, d):
    S = stationary3(a1, a2, a3, c2, c3, s1, s2, s3)
    C = cov_Y0_Wd(a1, a2, a3, c2, c3, s1, s2, s3, d)
    return C*C / (S[0,0]*S[2,2])

def mi_closed3(a1, a2, a3, c2, c3, s1, s2, s3, d):
    r2 = rho_sq_closed(a1, a2, a3, c2, c3, s1, s2, s3, d)
    if r2 >= 1.0:
        return float('inf')
    return 0.5 * math.log(1.0 / (1.0 - r2))

def mi_numeric3(a1, a2, a3, c2, c3, s1, s2, s3, d):
    """6x6 joint covariance, M from expm3 (independent), G by quadrature
    of closed expA3 (v1 covers expA3 separately)."""
    A = A_mat(a1, a2, a3, c2, c3)
    S = stationary3(a1, a2, a3, c2, c3, s1, s2, s3)
    M = expm3(A, d)
    Q = np.diag([s1*s1, s2*s2, s3*s3])
    amax = max(a1, a2, a3)
    npts = max(4000, int(400.0 * amax * d))
    ts = np.linspace(0.0, d, npts)
    dtq = d / (npts - 1)
    G = np.zeros((3, 3))
    for t in ts:
        E = expA3(a1, a2, a3, c2, c3, float(t))
        G += E @ Q @ E.T
    G *= dtq
    Vp = M @ S @ M.T + G
    C = S @ M.T
    Sig = np.zeros((6, 6))
    Sig[:3, :3] = S
    Sig[3:, 3:] = Vp
    Sig[:3, 3:] = C
    Sig[3:, :3] = C.T
    return Sig

def mi_from_6x6(Sig, i0, j1):
    """I(X_i(0); X_j(d)) for jointly Gaussian 6x6. i0 in 0..2, j1 in 3..5."""
    v = Sig[j1, j1] - Sig[j1, i0]**2 / Sig[i0, i0]
    return 0.5 * math.log(Sig[j1, j1] / v)

# ---------------------------------------------- vectorized kernel machinery
def K_vec(u, v, ts):
    """Vectorized K(u,v,t) = int_0^t e^{-v(t-s)} e^{-u s} ds."""
    ts = np.asarray(ts, float)
    if abs(u - v) < 1e-9:
        return ts * np.exp(-u * ts)
    return (np.exp(-u*ts) - np.exp(-v*ts)) / (v - u)

def E_rows_vec(a1, a2, a3, c2, c3, ts):
    """Rows of exp(A t) for all t, vectorized (same formulas as expA3)."""
    ts = np.asarray(ts, float)
    r1 = np.stack([np.exp(-a1*ts), np.zeros_like(ts), np.zeros_like(ts)], axis=1)
    r2 = np.stack([c2*K_vec(a1,a2,ts), np.exp(-a2*ts), np.zeros_like(ts)], axis=1)
    if abs(a1-a2) < 1e-9 and abs(a2-a3) < 1e-9:
        k31 = 0.5*ts*ts*np.exp(-a1*ts)
    elif abs(a1-a2) < 1e-9:
        u, v = a1, a3
        k31 = (ts*np.exp(-u*ts)*(v-u) - (np.exp(-u*ts)-np.exp(-v*ts))) / (v-u)**2
    else:
        k31 = (K_vec(a1,a3,ts) - K_vec(a2,a3,ts)) / (a2 - a1)
    r3 = np.stack([c2*c3*k31, c3*K_vec(a2,a3,ts), np.exp(-a3*ts)], axis=1)
    return r1, r2, r3

def G_quad(a1, a2, a3, c2, c3, s1, s2, s3, d, dt_max=0.004):
    """G(d) = int_0^d E(t) Q E(t)^T dt by fine VECTORIZED quadrature.
    Consumed by v2 (exact-transition sampling) and v4 (S integral)."""
    amax = max(a1, a2, a3)
    npts = max(64, int(math.ceil(d * amax / dt_max)) + 1)
    ts = np.linspace(0.0, d, npts)
    r1, r2, r3 = E_rows_vec(a1, a2, a3, c2, c3, ts)
    E = np.stack([r1, r2, r3], axis=1)              # (n,3,3)
    EQE = E @ np.diag([s1*s1, s2*s2, s3*s3]) @ np.transpose(E, (0, 2, 1))
    dtq = d / (npts - 1)
    trap = np.trapezoid  # numpy >= 2.0 removed trapz; trapezoid is the successor
    return trap(EQE, dx=dtq, axis=0)

def S_quad(a1, a2, a3, c2, c3, s1, s2, s3, dt_max=0.004):
    """S = int_0^inf E Q E^T dt by quadrature (guard: v3 Lyapunov + v2 MC)."""
    return G_quad(a1, a2, a3, c2, c3, s1, s2, s3, 40.0/min(a1, a2, a3), dt_max)

# ------------------------------------------------------------- corners
def mi_level_kappa(rho2_0, level):
    """MI(d) = level * MI(0)  <=>  rho^2 = 1 - (1 - rho2_0)**level.
    (Correct convention, matching probe 5's Lambert-W half-corner
    kappa = 1 - sqrt(1 - rho2_0); a previous draft used 2*level in the
    exponent -- that computes the DIFFERENT 'return-to-rho0' corner.
    Caught by hand-checking the 2-node equal-rate root: (1+2x)e^{-x}=1
    has root x=1.2564 (return) vs x=1.8878 (half-MI, probe 5).)"""
    return 1.0 - (1.0 - rho2_0) ** level

def corner_from_rho(rho2_fn, rho2_0, level):
    """Delta where MI falls to `level` x MI(0), i.e. rho^2 = mi_level_kappa.
    rho may rise first (staged kernels); find last grid point above, bisect."""
    kappa = mi_level_kappa(rho2_0, level)
    def g(d):
        return rho2_fn(d) - kappa
    dmax = 80.0
    ds = np.geomspace(1e-4, dmax, 300)
    last_above = None
    prev = None
    for d in ds:
        if g(float(d)) > 0:
            last_above = float(d)
        elif last_above is not None:
            prev = float(d)
            break
    if last_above is None or prev is None:
        return float('nan')
    lo, hi = last_above, prev
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if g(mid) > 0:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)

def corner3(a1, a2, a3, c2, c3, s1, s2, s3, level=0.5):
    S = stationary3(a1, a2, a3, c2, c3, s1, s2, s3)
    r0sq = S[0,2]**2 / (S[0,0]*S[2,2])
    fn = lambda d: rho_sq_closed(a1, a2, a3, c2, c3, s1, s2, s3, d)
    return corner_from_rho(fn, r0sq, level)

def corner2_standalone(a1, a2, c, level=0.5):
    """2-node cascade (Y->Z) with rates (a1,a2): root-find on the VERIFIED
    closed rho(d) from family-check C_cross."""
    s1 = s2 = 1.0
    S11 = s1*s1/(2*a1); S12 = fam.C_cross(a1, a2, c, s1, 1e-12)
    # rho(0): limit d->0: C_cross(0) = S12_stat
    S12stat = c * s1*s1 / (2*a1*(a1+a2))
    S22 = (c*S12stat + s2*s2/2.0) / a2
    r0 = S12stat / math.sqrt(S11*S22)
    r2_0 = r0*r0
    fn = lambda d: (fam.C_cross(a1, a2, c, s1, d)**2) / (S11*S22)
    return corner_from_rho(fn, r2_0, level)

# ------------------------------------------------------------- checks
def run_checks():
    ok = True
    # v1: expA3 vs expm3 across rates (incl. resonances) x d
    rate_cells = [(1,1,1),(1,1,2),(1,2,1),(1,2,2),(1,2,3),(1,3,2),(1,2,4),
                  (1,4,2),(0.5,1,2),(2,1,0.5),(0.5,0.5,2),(1,1,3)]
    worst = 0.0
    for (a1,a2,a3) in rate_cells:
        for c2,c3 in [(1,1),(0.5,2)]:
            A = A_mat(a1,a2,a3,c2,c3)
            for d in [0.05, 0.5, 2.0, 8.0]:
                E1 = expA3(a1,a2,a3,c2,c3,d)
                E2 = expm3(A, d)
                err = float(np.max(np.abs(E1-E2)) / max(1e-12, np.max(np.abs(E2))))
                worst = max(worst, err)
    print(f"v1 expA3 vs expm3: worst rel err {worst:.3e}")
    ok &= worst < 1e-9

    # v3: Lyapunov residual, same cells
    worstL = 0.0
    for (a1,a2,a3) in rate_cells:
        for c2,c3,s1,s2,s3 in [(1,1,1,1,1),(0.5,1,1,2,0.5)]:
            A = A_mat(a1,a2,a3,c2,c3)
            S = stationary3(a1,a2,a3,c2,c3,s1,s2,s3)
            Q = np.diag([s1*s1,s2*s2,s3*s3])
            R = A@S + S@A.T + Q
            scale = max(float(np.max(np.abs(S))), 1e-9)
            worstL = max(worstL, float(np.max(np.abs(R)))/scale)
    print(f"v3 Lyapunov residual (relative): worst {worstL:.3e}")
    ok &= worstL < 1e-10

    # v4: S by direct quadrature integral (vectorized kernels -- catches
    # transcription typos between the two spellings of the same formulas;
    # the real guards for S are v3 Lyapunov and v2 sampling).
    worstQ = 0.0
    for (a1,a2,a3,c2,c3,s1,s2,s3) in [(1,2,4,1,1,1,1,1),(1,2,1,1,2,1,1,1),(2,1,0.5,0.5,2,1,1,1)]:
        Sq = S_quad(a1,a2,a3,c2,c3,s1,s2,s3)
        S = stationary3(a1,a2,a3,c2,c3,s1,s2,s3)
        err = float(np.max(np.abs(Sq-S))/float(np.max(np.abs(S))))
        worstQ = max(worstQ, err)
    print(f"v4 S quadrature-integral vs closed: worst rel err {worstQ:.3e}")
    ok &= worstQ < 1e-3

    # v2: EXACT-transition Monte Carlo (OU => X' = E(dt)X + N(0,G(dt)) is
    # the exact law at ANY dt; residual error = G quadrature only. This
    # samples the SDE dynamics, an inference path disjoint from all algebra.)
    for (a1,a2,a3,c2,c3,s1,s2,s3) in [(1,2,4,1,1,1,1,1),(0.5,1,4,0.5,2,1,1,1)]:
        rng = np.random.default_rng(7)
        dt, N, nsteps, nburn = 0.1, 200, 30000, 2000
        E_dt = expA3(a1,a2,a3,c2,c3,dt)
        L = np.linalg.cholesky(G_quad(a1,a2,a3,c2,c3,s1,s2,s3,dt) + 1e-14*np.eye(3))
        X = np.zeros((N,3))
        acc = np.zeros((3,3))
        for k in range(nsteps + nburn):
            X = X @ E_dt.T + rng.standard_normal((N,3)) @ L.T
            if k >= nburn:
                acc += X.T @ X
        Smc = acc / (nsteps * N)      # exact-zero-mean estimator
        Sth = stationary3(a1,a2,a3,c2,c3,s1,s2,s3)
        relerr = np.abs(Smc-Sth)/np.abs(Sth)
        print(f"v2 exact-transition MC (a={a1},{a2},{a3} c={c2},{c3}, "
              f"n={nsteps*N} samples): max rel err {relerr.max():.3e}")
        # Power arithmetic: effective independent samples ~ 3M/eigenmode decay
        # (~1.2 modes) => SEM/S ~ 6.4e-4 => threshold 0.05 ~= 4 SEM per
        # dimension even for the small entries (p_fail ~ 1e-4).
        ok &= relerr.max() < 0.05

    # v5: 6x6 MI numerics vs closed family
    worst5 = 0.0
    cells5 = []
    for (a1,a2,a3) in [(1,1,1),(1,1,2),(1,2,1),(1,2,2),(1,2,4),(1,4,2),(1,2,3),(0.5,1,2)]:
        for c in [0.5, 1.0, 2.0]:
            for d in [0.05, 0.3, 1.0, 3.0]:
                mn = mi_from_6x6(mi_numeric3(a1,a2,a3,c,c,1,1,1,d), 0, 5)
                mc = mi_closed3(a1,a2,a3,c,c,1,1,1,d)
                diff = mn-mc
                worst5 = max(worst5, abs(diff))
                cells5.append(dict(a1=a1,a2=a2,a3=a3,c=c,d=d,mi_num=mn,mi_closed=mc,diff=diff))
    # convention guard: half-MI corner of the 2-node equal-rate pair MUST be
    # probe 5's Lambert-W value 1.8878/a (independent-construction check).
    ch = corner2_standalone(1.0,1.0,1.0,0.5)
    assert abs(ch - 1.88774) < 2e-3, f"half-corner convention drift: {ch}"
    print(f"v8 convention guard: 2-node (1,1) half-corner {ch:.4f} "
          f"(probe-5 Lambert-W: 1.8878) OK")
    # one asymmetric-coupling cell to break symmetry assumptions
    for d in [0.05, 1.0, 3.0]:
        mn = mi_from_6x6(mi_numeric3(1,2,4,1,3,1,1,1,d), 0, 5)
        mc = mi_closed3(1,2,4,1,3,1,1,1,d)
        worst5 = max(worst5, abs(mn-mc))
        cells5.append(dict(a1=1,a2=2,a3=4,c2=1,c3=3,d=d,mi_num=mn,mi_closed=mc,diff=mn-mc))
    print(f"v5 6x6 MI vs closed family: worst |diff| {worst5:.3e} nats over {len(cells5)} cells")
    ok &= worst5 < 1e-4

    # v6: c3->0 reduction -- I(Y0; Z_d) from 3-node machinery vs verified 2-node family
    worst6 = 0.0
    for (a1,a2,c) in [(1,2,1),(1,1,1),(0.5,2,0.5),(1,2,2)]:
        for d in [0.05, 1.0]:
            # 3-node machinery with W decoupled (c3=0): read I(Y0; Z_d)
            Sig = mi_numeric3(a1,a2,1.0,c,0.0,1,1,1,d)
            mn = mi_from_6x6(Sig, 0, 4)
            # verified 2-node closed family (s1=s2=1); S11 MUST scale with a1
            S11 = 1.0/(2.0*a1)
            S22 = (c*fam.C_cross(a1,a2,c,1.0,1e-12)+0.5)/a2
            rho2 = fam.C_cross(a1,a2,c,1.0,d)**2/(S11*S22)
            mc = 0.5*math.log(1.0/(1.0-rho2))
            assert abs(mc - fam.mi_closed(a1,a2,c,1.0,1.0,d)) < 1e-10
            worst6 = max(worst6, abs(mn-mc))
    print(f"v6 c3->0 two-node reduction: worst |diff| {worst6:.3e} nats")
    ok &= worst6 < 1e-4

    # small-d kernel invariant: e31 ~ c2 c3 d^2/2 as d->0, ALL branches.
    # Residual is O(d^3) => relative deviation ~ O(d); verifying the LEADING
    # ORDER means checking the residual SCALES by ~10x when d drops 10x
    # (an absolute epsilon would demand the impossible: no correction term).
    worstK = 0.0
    for (a1,a2,a3,c2,c3) in [(1,2,3,1,1),(1,1,2,1,1),(1,2,1,1,1),(1,1,1,1,1),(2,1,0.5,1.5,0.7)]:
        E1 = expA3(a1,a2,a3,c2,c3,1e-3); E2 = expA3(a1,a2,a3,c2,c3,1e-4)
        a1v = c2*c3*1e-3*1e-3/2.0; a2v = c2*c3*1e-4*1e-4/2.0
        r1 = abs(E1[2,0]-a1v)/a1v; r2 = abs(E2[2,0]-a2v)/a2v
        ratio = r1 / max(r2, 1e-300)
        worstK = max(worstK, r2)
        assert 7.0 < ratio < 13.0, f"scaling violation {ratio} for {(a1,a2,a3,c2,c3)}"
    print(f"v7 e31 small-d kernel invariant: worst rel dev {worstK:.3e} at d=1e-4 "
          f"(O(d) scaling confirmed: all ratios ~10x)")
    ok &= worstK < 1e-3

    return ok, cells5

# ------------------------------------------------------------- main science
def main():
    ok, cells5 = run_checks()
    if not ok:
        print("CHECKS FAILED -- results not trusted")
        Path(__file__).with_name("tic-ou-three-node-results.json").write_text(
            json.dumps(dict(status="CHECKS_FAILED", family_cells=cells5), indent=1))
        raise SystemExit(1)
    print("ALL CHECKS PASSED\n")

    rows = []
    print("== corner table: a1=1, c2=c3=1 (rates 1 -> a2 -> a3) ==")
    print(f"{'a2':>4} {'a3':>4} {'rho0sq':>7} {'Dh':>8} {'Dh*a1':>6} {'Dh*a2':>6} {'Dh*a3':>6} "
          f"{'Dh*min':>7} {'Dh*max':>7} {'Dh*gm':>6} {'R=q/h':>6} {'B1/B2/B3 modes':>22}")
    for a2 in [0.5, 1.0, 2.0, 4.0]:
        for a3 in [0.5, 1.0, 2.0, 4.0]:
            a1, c2, c3, s1, s2, s3 = 1.0, 1.0, 1.0, 1.0, 1.0, 1.0
            S = stationary3(a1,a2,a3,c2,c3,s1,s2,s3)
            r0sq = S[0,2]**2/(S[0,0]*S[2,2])
            Dh = corner3(a1,a2,a3,c2,c3,s1,s2,s3,0.5)
            Dq = corner3(a1,a2,a3,c2,c3,s1,s2,s3,0.25)
            mn, mx, gm = min(a1,a2,a3), max(a1,a2,a3), math.sqrt(a1*a2*a3)
            # mode decomposition of rho13 (distinct rates only)
            modes = None
            if len({a1,a2,a3}) == 3:
                dj = [0.3/a1, 0.8/a1, 1.5/a1]
                Vm = np.array([[math.exp(-a1*d), math.exp(-a2*d), math.exp(-a3*d)] for d in dj])
                rhs = np.array([cov_Y0_Wd(a1,a2,a3,c2,c3,s1,s2,s3,d) for d in dj])
                Avec = np.linalg.solve(Vm, rhs)
                tot = sum(Avec)
                if abs(tot) > 1e-12:
                    modes = [float(Ai/tot) for Ai in Avec]
                    assert abs(sum(modes)-1.0) < 1e-6
            r = dict(a1=a1,a2=a2,a3=a3,c2=c2,c3=c3,rho0_sq=r0sq,
                     delta_half=Dh, delta_quarter=Dq,
                     d_a1=Dh*a1, d_a2=Dh*a2, d_a3=Dh*a3,
                     d_min=Dh*mn, d_max=Dh*mx, d_gm=Dh*gm,
                     R=(Dq/Dh if Dh == Dh and Dh > 0 else None),
                     modes=modes)
            rows.append(r)
            mstr = ("-".join(f"{m:+.2f}" for m in modes)) if modes else "degen"
            print(f"{a2:4.1f} {a3:4.1f} {r0sq:7.4f} {Dh:8.4f} {r['d_a1']:6.3f} {r['d_a2']:6.3f} "
                  f"{r['d_a3']:6.3f} {r['d_min']:7.3f} {r['d_max']:7.3f} {r['d_gm']:6.3f} "
                  f"{r['R']:6.3f} {mstr:>22}")

    # predictor comparison: does corner3 follow corner2 sums/max/slowest?
    print("\n== predictor test: measured corner3 vs candidate laws ==")
    pred_rows = []
    for a2 in [0.5, 1.0, 2.0, 4.0]:
        for a3 in [0.5, 1.0, 2.0, 4.0]:
            a1 = 1.0
            Dh = corner3(a1,a2,a3,1.0,1.0,1,1,1,0.5)
            cYZ = corner2_standalone(a1,a2,1.0)
            cZW = corner2_standalone(a2,a3,1.0)
            cands = dict(c2YZ=cYZ, c2ZW=cZW, sum=cYZ+cZW, mx=max(cYZ,cZW),
                         slow=1.0/a1, gsum=math.sqrt(cYZ*cYZ+cZW*cZW))
            errs = {k: (Dh-v)/Dh for k,v in cands.items()}
            pred_rows.append(dict(a2=a2,a3=a3,Dh=Dh,cYZ=cYZ,cZW=cZW,**errs))
            print(f"(a2={a2:.1f},a3={a3:.1f}) corner3={Dh:7.4f} | cYZ={cYZ:6.3f} cZW={cZW:6.3f} "
                  f"sum={cYZ+cZW:6.3f} max={max(cYZ,cZW):6.3f} | relerr: "
                  + " ".join(f"{k}={v:+.2f}" for k,v in errs.items()))
    print("\nmean |relerr| by predictor:")
    for k in ["c2YZ","c2ZW","sum","mx","slow","gsum"]:
        m = float(np.mean([abs(r[k]) for r in pred_rows]))
        print(f"  {k}: {m:.3f}")

    # saturation sweep: a3 -> inf at fixed (a1,a2)=(1,2): does the third mode matter?
    print("\n== saturation sweep a3 (a1=1, a2=2) ==")
    sweep = []
    for a3 in [0.25, 0.5, 1.0, 2.0, 4.0, 8.0, 16.0, 32.0]:
        Dh = corner3(1.0,2.0,a3,1.0,1.0,1,1,1,0.5)
        S = stationary3(1.0,2.0,a3,1.0,1.0,1,1,1)
        r0sq = S[0,2]**2/(S[0,0]*S[2,2])
        sweep.append(dict(a3=a3, delta_half=Dh, d_a1=Dh*1.0, rho0_sq=r0sq))
        print(f"a3={a3:6.2f}  corner*Dh={Dh:8.4f}  Dh*a1={Dh:8.4f}  rho0sq={r0sq:.5f}")

    # R (multi-scale signature) across 2-node standalones for reference
    print("\n== corner ratio R (quarter/half): 2-node standalone baselines ==")
    r2rows = []
    for (a1,a2) in [(1,1),(1,2),(1,4),(0.5,2),(2,1),(1,0.5)]:
        ch = corner2_standalone(a1,a2,1.0,0.5)
        cq = corner2_standalone(a1,a2,1.0,0.25)
        r2rows.append(dict(a1=a1,a2=a2,R=cq/ch,dh=ch))
        print(f"2-node (a1={a1},a2={a2}): Dh={ch:8.4f}  R={cq/ch:6.3f}")

    out = dict(status="OK", family_cells=cells5, corner_rows=rows,
               predictor_rows=pred_rows, saturation_sweep=sweep,
               two_node_R=r2rows)
    p = Path(__file__).with_name("tic-ou-three-node-results.json")
    p.write_text(json.dumps(out, indent=1))
    print("saved", p)

if __name__ == "__main__":
    main()