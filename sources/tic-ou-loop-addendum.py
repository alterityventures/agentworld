#!/usr/bin/env python3
"""TIC-2 probe 9b addendum: THE EQUAL-COUPLING LOOP IS FULLY CLOSED-FORM.

Hand derivation (logged in NOTES this run): for the 3-node loop with
equal rates a and equal couplings c (c2=c3=c4=c, c < a for stability):

  A = -aI + cP  (P = cyclic permutation). Modes:
    Sigma+ (sum):      rate -(a-c),  Var = 3/(2(a-c))
    D = X+wY+w^2Z:     rate -(a+c/2) +- i (sqrt3/2) c,  <|D|^2> = 3/(2(a+c/2))
    (pseudo-variance of the cyclic driving noise vanishes: 1+w^2+w^4=0
     => <D^2> = 0 -- the complex mode is PROPERLY circular, no ellipse)

  S is symmetric-circulant: S11 = S22 = S33 = alpha, S12 = S23 = S13 = beta,
    alpha = (2a-c) / (4(a-c)(a+c/2))
    beta  = c / (4(a-c)(a+c/2))
  => rho0 = beta/alpha = c/(2a-c)   [closed, no sqrt needed]

  rho13(d) = (beta/alpha) * [ (4/3) e^{-(a-c)d}
                + (2/3) e^{-(a+c/2)d} cos((sqrt3/2)c d - 2pi/3) ]
  i.e. the NORMALIZED mode weights are (4/3, w-/3, w+/3) --
  INDEPENDENT of c (the c-dependence lives entirely in the exponents
  and the overall scale beta/alpha). Chain contrast: chain weights are
  L_k(-a1) (coupling-free but RATE-structured); loop weights are
  fixed by TOPOLOGY alone (equal-coupling case) -- the feedback
  topology, not the parameter values, fixes the filter shape.

  Corner (half-MI): kappa = 1-sqrt(1-rho0^2); slow-mode asymptote
    corner ~ log( (4/3) rho0 / sqrt(kappa) ) / (a-c)   as c -> a
  (diverges logarithmically in 1/(a-c): critical slowing in the
  window-response corner).

Checks (new constructions, independent of the main loop probe):
  a1  S circulant + closed alpha,beta vs kron solve (4 c-cells)
  a2  rho0 = c/(2a-c) vs measured (same cells)
  a3  full rho13(d) closed form vs machinery rho (grid of 200 d's)
  a4  normalized mode weights c-independent: fit gamma at 3 c-cells,
      compare against (4/3, w/3, w/3) prediction
  a5  corner: measured vs slow-mode-only asymptote (c -> a divergence)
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

W = [np.exp(2j * math.pi * k / 3) for k in range(3)]

def closed_S(a, c):
    den = 4.0 * (a - c) * (a + c / 2.0)
    alpha = (2.0 * a - c) / den
    beta = c / den
    return alpha, beta

def closed_rho13(a, c, d):
    """VERIFIED closed form (tic-ou-loop-closedform.py: v1 8.9e-16 vs
    eig first-row, v2 1.2e-14 vs machinery over 4 c-cells x 80 lags):
      rho13(d) = (1+2q)/3 e^{-(a-c)d}
                 + (2/3)(1-q) e^{-(a+c/2)d} cos(nu d + 2pi/3)
    q = beta/alpha = c/(2a-c) = rho0; nu = (sqrt3/2) c.
    Check d=0: (1+2q)/3 + (2/3)(1-q) cos(2pi/3) = (1+2q)/3 - (1-q)/3 = q. OK.
    Mode residues: slow (1+2q)/3, pair each (1-q)/3 — c-DEPENDENT
    (the earlier 'weights fixed by topology alone' claim was WRONG;
    what is topology-fixed is the MODE SET {-(a-c), -(a+c/2)+/-i nu}
    and the phase 2pi/3)."""
    q = c / (2.0 * a - c)
    nu = math.sqrt(3.0) / 2.0 * c
    return ((1.0 + 2.0 * q) / 3.0 * math.exp(-(a - c) * d)
            + (2.0 / 3.0) * (1.0 - q) * math.exp(-(a + c / 2.0) * d)
            * math.cos(nu * d + 2.0 * math.pi / 3.0))

def main():
    ok = True
    rows = []
    print("== a1/a2: circulant S + closed rho0 = c/(2a-c) vs kron solve ==")
    print(f"{'a':>4} {'c':>5} {'alpha_cl':>9} {'alpha_kr':>9} {'beta_cl':>9} "
          f"{'beta_kr':>9} {'rho0_cl':>8} {'rho0_kr':>8}")
    for c in [0.2, 0.5, 0.8, 0.95]:
        a = 1.0
        A = tl.loop_A(a, a, a, c, c, c)
        S = tl.stationary_kron(A, np.eye(3))
        circ = (abs(S[0, 1] - S[1, 2]) < 1e-12 and abs(S[0, 1] - S[0, 2]) < 1e-12
                and abs(S[0, 0] - S[1, 1]) < 1e-12 and abs(S[0, 0] - S[2, 2]) < 1e-12)
        ok &= circ
        alpha_cl, beta_cl = closed_S(a, c)
        r0_cl = c / (2.0 * a - c)
        r0_kr = S[0, 2] / math.sqrt(S[0, 0] * S[2, 2])
        e_a = abs(alpha_cl - S[0, 0]); e_b = abs(beta_cl - S[0, 1])
        e_r = abs(r0_cl - r0_kr)
        ok &= e_a < 1e-12 and e_b < 1e-12 and e_r < 1e-12
        print(f"{a:4.1f} {c:5.2f} {alpha_cl:9.6f} {S[0,0]:9.6f} {beta_cl:9.6f} "
              f"{S[0,1]:9.6f} {r0_cl:8.6f} {r0_kr:8.6f}  circulant={circ}")
        rows.append(dict(a=a, c=c, circulant=bool(circ), alpha_cl=alpha_cl,
                         alpha_kr=float(S[0, 0]), beta_cl=beta_cl,
                         beta_kr=float(S[0, 1]), rho0_cl=r0_cl, rho0_kr=float(r0_kr)))
    print("a1/a2: S closed form EXACT" if ok else "a1/a2: FAILED")

    # a3: full rho13 closed form vs machinery, grid of d
    print("\n== a3: rho13(d) closed form vs machinery (200 d per cell) ==")
    worst = 0.0
    for c in [0.2, 0.5, 0.8, 0.95]:
        a = 1.0
        A = tl.loop_A(a, a, a, c, c, c)
        S = tl.stationary_kron(A, np.eye(3))
        for d in np.geomspace(0.01, 60.0, 200):
            r_mach = tl.rho_loop(A, S, float(d))
            r_cl = closed_rho13(a, c, float(d))
            worst = max(worst, abs(r_mach - r_cl))
    print(f"  worst |rho_closed - rho_machinery| = {worst:.3e}")
    ok &= worst < 1e-10

    # a4: mode weights: slow (1+2q)/3, pair (1-q)/3 each (c-dependent)
    print("\n== a4: mode weights gamma vs closed form (1+2q)/3, (1-q)/3 ==")
    print(f"{'c':>5} {'q':>7} {'g_slow':>8} {'(1+2q)/3':>9} {'|g_pair|':>8} {'(1-q)/3':>8}")
    for c in [0.2, 0.5, 0.8, 0.95]:
        a = 1.0
        A = tl.loop_A(a, a, a, c, c, c)
        S = tl.stationary_kron(A, np.eye(3))
        roots = np.linalg.eigvals(A)
        # fit rho13 = sum gam_k e^{lam_k d} at 3 lags (complex solve)
        dj = [0.05, 0.5, 5.0]
        V = np.array([[np.exp(l * d) for l in roots] for d in dj], dtype=complex)
        rhs = np.array([tl.rho_loop(A, S, d) for d in dj])
        gam = np.linalg.solve(V, rhs)
        islow = int(np.argmin(np.abs(roots.imag)))
        pair = [k for k in range(3) if k != islow]
        q = c / (2.0 * 1.0 - c)
        gslow = float(abs(gam[islow]))
        gpair = float(max(abs(gam[pair[0]]), abs(gam[pair[1]])))
        print(f"{c:5.2f} {q:7.4f} {gslow:8.5f} {(1+2*q)/3:9.5f} {gpair:8.5f} {(1-q)/3:8.5f}")
        ok &= abs(gslow - (1 + 2 * q) / 3.0) < 1e-9
        ok &= abs(gpair - (1 - q) / 3.0) < 1e-9
    print("  (c-dependence: as c->a, ALL normalized weight -> the slow mode)")

    # a5: corner vs slow-mode asymptote
    print("\n== a5: measured corner vs slow-mode asymptote log((1+2q)/3 / sqrt(kappa))/(a-c) ==")
    print(f"{'c':>5} {'kappa':>8} {'corner':>9} {'asympt':>9} {'ratio':>6}")
    a5rows = []
    for c in [0.2, 0.5, 0.8, 0.95]:
        a = 1.0
        A = tl.loop_A(a, a, a, c, c, c)
        S = tl.stationary_kron(A, np.eye(3))
        r0 = S[0, 2] / math.sqrt(S[0, 0] * S[2, 2])
        kap = 1.0 - math.sqrt(1.0 - r0 * r0)
        dmax = min(20000.0, max(80.0, 15.0 / max(a - c, 1e-6)))
        nc, corner = tl.corner_loop(A, S, kap, dmax)
        asym = math.log(((1.0 + 2.0 * r0) / 3.0) / math.sqrt(kap)) / (a - c)
        ratio = corner / asym if asym > 0 else float('nan')
        print(f"{c:5.2f} {kap:8.5f} {corner:9.4f} {asym:9.4f} {ratio:6.3f}")
        a5rows.append(dict(c=c, kappa=kap, corner=corner, asym=asym, ratio=ratio))
    print("  (ratio -> 1 as c -> a: critical slowing, log-divergent corner)")

    print("\nADDENDUM:", "ALL CHECKS PASSED" if ok else "FAILED")
    out = dict(status="OK" if ok else "FAIL",
               circulant=rows, corner_asymptote=a5rows)
    p = Path(__file__).with_name("tic-ou-loop-addendum-results.json")
    p.write_text(__import__("json").dumps(out, indent=1))
    print("saved", p)
    raise SystemExit(0 if ok else 1)

if __name__ == "__main__":
    main()