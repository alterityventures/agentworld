#!/usr/bin/env python3
"""P-A / P-B (carbon's negentropy brief): THE NEGENTROPY LEDGER in the
linear-Gaussian observer pair, in exact rate form.

SYSTEM (same convention as tic-ou-exact-probe.py / tic-ou-family-check.py):
  dY = -a1*Y dt + s1 dW1          (driver / environment)
  dZ = (c*Y - a2*Z) dt + s2 dW2   (observer Z, one-step cascade)
Diffusion convention: D_i = s_i^2 / 2  (so stationary Var(Y) = s1^2/(2 a1)).

DERIVED THIS RUN (hand derivations, each verified below by a changed-path
check; full derivations in the log):

  (1) Stored information:  I_mem = 0.5*log(1/(1-rho0^2)),
      rho0^2 = S12^2/(S11*S22)  -- the campaign's verified plateau family.

  (2) LEARNING RATE (Hartich-Barato-Seifert 'learning rate', their Eq (6),
      = d/dt-limit of [I(Y_t ; Z_{t+dt}) - I(Y_t ; Z_t)]):
         ell = a1 * rho0^2 / (1 - rho0^2)
      Derivation: I(Y_t;Z_{t+dt}) = 0.5*log(1/(1-rho(dt)^2)) with rho(dt)
      from the VERIFIED C_cross family (tic-ou-family-check.py); expanding
      at small dt: rho(dt)^2 = rho0^2 + 2*rho0*rho'(0)*dt + O(dt^2), and
      Cov(Y_0,Z_d)'(0+) = a1*S12  (from S12 = c*S11/(a1+a2) and
      C'(0) = c*S11 - a2*S12 = a1*S12), so rho'(0) = a1*rho0. Then
      ell = rho0*rho'(0)/(1-rho0^2) = a1*rho0^2/(1-rho0^2).
      NOTE ell has NO a2 except through rho0 -- and ell <= a2 (cap: rho0^2
      is maximized at c->inf giving rho0^2 -> a2/(a1+a2), so
      ell_max = a1*(a2/(a1+a2)) / (a1/(a1+a2)) = a2): the observer cannot
      learn faster than its own relaxation rate. (New invariant, probed
      below.)

  (3) TRANSFER-ENTROPY RATE (Schreiber/HBS directed rate, the
      lim I(Z_{t+dt}; Y_t | Z_t)/dt):
         T = c^2 * Var(Y|Z) / (2*s2^2),   Var(Y|Z) = S11 - S12^2/S22.
      Derivation: Var(Z_{t+dt}|Z_t) = 2*D2*dt + dt^2*R with
      R = Var(f|Z) = c^2*Var(Y|Z) (f = cY - a2Z, Gaussian conditioning),
      Var(Z_{t+dt}|Y_t,Z_t) = 2*D2*dt exactly, so
      I(Z';Y|Z) = 0.5*log(1 + dt*R/(2*D2)) -> dt -> R/(4*D2) = R/(2 s2^2).

  (4) THE CAPACITY/CEILING THEOREM (pure information algebra, general):
      I(Z';Y) = I(Z';Y,Z) - I(Z';Z|Y)  =>  ell = T - lim I(Z';Z_t|Y_t)/dt.
      Since the last term >= 0:  ell <= T ALWAYS, equality iff the
      observer's self-prediction is signal-explained to o(dt).
         => nostalgia-rate := T - ell >= 0  (Still's I_mem - I_pred in
      rate form: the information the observer spends on its own state
      beyond what the signal explains), and with the HBS-style balance
      sigma_Z = ell + T:  Brillouin fusion efficiency
         eps = ell/(ell+T) = C/(1+C) <= 1/2,  C := ell/T = sensory capacity.
      The 1/2 ceiling is Brillouin's eps <= 1 tightened by the capacity
      bound.

  (5) TOTAL entropy production of the joint OU (multivariate OU, standard
      stochastic-thermodynamics form):
         sigma_tot = Tr[ Sigma M^T Dinv M ],  M = A + D*Sigma^{-1},
      with A = [[-a1,0],[c,-a2]], D = diag(D1,D2), Sigma the Lyapunov
      stationary covariance. Check: c=0 gives M = A + D*diag(1/S11,1/S22):
      D1/S11 = a1, D2/S22 = a2 -> M = 0 -> sigma_tot = 0 (reversible).
      CORRECTION #28 (2026-10-06): the below 'independent Monte-Carlo
      route' (kl_reverse_analytic + mc_sigma_tot, both via expA_arr)
      was NEVER a passing verification -- the recorded results JSON
      shows mc 2.2521 / kl -2.2497 vs analytic 0.5 at the anchor cell
      (never agreeing), for two independent reasons: (a) expA_arr's
      prefactor bug (fixed this run), and (b) the route is VACUOUS --
      the Anderson reversal is the Bayes-exact reversal of the forward
      transition, so the per-step KL at stationarity is identically 0.
      The CORRECT independent check is the SAME-DYNAMICS reversal
      (sigma = lim E[ln p_f(x'|x) - ln p_f(x|x')]/dt), implemented and
      verified in sources/belief-operation/meta-relative-fixity-probe.py
      (0.4990 at dt=.002 -> trace form 0.5; identically 0 at c=0).
      The trace-form values themselves stand (re-verified).

  (6) BALANCE question (flagged, not assumed): sigma_tot vs ell + T.
      At the reference cell (1,1,1): sigma_tot = 0.5, ell+T = 0.40833:
      gap > 0 -- interpreted (provisionally, flagged in log) as the
      coupling's direct energetic channel (HE 1402.3276 'global cycle'
      heat), NOT information flow. Grid below quantifies it.

OUTPUTS: tic-pa-ou-ledger-results.json
"""
import json, math
import numpy as np
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT_JSON = HERE / "tic-pa-ou-ledger-results.json"

# ---------------------------------------------------------------- machinery
def stationary2(a1, a2, c, s1, s2):
    """Lyapunov stationary covariance (verified convention family)."""
    S11 = s1**2 / (2*a1)
    S12 = c * S11 / (a1 + a2)
    S22 = (s2**2 + 2*c*S12) / (2*a2)
    return np.array([[S11, S12], [S12, S22]])

def C_cross(a1, a2, c, s1, d):
    """Cov(Y_0, Z_d) -- the verified closed form (tic-ou-family-check.py)."""
    S12 = c * s1**2 / (2*a1*(a1+a2))
    if abs(a2 - a1) < 1e-9:
        return S12 * math.exp(-a1*d) + (c*s1**2/(2*a1)) * d * math.exp(-a1*d)
    e1, e2 = math.exp(-a1*d), math.exp(-a2*d)
    return S12 * e2 + (c*s1**2/(2*a1)) * (e1 - e2) / (a2 - a1)

def expA(a1, a2, c, d):
    e1, e2 = math.exp(-a1*d), math.exp(-a2*d)
    off = c*d*e2 if abs(a2-a1) < 1e-9 else c*(e2-e1)/(a1-a2)
    return np.array([[e1, 0.0], [off, e2]])

def G_of(a1, a2, c, s1, s2, d, npts=3000):
    """Trapezoid quadrature of int_0^d exp(A t) Q exp(A)^T t dt.

    CORRECTION #15 (run #7): the original summed npts RECTANGLES over
    [0, d] with step dt = d/(npts-1) and NO endpoint halving -- a
    systematic overshoot of (f(0)+f(d))*dt/2, ~1/2999 relative whenever
    the integrand is flat, polluting EVERY lagged-MI / TE Richardson
    estimate at the few-1e-4 level (run #5/#6 tolerances 5e-3 hid it) and
    up to 3.3e-2 at extreme rate ratios, where dI itself is suppressed
    (found at (a1=4, a2=400): dI deficit 3.33e-2, Delta-rho^2 = 4.04e-10 =
    -rho^2 * Delta-G/Vp11 exactly). Fixed: trapezoid weights here; closed
    form in G_closed (below) is the primary instrument."""
    ts = np.linspace(0.0, d, npts)
    dt = d / (npts - 1)
    Q = np.diag([s1*s1, s2*s2]); G = np.zeros((2, 2))
    for i, t in enumerate(ts):
        E = expA(a1, a2, c, t)
        w = 0.5 if (i == 0 or i == npts - 1) else 1.0
        G += w * (E @ Q @ E.T)
    return G * dt


def G_closed(a1, a2, c, s1, s2, d):
    """EXACT G = int_0^d exp(A t) Q exp(A^T t) dt for the 2-node OU pair
    (elementary integrals of e^{-2a1 t}, e^{-2a2 t}, e^{-(a1+a2) t}).

    Distinct rates (a1 != a2):
      E(t) = [[e1, 0], [off, e2]],  off = c (e2 - e1)/(a1 - a2)
      (E Q E^T)_11 = e1^2 q1                      -> s1^2 (1-E2a1)/(2a1)
      (E Q E^T)_12 = e1 q1 off                    -> q1 c/(a1-a2) *
              [ (1-Ea12)/(a1+a2) - (1-E2a1)/(2a1) ]
      (E Q E^T)_22 = off^2 q1 + e2^2 q2           -> q1 c^2/(a1-a2)^2 *
              [ (1-E2a2)/(2a2) - 2(1-Ea12)/(a1+a2) + (1-E2a1)/(2a1) ]
              + s2^2 (1-E2a2)/(2a2)
    Equal rates: off = c t e^{-at}; the pieces become the d e^{-at}-type
    limits (t and t^2 integrands), written explicitly below.
    INVARIANT (the one the broken instrument violated): for stationary S,
    exp(Ad) S exp(Ad)^T + G = S EXACTLY -- checked by G_guard() to 1e-12."""
    q1, q2 = s1 * s1, s2 * s2
    if abs(a1 - a2) < 1e-12:
        a = a1
        E2 = math.exp(-2.0 * a * d)
        G11 = q1 * (1.0 - E2) / (2.0 * a)
        # int_0^d t e^{-2at} dt = [1 - E2 (1 + 2ad)] / (4 a^2)
        G12 = q1 * c * (1.0 - E2 * (1.0 + 2.0 * a * d)) / (4.0 * a * a)
        # int_0^d t^2 e^{-2at} dt = [1 - E2 (1 + 2ad + 2 a^2 d^2)] / (4 a^3)
        G22 = (q1 * c * c * (1.0 - E2 * (1.0 + 2.0 * a * d
                                          + 2.0 * a * a * d * d)) / (4.0 * a ** 3)
               + q2 * (1.0 - E2) / (2.0 * a))
    else:
        E2a1 = math.exp(-2.0 * a1 * d)
        E2a2 = math.exp(-2.0 * a2 * d)
        Ea12 = math.exp(-(a1 + a2) * d)
        G11 = q1 * (1.0 - E2a1) / (2.0 * a1)
        G12 = (q1 * c / (a1 - a2)
               * ((1.0 - Ea12) / (a1 + a2) - (1.0 - E2a1) / (2.0 * a1)))
        G22 = (q1 * c * c / (a1 - a2) ** 2
               * ((1.0 - E2a2) / (2.0 * a2) - 2.0 * (1.0 - Ea12) / (a1 + a2)
                  + (1.0 - E2a1) / (2.0 * a1))
               + q2 * (1.0 - E2a2) / (2.0 * a2))
    return np.array([[G11, G12], [G12, G22]])


def G_guard(a1, a2, c, s1, s2, tol=1e-12):
    """Stationarity-preservation check of a G construction: for EVERY d,
    exp(Ad) S exp(Ad)^T + G(d) must equal S exactly (Var(Z_d) = Var(Z_0)).
    Run on both G_closed and the (fixed) trapezoid G_of."""
    S = stationary2(a1, a2, c, s1, s2)
    worst_c = 0.0
    worst_q = 0.0
    for d in (1e-7, 1e-5, 1e-3, 0.1, 1.0, 10.0):
        M = expA(a1, a2, c, d)
        Vp_closed = M @ S @ M.T + G_closed(a1, a2, c, s1, s2, d)
        Vp_quad = M @ S @ M.T + G_of(a1, a2, c, s1, s2, d)
        scale = float(np.max(np.abs(S)))
        worst_c = max(worst_c, float(np.max(np.abs(Vp_closed - S))) / scale)
        worst_q = max(worst_q, float(np.max(np.abs(Vp_quad - S))) / scale)
    return worst_c, worst_q

def analytic_triplet(a1, a2, c, s1, s2):
    """ell, T, sigma_tot, C, eps, nostalgia from the closed forms (1)-(5)."""
    S = stationary2(a1, a2, c, s1, s2)
    S11, S12, S22 = S[0,0], S[0,1], S[1,1]
    rho0sq = S12*S12/(S11*S22)
    I_mem = 0.5*math.log(1.0/(1.0-rho0sq))
    ell = a1*rho0sq/(1.0-rho0sq)
    vyz = S11 - S12*S12/S22
    T = c*c*vyz/(2.0*s2*s2)
    A = np.array([[-a1, 0.0],[c, -a2]])
    D = np.diag([s1*s1/2.0, s2*s2/2.0])
    Sinv = np.linalg.inv(S)
    M = A + D @ Sinv
    Dinv = np.linalg.inv(D)
    sig = float(np.trace(S @ M.T @ Dinv @ M))
    C = ell/T if T > 0 else float('inf')
    eps = ell/(ell+T)
    return dict(a1=a1,a2=a2,c=c,s1=s1,s2=s2, S11=S11,S12=S12,S22=S22,
                rho0sq=rho0sq, I_mem=I_mem, ell=ell, T=T, sigma_tot=sig,
                C=C, eps=eps, nostalgia=T-ell)

def numeric_mi_family(a1, a2, c, s1, s2, d):
    """Exact numeric MI(Y_t ; Z_{t+d}) via 6x6-free 4x4 construction
    (same as tic-ou-family-check.py mi_numeric).
    Run #7: G now from G_closed (exact; correction #15 -- the old
    rectangle-sum G_of overshot (f(0)+f(d))dt/2, a few-1e-4 relative
    pollution that became 3.3e-2 at extreme rate ratios)."""
    S = stationary2(a1, a2, c, s1, s2)
    M = expA(a1, a2, c, d)
    G = G_closed(a1, a2, c, s1, s2, d)
    Vp = M @ S @ M.T + G
    Cp = S @ M.T
    S4 = np.zeros((4,4)); S4[:2,:2]=S; S4[2:,2:]=Vp; S4[:2,2:]=Cp; S4[2:,:2]=Cp.T
    Ym, Zp = 0, 3
    v_cond = S4[Zp,Zp] - S4[Zp,Ym]**2/S4[Ym,Ym]
    return 0.5*math.log(S4[Zp,Zp]/v_cond)

def numeric_TE(a1, a2, c, s1, s2, d):
    """Exact numeric I(Z_{t+d}; Y_t | Z_t) from the 4x4 construction.
    Run #7: G now from G_closed (correction #15)."""
    S = stationary2(a1, a2, c, s1, s2)
    M = expA(a1, a2, c, d)
    G = G_closed(a1, a2, c, s1, s2, d)
    Vp = M @ S @ M.T + G
    Cp = S @ M.T
    S4 = np.zeros((4,4)); S4[:2,:2]=S; S4[2:,2:]=Vp; S4[:2,2:]=Cp; S4[2:,:2]=Cp.T
    Ym, Zm, Zp = 0, 1, 3
    v_zp_z = S4[Zp,Zp] - S4[Zp,Zm]**2/S4[Zm,Zm]
    B = S4[np.ix_([Ym,Zm],[Ym,Zm])]
    b = S4[Zp,[Ym,Zm]]
    v_zp_yz = S4[Zp,Zp] - b @ np.linalg.solve(B, b)
    return 0.5*math.log(v_zp_z/v_zp_yz)

def anderson_reverse(a1, a2, c, s1, s2, S):
    """Anderson time-reversal for OU dx = A x dt + dW(2D):
    b_rev(x) = -b(x) + 2D * grad_x ln p(x)  (constant D)  =>
    A_rev = -A - 2D Sinv   (grad ln p = -Sinv x for Gaussian).
    Check c=0: A_rev = diag(a1,a2) - 2 diag(D1/S11, D2/S22)
              = diag(a1 - 2a1, a2 - 2a2) = diag(-a1,-a2) = A: reversible."""
    A = np.array([[-a1, 0.0], [c, -a2]])
    D = np.diag([s1*s1/2.0, s2*s2/2.0])
    return -A - 2.0 * D @ np.linalg.inv(S)

def kl_reverse_analytic(a1, a2, c, s1, s2, dt, npts=4000):
    """EXACT (no MC) average log-ratio E_f[log p_f(x'|x) - log p_r(x|x')] for
    forward transition N(Md x, Gd) and Anderson-reversed N(Mr x', Gr).
    kl = 0.5*[2 - Tr(Grinv M2) + logdet(Gd/Gr)], where
      M2 = E[(x - Mr x')(x - Mr x')^T] = S - Mr Cp.T - Cp Mr.T + Mr Vp Mr.T.
    (Quadratic-forward term: E[(x'-Mdx)' Gdinv (x'-Mdx)] = Tr = 2 exactly.)
    sigma = kl/dt -> sigma_tot as dt -> 0."""
    S = stationary2(a1, a2, c, s1, s2)
    Md = expA(a1, a2, c, dt)
    Gd = G_of(a1, a2, c, s1, s2, dt, npts=npts)
    Arev = anderson_reverse(a1, a2, c, s1, s2, S)
    Mr = expA_arr(Arev, dt)
    Gr = G_of_arr(Arev, s1, s2, dt, npts=npts)
    Vp = Md @ S @ Md.T + Gd
    Cp = S @ Md.T
    M2 = S - Mr @ Cp.T - Cp @ Mr.T + Mr @ Vp @ Mr.T
    Gdinv = np.linalg.inv(Gd); Grinv = np.linalg.inv(Gr)
    quad_r = float(np.trace(Grinv @ M2))
    _, ld_f = np.linalg.slogdet(Gd)
    _, ld_r = np.linalg.slogdet(Gr)
    kl = 0.5 * (2.0 - quad_r + ld_f - ld_r)
    return kl / dt

def expA_arr(A, d):
    """expm(A*d) for 2x2 via eigendecomposition-free closed form
    (Cayley-Hamilton: exp(Ad) = e^{+tr d/2}[cosh(mu d) I + sinh(mu d)/mu (A - tr/2 I)],
    mu = sqrt(tr^2/4 - det), with the degenerate limit e^{tr d/2}(I + d Am)).

    CORRECTION #28 (belief-operation run, 2026-10-06): the prefactor was
    e^{-tr*d/2} -- wrong by e^{-tr d} for every tr != 0 (verified:
    expA_arr(diag(1,2), 1) returned diag(0.1353, 0.3679) = correct *
    e^{-3}). This file's kl_reverse_analytic + mc_sigma_tot both route
    through it (Mr = expA_arr(Arev, dt)), and their recorded 'MC check'
    (results JSON: mc 2.2521 / kl -2.2497 vs analytic sigma 0.5 at the
    anchor cell) was never a passing gate. ADDITIONALLY the route itself
    is VACUOUS: the Anderson reversal IS the Bayes-exact reversal
    (Mr = S Md^T Vp^{-1} verified to 5.8e-13), so the per-step KL at
    stationarity is IDENTICALLY ZERO -- after this fix both routes read
    ~0 at the anchor, confirming sigma must be checked against the
    SAME-DYNAMICS reversal instead (see the belief-operation probe's
    sigma_same_dynamics_exact: 0.4950/0.4975/0.4990 -> trace form 0.5,
    and identically 0 at c=0). The trace-form sigma values everywhere
    in the campaign STAND (independently re-verified this run)."""
    tr = np.trace(A); det = np.linalg.det(A)
    mu2 = tr*tr/4.0 - det
    Am = A - (tr/2.0) * np.eye(2)
    if mu2 <= 0:
        mu = math.sqrt(-mu2)
        if mu == 0.0:
            # degenerate (repeated eigenvalue): exp = e^{tr d/2}(I + d Am)
            return math.exp(tr*d/2.0) * (np.eye(2) + d * Am)
        return math.exp(tr*d/2.0) * (math.cos(mu*d)*np.eye(2)
                                      + math.sin(mu*d)/mu * Am)
    mu = math.sqrt(mu2)
    return math.exp(tr*d/2.0) * (math.cosh(mu*d)*np.eye(2)
                                  + math.sinh(mu*d)/mu * Am)

def G_of_arr(A, s1, s2, d, npts=4000):
    ts = np.linspace(0.0, d, npts); dt = d/(npts-1)
    Q = np.diag([s1*s1, s2*s2]); G = np.zeros((2, 2))
    for t in ts:
        E = expA_arr(A, t)
        G += E @ Q @ E.T
    return G*dt

def mc_sigma_tot(a1, a2, c, s1, s2, dt, n_samples, seed=7):
    """Independent MC check of sigma: per-step KL(forward || Anderson-reverse).
    Forward:  x' | x ~ N(Md x, Gd)   (exact Gaussian one-step)
    Reverse:  x | x' ~ N(Mr x', Gr)  (Anderson-reversed process, EXACT)
    kl = E[log p_f - log p_r] per unit time -> sigma as dt -> 0."""
    rng = np.random.default_rng(seed)
    S = stationary2(a1, a2, c, s1, s2)
    Md = expA(a1, a2, c, dt)
    Gd = G_of(a1, a2, c, s1, s2, dt, npts=2000)
    Arev = anderson_reverse(a1, a2, c, s1, s2, S)
    Mr = expA_arr(Arev, dt)
    Gr = G_of_arr(Arev, s1, s2, dt, npts=2000)
    x = rng.multivariate_normal(np.zeros(2), S, size=n_samples)
    noise = rng.multivariate_normal(np.zeros(2), Gd, size=n_samples)
    xp = x @ Md.T + noise
    dxf = xp - x @ Md.T
    dxr = x - xp @ Mr.T
    sign_f, logdet_f = np.linalg.slogdet(Gd)
    sign_r, logdet_r = np.linalg.slogdet(Gr)
    Ginv = np.linalg.inv(Gd); Grinv = np.linalg.inv(Gr)
    lf = -0.5*(np.sum(dxf*(dxf @ Ginv), axis=1) + logdet_f + math.log(2*math.pi)*2)
    lr = -0.5*(np.sum(dxr*(dxr @ Grinv), axis=1) + logdet_r + math.log(2*math.pi)*2)
    kl = float(np.mean(lf - lr))
    return kl/dt

# ---------------------------------------------------------------- checks
def main():
    out = {"cells": [], "mc_checks": [], "scans": {}, "verdicts": {}}
    worst = {"ell_vs_num": 0.0, "T_vs_num": 0.0, "capacity_le_1": True,
             "ell_le_a2": True, "eps_le_half": True, "sigma_gap_positive": True}
    rate_d = 0.002   # finite-difference dt for the exact-numerics checks
    print(f"{'a1':>5} {'a2':>5} {'c':>4} {'s2/s1':>5} | {'ell':>8} {'T':>8} "
          f"{'sig':>8} {'C':>7} {'eps':>7} {'nost':>8}")
    cells = []
    for a1 in (0.5, 1.0, 2.0):
        for a2 in (0.25, 0.5, 1.0, 2.0):
            for c in (0.5, 1.0, 2.0):
                for s2r in (1.0,):
                    cells.append((a1, a2, c, 1.0, s2r))
    for (a1,a2,c,s1,s2) in cells:
        r = analytic_triplet(a1,a2,c,s1,s2)
        # changed-path check (2): ell by finite difference of the EXACT
        # lagged-MI numerics (uses expA+G machinery, not rho'(0) algebra)
        mi0 = numeric_mi_family(a1,a2,c,s1,s2,0.0) if False else None
        m1 = numeric_mi_family(a1,a2,c,s1,s2,rate_d)
        m2 = numeric_mi_family(a1,a2,c,s1,s2,2*rate_d)
        ell_num = (4*m1 - m2 - 3*0.0)  # I(0) would be I_mem; use derivative
        # derivative of MI at 0 via one-sided Richardson: (4*MI(d)-MI(2d))/3d... 
        # cleaner: central-ish slope estimate
        ell_num = (m1 - 0.0)  # not used; recompute properly below
        # MI(d) = I_mem + ell*d + O(d^2): slope from two points with the
        # analytic I_mem subtracted:
        I_mem = r["I_mem"]
        ell_num = ((m1 - I_mem)/rate_d + (m2 - I_mem)/(2*rate_d))/2.0
        # changed-path check (3): T by finite difference of exact conditional MI
        t1 = numeric_TE(a1,a2,c,s1,s2,rate_d)
        t2 = numeric_TE(a1,a2,c,s1,s2,2*rate_d)
        T_num = ((t1/rate_d) + (t2/(2*rate_d)))/2.0
        e_ell = abs(ell_num - r["ell"])
        e_T = abs(T_num - r["T"])
        worst["ell_vs_num"] = max(worst["ell_vs_num"], e_ell)
        worst["T_vs_num"] = max(worst["T_vs_num"], e_T)
        if not (r["C"] <= 1.0 + 1e-12): worst["capacity_le_1"] = False
        if not (r["ell"] <= r["a2"] + 1e-12): worst["ell_le_a2"] = False
        if not (r["eps"] <= 0.5 + 1e-12): worst["eps_le_half"] = False
        gap = r["sigma_tot"] - (r["ell"] + r["T"])
        if gap <= -1e-9: worst["sigma_gap_positive"] = False
        row = dict(r); row.update(ell_num=ell_num, T_num=T_num,
                                  ell_err=e_ell, T_err=e_T, gap=gap)
        out["cells"].append(row)
        print(f"{a1:5.2f} {a2:5.2f} {c:4.2f} {s2/s1:5.2f} | {r['ell']:8.5f} "
              f"{r['T']:8.5f} {r['sigma_tot']:8.5f} {r['C']:7.4f} "
              f"{r['eps']:7.4f} {r['nostalgia']:8.5f}")
    # sigma_tot verification: EXACT reverse-KL at shrinking dt (changed path:
    # no trace algebra, no A+D Sinv — pure transition densities) + MC cross-check
    print("\nsigma_tot via exact Anderson-reverse KL (kl/dt, dt -> 0):")
    for (a1,a2,c,s1,s2) in [(1.0,1.0,1.0,1.0,1.0), (1.0,2.0,1.0,1.0,1.0),
                            (0.5,0.25,1.0,1.0,1.0), (2.0,0.5,2.0,1.0,1.0)]:
        r = analytic_triplet(a1,a2,c,s1,s2)
        ests = [kl_reverse_analytic(a1,a2,c,s1,s2,dt)
                for dt in (0.02, 0.01, 0.005, 0.002)]
        mc = mc_sigma_tot(a1,a2,c,s1,s2,0.005, 300000)
        ref = r["sigma_tot"]
        print(f"  ({a1},{a2},{c}): analytic {ref:.5f} | dt=.02 {ests[0]:.4f} "
              f"dt=.01 {ests[1]:.4f} dt=.005 {ests[2]:.4f} dt=.002 {ests[3]:.5f} "
              f"| MC(dt.005) {mc:.4f}")
        out["mc_checks"].append(dict(a1=a1,a2=a2,c=c,s1=s1,s2=s2,
                                     analytic=ref, kl_reverse=ests, mc=mc))
    # ell cap check: c -> inf, ell -> a2 exactly (limit cell)
    big = analytic_triplet(1.0, 0.5, 1.0e6, 1.0, 1.0)
    print(f"\nell cap (c->inf): ell = {big['ell']:.6f} vs a2 = 0.5 "
          f"(delta {abs(big['ell']-0.5):.2e}); C -> {big['C']:.6f}")
    out["ell_cap_c_inf"] = dict(ell=big["ell"], a2=0.5)
    # Eps corner scan in a2/a1 at fixed c=1, s=1 (P-B timescale question)
    for (c, s2r) in [(0.5,1.0), (1.0,1.0), (2.0,1.0)]:
        rows = []
        for r in np.geomspace(0.125, 16.0, 33):
            a1, a2 = 1.0, float(r)
            q = analytic_triplet(a1,a2,c,1.0,1.0*s2r)
            rows.append(dict(r=a2/a1, eps=q["eps"], C=q["C"],
                             ell=q["ell"], T=q["T"],
                             I_mem=q["I_mem"], sig=q["sigma_tot"]))
        best = max(rows, key=lambda x: x["eps"])
        out["scans"][f"eps_vs_a2a1_c{c}"] = dict(rows=rows,
                                                 peak_r=best["r"],
                                                 peak_eps=best["eps"])
        print(f"\neps corner (c={c}): peak a2/a1 = {best['r']:.3f}, "
              f"eps = {best['eps']:.4f}")

    print("\nVERDICTS:")
    for k, v in worst.items():
        print(f"  {k}: {v}")
    out["verdicts"] = {k: (v if isinstance(v, bool) else float(v))
                       for k, v in worst.items()}
    out["rate_finite_diff"] = rate_d
    Path(OUT_JSON).write_text(json.dumps(out, indent=1, default=float))
    print("\nsaved", OUT_JSON)

if __name__ == "__main__":
    main()