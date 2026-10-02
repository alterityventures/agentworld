#!/usr/bin/env python3
"""Thread 1(a): closed-form Delta_half for the equal-rate OU cascade.

Equal-rate closed form of the window-response (derived from the verified
stationary2/C_cross pieces of tic-ou-two-rates.py / tic-ou-family-check.py):
  rho(Delta) = rho0 * (1 + 2x) * e^{-x},   x = a*Delta,
  rho0^2 = t^2/(2t^2 + 4),  t = c/a.

Delta_half solves  rho(Dh)^2 = 1 - sqrt(1 - rho0^2)  (MI falls to half the
plateau P = 0.5*log(1/(1-rho0^2))). Substituting u = 1+2x:
  rho0^2 u^2 e^{1-u} = kappa,  kappa = 1 - sqrt(1-rho0^2)
  -> u e^{-u/2} = zeta,  zeta = sqrt(kappa/(e*rho0^2))
  -> u = -2 W( -zeta/2 ),   Dh = x/a = (u-1)/(2a) = (-W(-zeta/2) - 1/2)/a.
Two real branches (W0 gives u<1, rejected; W_{-1} gives u>1).

This script: (1) implements W0/W_{-1} by Newton; (2) verifies the ANALYTIC
Delta_half against a NUMERIC root-find on the independently-verified
closed-form rho(Delta) (tic-ou-family-check.py C_cross machinery);
(3) quantifies the correction vs the naive log(2)/a; (4) reproduces the
c-drift of the corner (1.916 -> 1.832 for t: 0.05 -> 2 at a=1); (5) solves
the asymmetric case numerically on rho(Delta) and compares with the
two-rates grid measurements.
"""
import math, json
from pathlib import Path

def lambert_w(z, branch=0, tol=1e-14, itmax=300):
    """Real Lambert W. Branch 0: Newton. Branch -1: bisection on [-60,-1]
    (w*e^w - z is strictly decreasing there: goes +|z| -> -1/e - z)."""
    if z == 0:
        return 0.0 if branch == 0 else float('-inf')
    if branch == 0:
        w = math.log1p(z) if abs(z) < 1 else math.log(z)
        for _ in range(itmax):
            ew = math.exp(w)
            f = w*ew - z
            fp = ew*(w+1)
            if fp == 0:
                w += 1e-12
                continue
            dw = f/fp
            w -= dw
            if abs(dw) < tol*(1+abs(w)):
                break
        return w
    # branch -1 (z in [-1/e, 0))
    lo, hi = -60.0, -1.0
    for _ in range(200):
        mid = 0.5*(lo+hi)
        g = mid*math.exp(mid) - z
        if g > 0:
            lo = mid
        else:
            hi = mid
    return 0.5*(lo+hi)

def rho0_sq(t):
    return t*t/(2*t*t+4)

def rho_equal(x, t):
    r0 = math.sqrt(rho0_sq(t))
    return r0*(1+2*x)*math.exp(-x)

def kappa_of(t):
    return 1 - math.sqrt(1-rho0_sq(t))

def Dh_analytic(t, a=1.0):
    rho0sq = rho0_sq(t)
    zeta = math.sqrt(kappa_of(t)/(math.e*rho0sq))
    u = -2*lambert_w(-zeta/2, branch=-1)
    return (u-1)/(2*a), u

def Dh_numeric_rho(t, a=1.0):
    """root-find rho(x)^2 = kappa on x (verify analytic independently)."""
    kappa = kappa_of(t)
    lo, hi = 0.0, 50.0
    # rho is unimodal (rises then falls); ensure hi beyond crossing
    for _ in range(200):
        mid = 0.5*(lo+hi)
        if rho_equal(mid, t)**2 > kappa:
            lo = mid
        else:
            hi = mid
    return 0.5*(lo+hi)/a

if __name__ == "__main__":
    # sanity: Lambert W definitional checks only
    w1 = lambert_w(1.0)
    assert abs(w1*math.exp(w1) - 1.0) < 1e-10
    zm = -0.2
    wm1 = lambert_w(zm, branch=-1)
    assert abs(wm1*math.exp(wm1) - zm) < 1e-10
    print("Lambert W checks pass")

    rows = []
    print("\n== analytic vs numeric Delta_half (c=1) ==")
    print(f"{'a':>5} {'Dh_W':>9} {'Dh_num':>9} {'Dh*log2e':>10}")
    Dh_a1 = 0.0
    for a in [0.5, 1.0, 2.0, 4.0]:
        dW, u = Dh_analytic(1.0, a)
        dN = Dh_numeric_rho(1.0, a)
        rows.append(dict(a=a, t=1.0, Dh_W=dW, Dh_numeric=dN, Dh_times_a=dW*a))
        if abs(a-1) < 1e-9:
            Dh_a1 = dW
        print(f"{a:5.1f} {dW:9.4f} {dN:9.4f} {dW*a:10.4f}")
    print(f"\ncorner constant Delta_half*a = {Dh_a1:.4f}  (numeric corner-check said 1.88)")
    print(f"naive log(2) = {math.log(2):.4f}  -> correction = +{Dh_a1-math.log(2):.4f} "
          f"({Dh_a1/math.log(2):.2f}x)")

    print("\n== c-drift of the corner (a=1) — analytic vs corner-check numerics ==")
    for t in [0.05, 0.2, 1.0, 2.0]:
        dW, _u = Dh_analytic(t, 1.0)
        print(f"t={t:5.2f}  Dh_analytic={dW:.4f}   (corner-check numeric: 1.916/1.914/1.878/1.832)")

    print("\n== asymmetric: numeric Dh on rho(Delta) vs two-rates grid measurements ==")
    import importlib.util
    spec = importlib.util.spec_from_file_location(
        "fam", "/Users/curtisfox/agentworld/sources/tic-ou-family-check.py")
    # cannot import (it runs main) — re-declare the two verified pieces:
    def stationary2(a1, a2, c, s1=1.0, s2=1.0):
        S11 = s1**2/(2*a1); S12 = c*S11/(a1+a2); S22 = (c*S12 + s2**2/2)/a2
        return S11, S12, S22
    def C_cross(a1, a2, c, s1, d):
        S12 = c*s1**2/(2*a1*(a1+a2))
        if abs(a2-a1) < 1e-9:
            return S12*math.exp(-a1*d) + (c*s1**2/(2*a1))*d*math.exp(-a1*d)
        e1, e2 = math.exp(-a1*d), math.exp(-a2*d)
        return S12*e2 + (c*s1**2/(2*a1))*(e1-e2)/(a2-a1)
    def rho_asym(a1, a2, c, d):
        S11, S12, S22 = stationary2(a1, a2, c)
        return C_cross(a1, a2, c, 1.0, d)/math.sqrt(S11*S22)
    measured = {(0.5,0.5):1.850,(1.0,1.0):1.551,(2.0,2.0):0.955}  # placeholders replaced below
    # actual two-rates measured values (from tic-ou-two-rates.py output):
    measured = {(0.5,1.0):2.3033,(0.5,2.0):1.5269,(1.0,0.5):3.0784,
                (1.0,2.0):1.1967,(2.0,0.5):2.6180,(2.0,1.0):1.5514}
    print(f"{'a1':>5} {'a2':>5} {'Dh_predict':>11} {'Dh_measured':>12} {'diff':>9}")
    for (a1,a2),m in measured.items():
        S11,S12,S22 = stationary2(a1,a2,1.0)
        r0 = S12/math.sqrt(S11*S22)
        kap = 1-math.sqrt(1-r0*r0)
        lo, hi = 0.0, 100.0/max(a1,a2)
        for _ in range(200):
            mid = 0.5*(lo+hi)
            if rho_asym(a1,a2,1.0,mid)**2 > kap:
                lo = mid
            else:
                hi = mid
        dhn = 0.5*(lo+hi)
        rows.append(dict(a1=a1,a2=a2,t=1.0,Dh_predict=dhn,Dh_measured=m,diff=dhn-m))
        print(f"{a1:5.1f} {a2:5.1f} {dhn:11.4f} {m:12.4f} {dhn-m:9.2e}")
    Path(__file__).with_name("tic-ou-deltahalf-results.json").write_text(json.dumps(rows, indent=1))
    print("\nsaved deltahalf results")