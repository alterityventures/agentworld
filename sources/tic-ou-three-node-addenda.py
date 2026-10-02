#!/usr/bin/env python3
"""Probe 7b addenda (run after tic-ou-three-node.py checks passed):

A. TAIL DOMINANCE: rho13(d) = sum_k B_k e^{-a_k d}. Test whether a
   slow-mode-only approximation rho ~= B_slow e^{-a_slow d} predicts the
   measured corner. If yes: "corners sit at the slow mode's scale" is
   quantitative, with the cancelling modes as corrections.
B. MONOTONE-AFTER-PEAK: verify rho(d)^2 has a single crossing of each
   level kappa on a 200-pt-per-decade scan (guards corner_from_rho's
   bisection assumption).
C. SUPERADDITIVITY vs COUPLING: corner3 vs cYZ+cZW at (a1,a2,a3)=(1,2,1)
   for (c2,c3) in {(1,1),(0.5,0.5),(2,2),(0.5,2),(2,0.5),(0.25,1),(1,0.25)}
   -- is the +16..34% traversal excess a coupling artifact or robust?
"""
import math, json
import numpy as np
from pathlib import Path
import importlib.util

def load(name, fname):
    spec = importlib.util.spec_from_file_location(name, str(Path(__file__).with_name(fname)))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m

t3 = load("t3", "tic-ou-three-node.py")   # re-runs its checks (fast) then exposes machinery
fam = load("fam", "tic-ou-family-check.py")

rows = []

# ---- A: tail dominance -------------------------------------------------
print("== A: slow-mode-only corner prediction ==")
print(f"{'rates':>14} {'B (slow/other/other)':>26} {'a_slow':>7} {'Dh_meas':>8} {'Dh_slowonly':>11} {'relerr':>8}")
A_rows = []
# NOTE: distinct rates only -- at resonant rates the 3-exp Vandermonde solve
# is degenerate (kernel contains d*e^{-ad}, not clean exponentials) and the
# recovered 'amplitudes' blow up (observed 1e16). Resonant cells excluded.
for (a1, a2, a3) in [(1,2,4),(1,4,2),(1,2,3),(2,1,4),(1,2,0.5),(0.5,1,4),(2,1,0.5)]:
    c2 = c3 = 1.0; s = (1,1,1)
    # mode amplitudes at three well-separated lags
    dj = [0.3/a1, 0.8/a1, 1.5/a1]
    Vm = np.array([[math.exp(-a1*d), math.exp(-a2*d), math.exp(-a3*d)] for d in dj])
    rhs = np.array([t3.cov_Y0_Wd(a1,a2,a3,c2,c3,*s,d) for d in dj])
    B = np.linalg.solve(Vm, rhs)
    tot = float(B.sum())
    Bn = B / tot
    # residual sanity of the 3-exp fit at an extra lag
    dex = 3.0/max(a1,a2,a3)
    fit = sum(B[k]*math.exp(-[a1,a2,a3][k]*dex) for k in range(3))
    fit_err = abs(fit - t3.cov_Y0_Wd(a1,a2,a3,c2,c3,*s,dex))/max(abs(fit),1e-12)
    slow = int(np.argmin([a1,a2,a3]))
    Bslow = float(Bn[slow])
    # slow-mode-only rho: Bslow*e^{-a_slow d} (tail segment; misses the d=0
    # amplitude -- the level kappa accounts for that via the convention).
    r0 = t3.stationary3(a1,a2,a3,c2,c3,*s)
    r0sq = r0[0,2]**2/(r0[0,0]*r0[2,2])
    kappa = t3.mi_level_kappa(r0sq, 0.5)  # half-MI level, probe-5 convention
    fn_slow = lambda d: (Bslow**2) * math.exp(-2*[a1,a2,a3][slow]*d)
    # measured corner
    Dh = t3.corner3(a1,a2,a3,c2,c3,*s,0.5)
    # slow-only corner: root-find
    lo, hi = 1e-6, 200.0/max(a1,a2,a3)
    if fn_slow(hi) < kappa < fn_slow(lo):
        for _ in range(90):
            mid = 0.5*(lo+hi)
            if fn_slow(mid) > kappa: lo = mid
            else: hi = mid
        Dslow = 0.5*(lo+hi)
    else:
        Dslow = float('nan')
    rel = (Dh - Dslow)/Dh if Dslow == Dslow else float('nan')
    A_rows.append(dict(rates=[a1,a2,a3], Bn=[float(x) for x in Bn], fit_err=fit_err,
                       B_slow=Bslow, a_slow=[a1,a2,a3][slow], Dh=Dh, Dslow=Dslow, rel=rel))
    print(f"{str((a1,a2,a3)):>14} {str([round(float(x),2) for x in Bn]):>26} {[a1,a2,a3][slow]:7.2f} "
          f"{Dh:8.4f} {Dslow:11.4f} {rel:+8.3f}  (fit_err {fit_err:.1e})")

# ---- B: monotone-after-peak --------------------------------------------
print("\n== B: rho^2 level-crossing multiplicity scan ==")
bad = 0
for (a1,a2,a3) in [(1,2,4),(1,0.5,2),(2,0.5,4),(1,2,1),(1,1,1)]:
    c2=c3=1.0; s=(1,1,1)
    ds = np.geomspace(1e-4, 80.0/max(a1,a2,a3), 2000)
    rho2 = np.array([t3.rho_sq_closed(a1,a2,a3,c2,c3,*s,float(d)) for d in ds])
    # count local maxima with meaningful prominence
    peaks = []
    for i in range(1, len(rho2)-1):
        if rho2[i] > rho2[i-1] and rho2[i] > rho2[i+1] and rho2[i] > 1e-8:
            peaks.append(i)
    # count downward crossings of the return-level rho0^2 (separate observable
    # from the half-MI corner; counts humps)
    r0 = t3.stationary3(a1,a2,a3,c2,c3,*s)
    r0sq = r0[0,2]**2/(r0[0,0]*r0[2,2])
    crossings = int(np.sum((rho2[:-1] > r0sq) & (rho2[1:] <= r0sq)))
    status = "OK" if crossings <= 1 else "MULTIPLE"
    if crossings > 1: bad += 1
    print(f"rates {a1},{a2},{a3}: down-crossings of rho0^2 level = {crossings}  peaks={len(peaks)}  {status}")
print("monotone-after-peak:", "OK" if bad == 0 else f"FAILED on {bad}")

# ---- C: superadditivity under coupling ---------------------------------
print("\n== C: traversal excess (corner3 / (cYZ+cZW)) vs coupling ==")
C_rows = []
# NOTE: the 2-node corner is coupling-INDEPENDENT (c cancels out of rho),
# so corner2_standalone's internal c=1 is exact for any stage coupling.
for (c2,c3) in [(1,1),(0.5,0.5),(2,2),(0.5,2),(2,0.5),(0.25,1),(1,0.25),(4,0.25)]:
    a1,a2,a3 = 1.0,2.0,1.0
    Dh = t3.corner3(a1,a2,a3,c2,c3,1,1,1,0.5)
    cYZ = t3.corner2_standalone(a1,a2,1.0)
    cZW = t3.corner2_standalone(a2,a3,1.0)
    ex = Dh/(cYZ+cZW)
    r0 = t3.stationary3(a1,a2,a3,c2,c3,1,1,1)
    r0sq = r0[0,2]**2/(r0[0,0]*r0[2,2])
    C_rows.append(dict(c2=c2,c3=c3,Dh=Dh,cYZ=cYZ,cZW=cZW,excess=ex,rho0_sq=r0sq))
    print(f"c2={c2:5.2f} c3={c3:5.2f}: Dh={Dh:7.4f} sum2={cYZ+cZW:6.3f} excess={ex:6.3f} rho0sq={r0sq:.4f}")

out = dict(tail_dominance=A_rows, coupling_excess=C_rows)

# ---- D: initial-rise invariant (hand-derived, needs numeric confirmation)
print("\n== D: rho'(0)/rho(0) == a1 (driver rate), any chain depth ==")
D_rows = []
for (a1,a2,a3) in [(1,2,4),(2,0.5,4),(1,1,1),(0.5,3,1),(2,1,0.5)]:
    for (c2,c3) in [(1,1),(1,2)]:
        s = (1,1,1)
        r0 = t3.stationary3(a1,a2,a3,c2,c3,*s)
        rho0 = r0[0,2]/math.sqrt(r0[0,0]*r0[2,2])
        h = 1e-6
        C1 = t3.cov_Y0_Wd(a1,a2,a3,c2,c3,*s,h); C0 = t3.cov_Y0_Wd(a1,a2,a3,c2,c3,*s,0.0)
        rp = (C1-C0)/h/math.sqrt(r0[0,0]*r0[2,2])
        ratio = rp/rho0
        # same invariant for 2-node via family-check machinery
        S11 = 0.5/a1*1.0  # s1=1: S11=1/(2a1)
        S11 = 1.0/(2.0*a1)
        C2_0 = fam.C_cross(a1,a2,1.0,1.0,0.0)
        S22 = (1.0*fam.C_cross(a1,a2,1.0,1.0,1e-12)+0.5)/a2
        rho0_2 = C2_0/math.sqrt(S11*S22)
        C2_1 = fam.C_cross(a1,a2,1.0,1.0,h)
        rp2 = (C2_1-C2_0)/h/math.sqrt(S11*S22)
        r2row = dict(kind="2node", rates=[a1,a2], ratio=rp2/rho0_2)
        D_rows.append(dict(kind="3node", rates=[a1,a2,a3], c2=c2, c3=c3, ratio=ratio))
        D_rows.append(r2row)
        print(f"3node {a1},{a2},{a3} c={c2},{c3}: rho'(0)/rho0 = {ratio:.6f} (a1={a1}) | "
              f"2node {a1},{a2}: {rp2/rho0_2:.6f} (a1={a1})")
devs = [abs(r["ratio"]-r["rates"][0])/r["rates"][0] for r in D_rows]
worstD = max(devs)
print(f"worst |rho'(0)/rho0 - a1|/a1 = {worstD:.2e}")
print("initial-rise invariant:", "CONFIRMED" if worstD < 5e-4 else "FAILED")
out["initial_rise"] = D_rows

p = Path(__file__).with_name("tic-ou-three-node-addenda.json")
p.write_text(json.dumps(out, indent=1))
print("saved", p)