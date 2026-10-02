#!/usr/bin/env python3
"""P-A/P-B part 3: settle sigma_dot by INDEPENDENT routes + P-B corner scan.

OPEN QUESTIONS from part 2:
 (a) trace sigma (Tr(M S M' Dinv), M = A + D Sinv) says 0.5 at (1,1,1) and
     matches the rotating-trap literature value 2 w^2/k EXACTLY (5/5 cells);
     the Anderson-reversed one-step-KL MC said 2.25. Conflict.
 (b) IDENTITY sigma_Y = ell (exact on 41 cells) — now PROVEN by hand:
     sigma_Y = Q11/D1 with Q = M S M'; expanding,
       Q11 = -a1*D1 + D1^2*S22/detS  (uses AS+SA'=-2D entries)
       => sigma_Y = [-a1 + D1*S22/detS] = [D1*S22 - a1*detS]/detS
                  = [D1*S22 - a1*S11*S22 + a1*S12^2]/detS
                  = [S22*(D1 - a1*S11) + a1*S12^2]/detS
                  = a1*S12^2/detS  (since S11 = D1/a1 at OU stationarity)
                  = ell  (ell = a1*rho0^2/(1-rho0^2) = a1*S12^2/detS).
     Uses NOTHING about s1=s2 -> fully general. Re-verified incl. s1 != s2.

ROUTES in this probe (all exact, no sampling):
 1. MIDPOINT-HEAT RATE (Sekimoto; shares NO algebra with the trace formula):
    heat per unit time at NESS: qdot = <f(x) o dx>/dt, f = A x, with the
    Stratonovich midpoint rule for constant D. For the exact one-step chain:
      E[f(x_mid)' dx] with x_mid = (x + x')/2, dx = x' - x:
      = E[dx' A (x + dx/2)] = E[dx' A x] + 0.5 E[dx' A dx]
      E[dx' A x]   = Tr( (Md - I)' ... ) expand: dx = (Md-I)x + xi:
         E[dx'A x] = Tr( A S (Md - I)' )   [zero-mean xi]
      E[dx' A dx]  = Tr( A * E[dx dx'] ),  E[dx dx'] = Vp - Cp - Cp' + S
    PLUS the Ito->Stratonovich correction for linear f with constant D:
      f o dx = f dx + D * div(f) dt = f dx + D*tr(A) dt.
    sigma_heat(dt) = qbar/dt -> sigma_trace as dt -> 0 IF the trace formula
    is right; else the difference is the finding.
 2. EXACT ONE-STEP KL ladders (instrument forensics for the 2.25 sighting):
    KL-A (path pairing): E_f[log p_f(x'|x) - log p_r(x|x')], p_r the
      ANDERSON-reversed process kernel N(Mr x', Gr), Arev = -A - 2D Sinv.
      kl_A = 0.5*[Tr(Grinv M2) - 2 + ld_r - ld_f],
      M2 = E[(x - Mr x')(x - Mr x')'] = S - Mr Cp' - Cp Mr' + Mr Vp Mr'.
    KL-B (chain pairing): E_f[log p_f(x'|x) - log p_r(x'|x)],
      M2' = Vp - Mr Cp' - Cp Mr' + Mr S Mr'.
    Compare both to sigma_trace on trap + cascade. Quantify overshoot.
 3. P-B CORNER SCAN: eps = ell/sigma_J over a2/a1 in [1e-2, 1e3] (log grid,
    121 pts) x c in {0.1, 0.5, 1.0, 2.0}: collapse shape at slow observer,
    limit at fast observer, fit power law at a2/a1 -> 0.
 4. c -> 0 structure: does sigma_Z/ell have an exact c-independent limit?
 5. s1 != s2 identity stress cells for sigma_Y = ell (proof says general).

Outputs: tic-pc-sigma-routes-results.json
"""
import json, math
import numpy as np
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT_JSON = HERE / "tic-pc-sigma-routes-results.json"

def stationary2(a1, a2, c, s1, s2):
    S11 = s1**2 / (2*a1)
    S12 = c * S11 / (a1 + a2)
    S22 = (s2**2 + 2*c*S12) / (2*a2)
    return np.array([[S11, S12], [S12, S22]])

def sigma_trace(a1, a2, c, s1, s2):
    S = stationary2(a1, a2, c, s1, s2)
    A = np.array([[-a1, 0.0], [c, -a2]])
    D = np.diag([s1*s1/2.0, s2*s2/2.0])
    M = A + D @ np.linalg.inv(S)
    Q = M @ S @ M.T
    sigY = float(Q[0, 0]/D[0, 0]); sigZ = float(Q[1, 1]/D[1, 1])
    return sigY, sigZ, sigY + sigZ

def expA(a1, a2, c, d):
    e1, e2 = math.exp(-a1*d), math.exp(-a2*d)
    off = c*d*e2 if abs(a2-a1) < 1e-9 else c*(e2-e1)/(a1-a2)
    return np.array([[e1, 0.0], [off, e2]])

def expm2(A, d):
    """2x2 expm via Cayley-Hamilton (handles unstable/degenerate)."""
    tr = float(np.trace(A)); det = float(np.linalg.det(A))
    mu2 = tr*tr/4.0 - det
    Am = A - (tr/2.0)*np.eye(2)
    if mu2 <= 0:
        mu = math.sqrt(-mu2)
        return math.exp(-tr*d/2.0)*(math.cos(mu*d)*np.eye(2)
                                    + (math.sin(mu*d)/mu if mu > 1e-14 else d)*Am)
    mu = math.sqrt(mu2)
    return math.exp(-tr*d/2.0)*(math.cosh(mu*d)*np.eye(2) + math.sinh(mu*d)/mu*Am)

def G_of_A(A, s1, s2, d, npts=3000):
    ts = np.linspace(0.0, d, npts); h = d/(npts-1)
    Q2 = np.diag([s1*s1, s2*s2]); G = np.zeros((2, 2))
    for t in ts:
        E = expm2(A, t)
        G += E @ Q2 @ E.T
    return G*h

def transition_pieces(a1, a2, c, s1, s2, dt):
    S = stationary2(a1, a2, c, s1, s2)
    Md = expA(a1, a2, c, dt) if abs(a2-a1) < 1e-9 else expm2(
        np.array([[-a1, 0.0], [c, -a2]]), dt)
    A = np.array([[-a1, 0.0], [c, -a2]])
    Md = expm2(A, dt)
    Gd = G_of_A(A, s1, s2, dt)
    Vp = Md @ S @ Md.T + Gd
    Cp = S @ Md.T
    return S, Md, Gd, Vp, Cp

def sigma_heat(a1, a2, c, s1, s2, dt):
    """Exact midpoint-heat rate for the one-step chain (route 1)."""
    S, Md, Gd, Vp, Cp = transition_pieces(a1, a2, c, s1, s2, dt)
    A = np.array([[-a1, 0.0], [c, -a2]])
    D = np.diag([s1*s1/2.0, s2*s2/2.0])
    MdmI = Md - np.eye(2)
    E_dxAx = float(np.trace(A @ S @ MdmI.T))          # E[dx' A x]
    E_dxdx = Vp - Cp - Cp.T + S
    E_dxAdx = float(np.trace(A @ E_dxdx))             # E[dx' A dx]
    # NB: midpooint discretization ALREADY carries the Stratonovich content
    # for constant D (the O(dt) fluctuation term supplies Tr(A D)); an extra
    # +Tr(D A) was double-counting (correction #8). Trap check: heat -> 2w^2/k
    # EXACTLY at finite dt without it.
    qbar = E_dxAx + 0.5*E_dxAdx
    return qbar/dt

def kl_rates(a1, a2, c, s1, s2, dt):
    """Exact KL-A (path pairing) and KL-B (chain pairing) per unit time."""
    S, Md, Gd, Vp, Cp = transition_pieces(a1, a2, c, s1, s2, dt)
    A = np.array([[-a1, 0.0], [c, -a2]])
    D = np.diag([s1*s1/2.0, s2*s2/2.0])
    Arev = -A - 2.0*D @ np.linalg.inv(S)
    Mr = expm2(Arev, dt)
    Gr = G_of_A(Arev, s1, s2, dt)
    M2 = S - Mr @ Cp.T - Cp @ Mr.T + Mr @ Vp @ Mr.T
    M2b = Vp - Mr @ Cp.T - Cp @ Mr.T + Mr @ S @ Mr.T
    Grinv = np.linalg.inv(Gr)
    _, ld_f = np.linalg.slogdet(Gd)
    _, ld_r = np.linalg.slogdet(Gr)
    klA = 0.5*(float(np.trace(Grinv @ M2)) - 2.0 + ld_r - ld_f)/dt
    klB = 0.5*(float(np.trace(Grinv @ M2b)) - 2.0 + ld_r - ld_f)/dt
    return klA, klB

def ell_T(a1, a2, c, s1, s2):
    S = stationary2(a1, a2, c, s1, s2)
    rho0sq = S[0, 1]**2/(S[0, 0]*S[1, 1])
    ell = a1*rho0sq/(1.0 - rho0sq)
    vyz = S[0, 0] - S[0, 1]**2/S[1, 1]
    T = c*c*vyz/(2.0*s2*s2)
    return ell, T

def rot_trap_pieces(k, om, d_val, dt):
    S = (d_val/k)*np.eye(2)
    A = np.array([[-k, -om], [om, -k]])
    D = d_val*np.eye(2)
    Md = expm2(A, dt)
    Gd = G_of_A(A, math.sqrt(2*d_val), math.sqrt(2*d_val), dt)
    Vp = Md @ S @ Md.T + Gd
    Cp = S @ Md.T
    MdmI = Md - np.eye(2)
    E_dxAx = float(np.trace(A @ S @ MdmI.T))
    E_dxdx = Vp - Cp - Cp.T + S
    qbar = E_dxAx + 0.5*float(np.trace(A @ E_dxdx))
    M = A + D @ np.linalg.inv(S)
    sig = float(np.trace(M @ S @ M.T @ np.linalg.inv(D)))
    return qbar/dt, sig

def main():
    out = {}
    print("== 1. MIDPOINT-HEAT RATE vs trace sigma (exact) ==")
    rows = []
    print(f"  {'cell':>18} {'dt':>7} {'heat':>9} {'trace':>9} {'diff':>10}")
    for (a1, a2, c) in [(1.0, 1.0, 1.0), (1.0, 2.0, 1.0), (0.5, 0.25, 1.0),
                        (2.0, 0.5, 2.0)]:
        sigY, sigZ, sigJ = sigma_trace(a1, a2, c, 1.0, 1.0)
        for dt in (0.02, 0.01, 0.005, 0.002, 0.001):
            qdt = sigma_heat(a1, a2, c, 1.0, 1.0, dt)
            rows.append(dict(cell=[a1,a2,c], dt=dt, heat=qdt, trace=sigJ))
            if dt in (0.01, 0.001):
                print(f"  ({a1},{a2},{c}): {dt:7.3f} {qdt:9.5f} {sigJ:9.5f} "
                      f"{qdt-sigJ:10.2e}")
    out["heat_route"] = rows

    print("  rotating trap (validation):")
    trows = []
    for (k, om, d_val) in [(1.0, 1.0, 0.1), (2.0, 1.0, 0.05), (0.5, 1.0, 0.2)]:
        for dt in (0.01, 0.001):
            qdt, sig = rot_trap_pieces(k, om, d_val, dt)
            trows.append(dict(k=k, om=om, d=d_val, dt=dt, heat=qdt, trace=sig))
            if dt == 0.001:
                print(f"    k={k} w={om}: heat {qdt:.6f} vs 2w^2/k {2*om*om/k:.6f} "
                      f"(trace {sig:.6f}) diff {qdt-2*om*om/k:+.2e}")
    out["heat_trap"] = trows

    print("\n== 2. ONE-STEP KL ladders (instrument forensics) ==")
    klout = {}
    for (a1, a2, c) in [(1.0, 1.0, 1.0), (2.0, 0.5, 2.0)]:
        sigY, sigZ, sigJ = sigma_trace(a1, a2, c, 1.0, 1.0)
        la = []; lb = []
        for dt in (0.02, 0.01, 0.005, 0.002, 0.001):
            A_, B_ = kl_rates(a1, a2, c, 1.0, 1.0, dt)
            la.append(A_); lb.append(B_)
        print(f"  ({a1},{a2},{c}) sigma_trace {sigJ:.5f}:")
        print(f"    KL-A/dt: " + " ".join(f"{v:9.5f}" for v in la))
        print(f"    KL-B/dt: " + " ".join(f"{v:9.5f}" for v in lb))
        klout[f"{a1},{a2},{c}"] = dict(sigJ=sigJ, klA=la, klB=lb)
    out["kl_ladders"] = klout

    print("\n== 3. P-B CORNER: eps = ell/sigma_J vs a2/a1 ==")
    corners = {}
    for c in (0.1, 0.5, 1.0, 2.0):
        epss = []
        for ratio in np.geomspace(1e-2, 1e3, 121):
            a1, a2 = 1.0, float(ratio)
            ell, T = ell_T(a1, a2, c, 1.0, 1.0)
            sigY, sigZ, sigJ = sigma_trace(a1, a2, c, 1.0, 1.0)
            epss.append(dict(ratio=float(ratio), ell=ell, sigZ=sigZ,
                             sigJ=sigJ, eps=ell/sigJ if sigJ > 0 else None))
        slow = [q for q in epss if q["ratio"] <= 0.01]
        fast = [q for q in epss if q["ratio"] >= 900]
        peak = max(epss, key=lambda q: q["eps"] or -1)
        # power-law fit at slow end: use last few points before 0.01
        tail = [q for q in epss if q["ratio"] < 0.05]
        import math as _m
        if len(tail) >= 3:
            xs = [_m.log(q["ratio"]) for q in tail]
            ys = [_m.log(q["eps"]) for q in tail if q["eps"] and q["eps"] > 0]
            if len(ys) == len(xs) and len(xs) >= 3:
                n = len(xs); sx = sum(xs)/n; sy = sum(ys)/n
                slope = sum((x-sx)*(y-sy) for x, y in zip(xs, ys))/sum((x-sx)**2 for x in xs)
            else:
                slope = None
        else:
            slope = None
        print(f"  c={c}: eps at a2/a1=0.01: {slow[0]['eps']:.4f}; "
              f"peak eps {peak['eps']:.4f} @ r={peak['ratio']:.2f}; "
              f"eps at r=1e3: {fast[0]['eps']:.4f}; slow-end slope {slope}")
        corners[f"c{c}"] = dict(rows=epss, slow_eps=slow[0]["eps"],
                                fast_eps=fast[0]["eps"], peak=peak,
                                slow_slope=slope)
    out["eps_corners"] = corners

    print("\n== 4. c->0 structure: sigmaZ/ell limit ==")
    csmall = []
    for (a1, a2) in [(1.0, 1.0), (1.0, 2.0), (0.5, 2.0)]:
        vals = []
        for c in (0.3, 0.1, 0.03, 0.01, 0.003, 0.001):
            ell, T = ell_T(a1, a2, c, 1.0, 1.0)
            sigY, sigZ, sigJ = sigma_trace(a1, a2, c, 1.0, 1.0)
            vals.append(dict(c=c, sigZ_over_ell=sigZ/ell,
                             gap_over_ell=(sigZ-ell-T)/ell))
        print(f"  (a1={a1},a2={a2}): sigZ/ell at c=1e-3: {vals[-1]['sigZ_over_ell']:.6f}; "
              f"gap/ell: {vals[-1]['gap_over_ell']:.6f}")
        csmall.append(dict(cell=[a1,a2], vals=vals))
    out["c_small"] = csmall

    print("\n== 5. IDENTITY sigma_Y = ell with s1 != s2 (proof says general) ==")
    ident = []
    worst = 0.0
    for (a1, a2, c, s1, s2) in [(1,1,1,1,2.0), (1,1,1,2.0,1), (0.5,2,1.5,0.3,2.0),
                                (2,0.5,0.5,1.5,0.7), (1,1,1,0.4,1.0)]:
        ell, T = ell_T(a1, a2, c, float(s1), float(s2))
        sigY, sigZ, sigJ = sigma_trace(a1, a2, c, float(s1), float(s2))
        d = abs(sigY - ell); worst = max(worst, d)
        ident.append(dict(cell=[a1,a2,c,s1,s2], sigY=sigY, ell=ell, diff=d))
        print(f"  ({a1},{a2},{c},s1={s1},s2={s2}): sigY {sigY:.8f} ell {ell:.8f} "
              f"diff {d:.2e}")
    print(f"  worst {worst:.2e} -> {'EXACT' if worst < 1e-9 else 'FAILED'}")
    out["identity_s1neq_s2"] = dict(rows=ident, worst=worst,
                                exact=bool(worst < 1e-9))

    print("\n== 6. KL-A interpretation check: 0.5*d/dt[log det Gr/Gd] ==")
    kint = []
    for (a1, a2, c) in [(1.0, 1.0, 1.0), (2.0, 0.5, 2.0)]:
        # KL-A at a reference dt, vs the determinant-derivative candidate
        kA_ref, _ = kl_rates(a1, a2, c, 1.0, 1.0, 0.005)
        s1 = s2 = 1.0
        S = stationary2(a1, a2, c, s1, s2)
        A = np.array([[-a1, 0.0], [c, -a2]])
        D = np.diag([s1*s1/2.0, s2*s2/2.0])
        Arev = -A - 2.0*D @ np.linalg.inv(S)
        h = 1e-4
        def logdet_gap(dt):
            Gd = G_of_A(A, s1, s2, dt)
            Gr = G_of_A(Arev, s1, s2, dt)
            return math.log(np.linalg.det(Gr)/np.linalg.det(Gd))
        deriv = (logdet_gap(h) - logdet_gap(-h))/(2*h)
        print(f"  ({a1},{a2},{c}): KL-A/dt(dt=.005) {kA_ref:.5f} vs "
              f"0.5*d/dt[ldG] {0.5*deriv:.5f}")
        kint.append(dict(cell=[a1,a2,c], klA=kA_ref, candidate=0.5*deriv))
    out["klA_interpretation"] = kint

    print("\n== 7. eps_J closed corner at c->0: eps = a2/(a1+a2), sigZ/ell = a1/a2 ==")
    ec = []
    for (a1, a2) in [(1.0, 1.0), (1.0, 2.0), (0.5, 2.0)]:
        ell, T = ell_T(a1, a2, 1e-3, 1.0, 1.0)
        sigY, sigZ, sigJ = sigma_trace(a1, a2, 1e-3, 1.0, 1.0)
        eps = ell/sigJ
        pred_eps = a2/(a1+a2); pred_ratio = a1/a2
        print(f"  ({a1},{a2}) c=1e-3: eps {eps:.6f} vs {pred_eps:.6f} | "
              f"sigZ/ell {sigZ/ell:.6f} vs {pred_ratio:.6f}")
        ec.append(dict(cell=[a1,a2], eps=eps, eps_pred=pred_eps,
                       ratio=sigZ/ell, ratio_pred=pred_ratio))
    out["eps_c0_corner"] = ec

    Path(OUT_JSON).write_text(json.dumps(out, indent=1, default=float))
    print("\nsaved", OUT_JSON)

if __name__ == "__main__":
    main()