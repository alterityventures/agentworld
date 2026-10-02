#!/usr/bin/env python3
"""P-A/P-B part 2: the ENTROPY PRODUCTION question settled by machine.

Open after run of tic-pa-ou-ledger.py:
  (a) trace formula  sigma = Tr(M S M^T Dinv), M = A + D Sinv  says sigma_joint
      = 0.5 at (1,1,1); the transition-KL route said 2.25. TWO claims, conflict.
  (b) My analytic reverse-KL had kl = 0.5*(2 - quad_r + ld_f - ld_r):
      sign analysis says correct is kl = 0.5*(quad_r - 2 + ld_r - ld_f).
  (c) HBS balance should involve the OBSERVER-SUBSYSTEM entropy production,
      not the joint. For constant-D linear systems the Fokker-Planck current
      J = M x p splits EXACTLY: sigma_joint = int(J_y^2/D1 + J_z^2/D2)/p
      = (MSM^T)_11/D1 + (MSM^T)_22/D2 = sigma_Y + sigma_Z (each >= 0).

THIS PROBE (all exact linear algebra, no sampling):
 1. VALIDATION CASE with a literature-anchored sigma: 2-d OU in a rotating
    harmonic trap: dx = (-k x + omega perp x) dt + sqrt(2 d) dW.
    M = A + D Sinv = pure rotation current; EXACT sigma = 2 omega^2 / k
    (classic result, e.g. readout of rotating-trap entropy production).
    Checks the trace formula AND the Y/Z split AND the c=0 limit.
 2. REVERSED-CHAIN KL, done RIGHT: for the sampled AR(1) chain (spacing dt),
    the exact reversed chain kernel is the BAYES reversal with the prior
    ratio: p_rev(x'|x) = p(x|x') p_ss(x')/p_ss(x). Its 4x4 joint precision
    matrix: QR = [[Vrinv, -Vrinv K], [-K' Vrinv, K' Vrinv K + Sinv]],
    Sigma_rev = QR^-1. KL(fwd joint || rev joint) per step EXACT Gaussian KL.
    Question: does kl_step/dt -> sigma_joint (trace), or overshoot (2.25
    sighting), or undershoot?  THE discretization subtlety, settled.
 3. THE BALANCE SCAN: sigma_Z vs ell + T over the (a1,a2,c) grid.
    HBS jump-bipartite identity candidate: sigma_sensor = ell + T.
    Any residual = the diffusive direct-energy channel (HE 'global cycle').
 4. BRILLOUIN EFFICIENCY in the corrected form: eps = ell/sigma_Z,
    corner scan in a2/a1 (P-B timescale question: does the Brillouin fusion
    have a validity CORNER in the timescale separation?).
 5. ell cap invariant re-check within the ledger: ell <= a2.

Outputs: tic-pb-reversal-results.json
"""
import json, math
import numpy as np
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT_JSON = HERE / "tic-pb-reversal-results.json"

def stationary2(a1, a2, c, s1, s2):
    S11 = s1**2 / (2*a1)
    S12 = c * S11 / (a1 + a2)
    S22 = (s2**2 + 2*c*S12) / (2*a2)
    return np.array([[S11, S12], [S12, S22]])

def sigma_decomp(a1, a2, c, s1, s2):
    """Exact current-split entropy productions (Y, Z, joint) via M = A + D Sinv."""
    S = stationary2(a1, a2, c, s1, s2)
    A = np.array([[-a1, 0.0], [c, -a2]])
    D = np.diag([s1*s1/2.0, s2*s2/2.0])
    M = A + D @ np.linalg.inv(S)
    Q = M @ S @ M.T                      # covariance of current velocity Mx
    dS = Q @ np.linalg.inv(D)           # Q Dinv
    sigY = float(dS[0, 0]); sigZ = float(dS[1, 1])
    return sigY, sigZ, sigY + sigZ

def expA(a1, a2, c, d):
    e1, e2 = math.exp(-a1*d), math.exp(-a2*d)
    off = c*d*e2 if abs(a2-a1) < 1e-9 else c*(e2-e1)/(a1-a2)
    return np.array([[e1, 0.0], [off, e2]])

def G_of(a1, a2, c, s1, s2, d, npts=3000):
    ts = np.linspace(0.0, d, npts); dt = d/(npts-1)
    Q2 = np.diag([s1*s1, s2*s2]); G = np.zeros((2,2))
    for t in ts:
        E = expA(a1, a2, c, t)
        G += E @ Q2 @ E.T
    return G*dt

def _load_ledger():
    """Import the hyphenated ledger probe as a module (its own machinery,
    verified last run)."""
    import importlib.util
    spec = importlib.util.spec_from_file_location(
        "tic_pa_ou_ledger", HERE / "tic-pa-ou-ledger.py")
    assert spec is not None and spec.loader is not None
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m

def kl_step(a1, a2, c, s1, s2, dt):
    """EXACT one-step KL of forward chain vs BAYES-reversed chain.
    fwd joint: [[S, Cp],[Cp', Vp]], Vp = Md S Md' + Gd, Cp = S Md'.
    rev joint from kernel p_rev(x'|x) = p(x|x') p_ss(x')/p_ss(x):
       precision QR = [[Vrinv, -Vrinv K], [-K' Vrinv, K' Vrinv K + Sinv]],
       K = Cp Vp^-1, Vr = S - K Cp' (posterior var), Sinv the prior precision.
    KL(Gaussians, zero means, dim 2): 0.5*(Tr(SrevInv Sfwd) + logdet(Srev) - logdet(Sfwd) - 2).
    Returns kl/dt."""
    S = stationary2(a1, a2, c, s1, s2)
    Md = expA(a1, a2, c, dt)
    Gd = G_of(a1, a2, c, s1, s2, dt)
    Vp = Md @ S @ Md.T + Gd
    Cp = S @ Md.T
    K = Cp @ np.linalg.inv(Vp)
    Vr = S - K @ Cp.T
    Sinv = np.linalg.inv(S); Vrinv = np.linalg.inv(Vr)
    QR = np.zeros((4, 4))
    QR[:2, :2] = Vrinv;      QR[:2, 2:] = -Vrinv @ K
    QR[2:, :2] = -K.T @ Vrinv
    QR[2:, 2:] = K.T @ Vrinv @ K + Sinv
    Srev = np.linalg.inv(QR)
    Sfwd = np.zeros((4, 4))
    Sfwd[:2, :2] = S; Sfwd[2:, 2:] = Vp
    Sfwd[:2, 2:] = Cp; Sfwd[2:, :2] = Cp.T
    Srevinv = np.linalg.inv(Srev)
    tr = float(np.trace(Srevinv @ Sfwd))
    _, ld_f = np.linalg.slogdet(Sfwd)
    _, ld_r = np.linalg.slogdet(Srev)
    kl = 0.5 * (tr + ld_r - ld_f - 2)
    return kl / dt

def kl_step_anderson(a1, a2, c, s1, s2, dt, sign_fixed=True):
    """KL vs the ANDERSON-reversed SDE one-step kernel N(Mr x', Gr),
    Arev = -A + 2 D Sinv  (b_rev = -b - 2 D grad ln p; grad ln p = -Sinv x).
    kl = 0.5*(quad_r - 2 + ld_r - ld_f) with sign_fixed.
    quad_r = Tr(Grinv M2), M2 = Cov(x - Mr x') under the fwd joint."""
    S = stationary2(a1, a2, c, s1, s2)
    A = np.array([[-a1, 0.0], [c, -a2]])
    D = np.diag([s1*s1/2.0, s2*s2/2.0])
    Md = expA(a1, a2, c, dt)
    Gd = G_of(a1, a2, c, s1, s2, dt)
    Arev = -A + 2.0 * D @ np.linalg.inv(S)
    import numpy.linalg as la
    # expm(Arev*dt) for 2x2 by Cayley-Hamilton
    tr = np.trace(Arev); det = la.det(Arev)
    mu2 = tr*tr/4.0 - det
    Am = Arev - (tr/2.0)*np.eye(2)
    if mu2 <= 0:
        mu = math.sqrt(-mu2)
        Mr = math.exp(-tr*dt/2.0)*(math.cos(mu*dt)*np.eye(2) + math.sin(mu*dt)/mu*Am)
    else:
        mu = math.sqrt(mu2)
        Mr = math.exp(-tr*dt/2.0)*(math.cosh(mu*dt)*np.eye(2) + math.sinh(mu*dt)/mu*Am)
    # Gr = int exp(Arev t) (2D) exp(Arev' t) dt, by the same closed form as G_of
    ts = np.linspace(0.0, dt, 2000); h = dt/(len(ts)-1)
    Q2 = 2.0 * D
    Gr = np.zeros((2,2))
    for t in ts:
        # expm(Arev*t) reusing the closed form via a tiny helper
        if mu2 <= 0:
            E = math.exp(-tr*t/2.0)*(math.cos(mu*t)*np.eye(2) + math.sin(mu*t)/mu*Am)
        else:
            E = math.exp(-tr*t/2.0)*(math.cosh(mu*t)*np.eye(2) + math.sinh(mu*t)/mu*Am)
        Gr += E @ Q2 @ E.T
    Gr *= h
    Vp = Md @ S @ Md.T + Gd
    Cp = S @ Md.T
    M2 = S - Mr @ Cp.T - Cp @ Mr.T + Mr @ Vp @ Mr.T
    Grinv = np.linalg.inv(Gr)
    quad_r = float(np.trace(Grinv @ M2))
    _, ld_f = np.linalg.slogdet(Gd)
    _, ld_r = np.linalg.slogdet(Gr)
    kl = 0.5 * (quad_r - 2.0 + ld_r - ld_f)
    return kl / dt

def ell_T(a1, a2, c, s1, s2):
    S = stationary2(a1, a2, c, s1, s2)
    rho0sq = S[0,1]**2/(S[0,0]*S[1,1])
    ell = a1*rho0sq/(1.0-rho0sq)
    vyz = S[0,0] - S[0,1]**2/S[1,1]
    T = c*c*vyz/(2.0*s2*s2)
    return ell, T

def rot_trap_sigma(k, omega, d):
    """Rotating trap: A = [[-k, -omega],[omega, -k]], D = d I.
    S = (d/k) I; M = A + D Sinv = A + k I = [[0, -omega],[omega, 0]].
    sigma = Tr(M S M' Dinv) = 2 omega^2 / k (literature value)."""
    return 2.0*omega*omega/k

def main():
    out = {}
    led = _load_ledger()
    print("== 1. VALIDATION: rotating harmonic trap ==")
    rows = []
    for (k, om, d) in [(1.0, 0.5, 0.1), (1.0, 1.0, 0.1), (2.0, 1.0, 0.05),
                       (1.0, 2.0, 0.3), (0.5, 1.0, 0.2)]:
        S = (d/k) * np.eye(2)
        A = np.array([[-k, -om], [om, -k]])
        Dv = d * np.eye(2)
        M = A + Dv @ np.linalg.inv(S)
        Q = M @ S @ M.T
        sig = float(np.trace(Q @ np.linalg.inv(Dv)))
        ref = rot_trap_sigma(k, om, d)
        # split: each coordinate carries half the current magnitude
        sigY, sigZ = float(Q[0,0]/d), float(Q[1,1]/d)
        ok = abs(sig - ref) < 1e-10 and abs(sigY - ref/2) < 1e-10
        print(f"  k={k} om={om} d={d}: trace-sigma {sig:.6f} vs 2w^2/k "
              f"{ref:.6f} | split {sigY:.4f}+{sigZ:.4f} | {'PASS' if ok else 'FAIL'}")
        rows.append(dict(k=k, om=om, d=d, sig=sig, ref=ref, sigY=sigY, sigZ=sigZ, ok=ok))
    out["rotating_trap"] = rows

    print("\n== 2. REVERSED-CHAIN KL rate (dt -> 0) vs trace sigma ==")
    klrows = []
    for (a1, a2, c) in [(1.0, 1.0, 1.0), (1.0, 2.0, 1.0), (0.5, 0.25, 1.0),
                        (2.0, 0.5, 2.0)]:
        s1 = s2 = 1.0
        sigY, sigZ, sigJ = sigma_decomp(a1, a2, c, s1, s2)
        ests = []
        for dt in (0.02, 0.01, 0.005, 0.002, 0.001):
            ests.append(kl_step(a1, a2, c, s1, s2, dt))
        and_est = [kl_step_anderson(a1, a2, c, s1, s2, dt) for dt in (0.01, 0.002)]
        print(f"  ({a1},{a2},{c}): sigma_joint {sigJ:.5f} (Y {sigY:.4f} Z {sigZ:.4f})")
        print(f"    bayes-chain kl/dt: " + " ".join(f"{e:.5f}" for e in ests))
        print(f"    anderson  kl/dt:   " + " ".join(f"{e:.5f}" for e in and_est))
        klrows.append(dict(a1=a1, a2=a2, c=c, sigY=sigY, sigZ=sigZ, sigJ=sigJ,
                           bayes=ests, anderson=and_est))
    out["kl_rates"] = klrows

    print("\n== 3. BALANCE SCAN: sigma_Z vs ell + T ==")
    bal = []
    worst = 0.0
    print(f"{'a1':>5} {'a2':>5} {'c':>4} | {'ell':>8} {'T':>8} {'sZ':>8} "
          f"{'sY':>8} {'sZ-(ell+T)':>11} {'sJ':>8}")
    for a1 in (0.5, 1.0, 2.0):
        for a2 in (0.25, 0.5, 1.0, 2.0):
            for c in (0.5, 1.0, 2.0):
                ell, T = ell_T(a1, a2, c, 1.0, 1.0)
                sigY, sigZ, sigJ = sigma_decomp(a1, a2, c, 1.0, 1.0)
                gap = sigZ - (ell + T)
                worst = max(worst, abs(gap))
                bal.append(dict(a1=a1, a2=a2, c=c, ell=ell, T=T,
                                sigZ=sigZ, sigY=sigY, sigJ=sigJ, gap=gap))
                print(f"{a1:5.2f} {a2:5.2f} {c:4.2f} | {ell:8.5f} {T:8.5f} "
                      f"{sigZ:8.5f} {sigY:8.5f} {gap:11.5f} {sigJ:8.5f}")
    out["balance"] = bal
    print(f"  max |gap| over grid: {worst:.5f}")

    print("\n== 4. BRILLOUIN EFFICIENCY eps = ell/sigma_Z: corner scan in a2/a1 ==")
    epscorner = {}
    for c in (0.5, 1.0, 2.0):
        rows = []
        for r in np.geomspace(0.125, 16.0, 65):
            a1, a2 = 1.0, float(r)
            ell, T = ell_T(a1, a2, c, 1.0, 1.0)
            sigY, sigZ, sigJ = sigma_decomp(a1, a2, c, 1.0, 1.0)
            eps = ell/sigZ if sigZ > 0 else float('nan')
            rows.append(dict(r=a2/a1, ell=ell, T=T, sigZ=sigZ, sigJ=sigJ, eps=eps))
        best = max(rows, key=lambda x: x["eps"])
        # where does eps exceed Brillouin's 1/2, if anywhere?
        over = [q for q in rows if q["eps"] > 0.5 + 1e-12]
        print(f"  c={c}: peak eps {best['eps']:.4f} at a2/a1 = {best['r']:.3f}; "
              f"cells > 1/2: {len(over)}")
        epscorner[f"c{c}"] = dict(rows=rows, peak_r=best["r"], peak_eps=best["eps"],
                                  n_over_half=len(over))
    out["eps_corners"] = epscorner

    print("\n== 5. VERDICTS II: surviving inequalities (36-cell grid) ==")
    v = {"sigmaJ_ge_ell": True, "sigmaJ_ge_nostalgia": True,
         "epsJ_le_1": True, "epsZ_unbounded_seen": False}
    epsJ_max, epsZ_max = 0.0, 0.0
    worstJ_ell, worstJ_nost = 0.0, 0.0
    for a1 in (0.5, 1.0, 2.0):
        for a2 in (0.25, 0.5, 1.0, 2.0):
            for c in (0.5, 1.0, 2.0):
                ell, T = ell_T(a1, a2, c, 1.0, 1.0)
                sigY, sigZ, sigJ = sigma_decomp(a1, a2, c, 1.0, 1.0)
                g1 = sigJ - ell
                g2 = sigJ - (T - ell)
                worstJ_ell = min(worstJ_ell, g1) if g1 < 0 else worstJ_ell
                worstJ_nost = min(worstJ_nost, g2) if g2 < 0 else worstJ_nost
                if g1 < -1e-12: v["sigmaJ_ge_ell"] = False
                if g2 < -1e-12: v["sigmaJ_ge_nostalgia"] = False
                eJ = ell/sigJ; eZ = ell/sigZ
                epsJ_max = max(epsJ_max, eJ); epsZ_max = max(epsZ_max, eZ)
                if eJ > 1 + 1e-12: v["epsJ_le_1"] = False
    print(f"  sigmaJ >= ell        : {v['sigmaJ_ge_ell']}  (min margin {worstJ_ell:.6f})")
    print(f"  sigmaJ >= T - ell    : {v['sigmaJ_ge_nostalgia']}  (min margin {worstJ_nost:.6f})")
    print(f"  eps_J = ell/sigmaJ <= 1: {v['epsJ_le_1']}  (max eps_J {epsJ_max:.4f})")
    print(f"  max eps_Z (observer-only, this grid): {epsZ_max:.4f} "
          f"(HBS bound 1/2 violated: {epsZ_max > 0.5})")
    out["verdicts2"] = dict(v, epsJ_max=epsJ_max, epsZ_max=epsZ_max,
                            margin_ell=worstJ_ell, margin_nost=worstJ_nost)
    # c=0 reversibility: sigma must vanish exactly
    s0 = sigma_decomp(1.0, 1.0, 0.0, 1.0, 1.0)
    print(f"  c=0 reversibility: sigmaJ = {s0[2]:.2e} (expect 0)")
    out["c0_reversible_sigma"] = s0[2]

    # IDENTITY TEST: sigma_Y = ell exactly? (spotted in the balance table)
    max_id = 0.0; max_cell = None
    for a1 in (0.5, 1.0, 2.0):
        for a2 in (0.25, 0.5, 1.0, 2.0):
            for c in (0.5, 1.0, 2.0):
                ell, T = ell_T(a1, a2, c, 1.0, 1.0)
                sigY, sigZ, sigJ = sigma_decomp(a1, a2, c, 1.0, 1.0)
                d = abs(sigY - ell)
                if d > max_id: max_id, max_cell = d, (a1, a2, c)
    # extra asymmetric-rate stress cells for the identity
    for (a1, a2, c) in [(0.25, 3.0, 0.7), (3.0, 0.3, 1.7), (0.3, 3.0, 2.5),
                        (1.5, 0.75, 0.3), (0.7, 1.5, 1.3)]:
        ell, T = ell_T(a1, a2, c, 1.0, 1.0)
        sigY, sigZ, sigJ = sigma_decomp(a1, a2, c, 1.0, 1.0)
        d = abs(sigY - ell)
        if d > max_id: max_id, max_cell = d, (a1, a2, c)
    print(f"  IDENTITY sigma_Y = ell: max|diff| over 41 cells = {max_id:.3e} "
          f"at {max_cell} -> {'EXACT' if max_id < 1e-10 else 'FAILED'}")
    out["identity_sigmaY_eq_ell"] = dict(max_diff=max_id, cell=max_cell,
                                         exact=bool(max_id < 1e-10))
    # where does eps_J approach 1? (top-3 cells)
    ej_cells = []
    for a1 in (0.5, 1.0, 2.0):
        for a2 in (0.25, 0.5, 1.0, 2.0):
            for c in (0.5, 1.0, 2.0):
                ell, T = ell_T(a1, a2, c, 1.0, 1.0)
                sigY, sigZ, sigJ = sigma_decomp(a1, a2, c, 1.0, 1.0)
                ej_cells.append((ell/sigJ, a1, a2, c, sigZ/ell if ell>0 else None))
    ej_cells.sort(reverse=True)
    print("  top eps_J cells (eps_J, a1, a2, c, sigZ/ell):")
    for q in ej_cells[:3]:
        print(f"    {q[0]:.4f} @ (a1={q[1]}, a2={q[2]}, c={q[3]}), sigZ/ell = {q[4]:.4f}")
    out["epsJ_top_cells"] = ej_cells[:5]

    print("\n== 6. RICHARDSON: are the ell/T finite-diff errors truncation? ==")
    for (a1, a2, c) in [(1.0, 1.0, 1.0), (0.5, 1.0, 0.5)]:
        ell, T = ell_T(a1, a2, c, 1.0, 1.0)
        rows = []
        for rate_d in (0.004, 0.002, 0.001):
            m1 = led.numeric_mi_family(a1, a2, c, 1.0, 1.0, rate_d)
            m2 = led.numeric_mi_family(a1, a2, c, 1.0, 1.0, 2*rate_d)
            I_mem = 0.5*math.log(1.0/(1.0 - (stationary2(a1,a2,c,1.0,1.0)[0,1]**2/
                     (stationary2(a1,a2,c,1.0,1.0)[0,0]*stationary2(a1,a2,c,1.0,1.0)[1,1]))))
            ell_n = ((m1 - I_mem)/rate_d + (m2 - I_mem)/(2*rate_d))/2.0
            t1 = led.numeric_TE(a1, a2, c, 1.0, 1.0, rate_d)
            t2 = led.numeric_TE(a1, a2, c, 1.0, 1.0, 2*rate_d)
            T_n = (t1/rate_d + t2/(2*rate_d))/2.0
            rows.append((rate_d, ell_n - ell, T_n - T))
        r2 = [abs(q[1]) for q in rows]; rT = [abs(q[2]) for q in rows]
        print(f"  ({a1},{a2},{c}): ell err {r2[0]:.2e} {r2[1]:.2e} {r2[2]:.2e} "
              f"(halving ratios {r2[0]/max(r2[1],1e-18):.2f} {r2[1]/max(r2[2],1e-18):.2f}) | "
              f"T err {rT[0]:.2e} {rT[1]:.2e} {rT[2]:.2e} "
              f"({rT[0]/max(rT[1],1e-18):.2f} {rT[1]/max(rT[2],1e-18):.2f})")
        out.setdefault("richardson", []).append(
            dict(cell=[a1,a2,c], ell_errs=r2, T_errs=rT))

    print("\n== 7. STILL BILL through the campaign family: nostalgia(Delta) ==")
    # nostalgia(Delta) = I_mem - I_pred(Delta), I_pred(Delta) = I(Z_t; Y_{t+D})
    #   = 0.5 log(1/(1-rho(D)^2)) with rho(D) from the VERIFIED C_cross family.
    # Still (rate translation): dissipation of a Delta-step protocol >= nostalgia(Delta).
    # Report: the bill at the TIC corner (Delta = Delta_half from probe 5's
    # Lambert-W constant 1.8878/a for the equal-rate cell) and at driver scale.
    nost = []
    for (a1, a2, c) in [(1.0, 1.0, 1.0), (1.0, 2.0, 1.0), (0.5, 1.0, 1.0)]:
        S = stationary2(a1, a2, c, 1.0, 1.0)
        rho0sq = S[0,1]**2/(S[0,0]*S[1,1])
        I_mem = 0.5*math.log(1.0/(1.0-rho0sq))
        rows = []
        for D in (0.05, 0.2, 0.5, 1.0, 2.0, 5.0):
            Cx = led.C_cross(a1, a2, c, 1.0, D)
            rhoD = Cx/math.sqrt(S[0,0]*S[1,1])
            I_pred = 0.5*math.log(1.0/(1.0-rhoD*rhoD)) if rhoD < 1 else float('inf')
            rows.append(dict(D=D, rho=Cx, I_pred=I_pred,
                             nostalgia=max(I_mem - I_pred, 0.0)))
        nost.append(dict(cell=[a1,a2,c], I_mem=I_mem, rows=rows))
        print(f"  ({a1},{a2},{c}): I_mem = {I_mem:.4f}; nostalgia at D = "
              + " ".join(f"{q['D']:g}:{q['nostalgia']:.4f}" for q in rows))
        # corner bill: equal-rate cells use Lambert-W corner 1.8878/a1
        if a1 == a2:
            Dh = 1.8878/a1
            Cx = led.C_cross(a1, a2, c, 1.0, Dh)
            rhoD = Cx/math.sqrt(S[0,0]*S[1,1])
            I_pred = 0.5*math.log(1.0/(1.0-rhoD*rhoD))
            print(f"    at TIC corner D = 1.8878/a1 = {Dh:.4f}: "
                  f"nostalgia = {max(I_mem - I_pred, 0.0):.4f}")
    out["still_bill"] = nost

    Path(OUT_JSON).write_text(json.dumps(out, indent=1, default=float))
    print("\nsaved", OUT_JSON)

if __name__ == "__main__":
    main()