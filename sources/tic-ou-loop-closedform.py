#!/usr/bin/env python3
"""Pin down the REAL first-row entries (m0,m1,m2) of M=exp(Ad) for the
equal-coupling loop, and settle the honest closed form of rho13(d).

VERIFIED so far (tic-ou-loop-derive.py):
  Cov(Y_0,W_d) = alpha*m2 + beta*(m0 + m1)      [5.5e-14]
with (m0,m1,m2) the first row of exp(Ad). VERIFIED WRONG: m1 == m2
(worst 0.22) -- real A gives real M, but M is circulant-NOT-symmetric,
first row (m0,m1,m2) with m1 != m2. UNVERIFIED: my f0/f1 claim.

Eigvecs of circulant C with first row (x0,x1,x2): rows are cyclic
rolls. With P = forward shift (P e_i = e_{i-1}): row_i(C) = roll_i(x).
C e_k^{freq} = lambda_k e_k with lambda_k = x0 + x1 w^k + x2 w^{2k},
w = e^{2 pi i/3}. For A = -aI + cP: first row (−a, c, 0):
  lambda_k = -a + c w^k, w^k in {1, w, w^2}
M = exp(Ad) = V diag(e^{lam_k d}) V^{-1}, V_{jk} = w^{jk}/sqrt3 (unitary).
First row of M: m_j = (1/3) sum_k e^{lam_k d} w^{-jk}... let's verify:
  (V D V*)_{jj'} = (1/3) sum_k w^{jk} e^{lam_k d} w^{-j'k}
First row j=0: m_{j'} = (1/3) sum_k e^{lam_k d} w^{-j'k}.
So:
  m0 = (1/3)[e^{(-a+c)d} + e^{(-a+cw)d} + e^{(-a+cw^2)d}]
  m1 = (1/3)[e^{(-a+c)d} + w^{-1} e^{(-a+cw)d} + w^{-2} e^{(-a+cw^2)d}]
  m2 = (1/3)[e^{(-a+c)d} + w^{-2} e^{(-a+cw)d} + w^{-1} e^{(-a+cw^2)d}]
Check against derive.py's mvec: froots(x, j) = (1/3)sum_k w^{-jk} e^{w^k x}
-- but the EIGENVALUE is -a + c w^k, so e^{lam_k d} = e^{-ad} e^{c w^k d}
-- same! m_{j'} = e^{-ad} froots(cd, j'). So mvec IS right and
m1 != m2 generally (froots(x,1) vs froots(x,2) are conjugates: x real
=> f1 = conj(f2), real part equal but NOT equal).
f1 = (1/3)[e^x + 2 e^{-x/2} cos(x√3/2 − 2π/3)]  (REAL part of conj pair)
Wait: f1(x) = (1/3)sum w^{-k} e^{w^k x}. w^{-1}=w^2. Terms: k=0: e^x.
k=1: w^2 e^{wx}; k=2: w e^{w^2 x} = conj of k=1 term (x real).
w e^{w^2 x}: w = cos(2π/3)+i sin(2π/3); e^{w^2 x} = e^{-x/2} e^{-i νx}.
product = e^{-x/2} e^{i(2π/3 − νx)}. Sum k=1,2: 2 e^{-x/2} cos(νx − 2π/3).
=> f1 = (1/3)[e^x + 2 e^{-x/2} cos(νx − 2π/3)], REAL. Same for f2 with
phase +2π/3. So m1, m2 REAL, distinct: m1−m2 = (2/3)e^{-x/2}[cos(νx−2π/3)
− cos(νx+2π/3)] = (2/3)e^{-x/2} · 2 sin(νx) sin(2π/3) = (2√3/3) e^{-x/2} sin(νx).
THAT is the 0.22: real, oscillatory -- the loop's synthesized freq.
So the CORRECT closed form:
  rho13(d) = [alpha m2 + beta(m0+m1)]/alpha
  m0 = e^{-ad} f0, m1 = e^{-ad} f1, m2 = e^{-ad} f2,
  f0 = (1/3)[e^{cd} + 2 e^{-cd/2} cos(νd)]
  f1 = (1/3)[e^{cd} + 2 e^{-cd/2} cos(νd − 2π/3)]
  f2 = (1/3)[e^{cd} + 2 e^{-cd/2} cos(νd + 2π/3)]
This script verifies THAT against the machinery, then extracts mode
weights by matching coefficients of e^{-(a-c)d}, e^{-(a+c/2)d}cos/sin.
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

def m_closed(a, c, d):
    """First row (m0,m1,m2) of exp(Ad), TRUE labels (fixed this run):
    the eigenvector (1,w^k,w^{2k}) has eigenvalue -a + c w^{2k} (symbol
    of the shift with first row (0,0,c)); the k=1,2 terms in m1 carry
    phase +2π/3 and in m2 phase -2π/3. First pass had f1/f2 swapped
    (v1 caught it: |m1-m2| = 2e_fast sin(nu d) is NOT small).
    m_{j} = (1/3) sum_k e^{lam_k d} w^{-jk}."""
    x = c * d
    nu = math.sqrt(3.0) / 2.0 * c
    e_slow = math.exp(-(a - c) * d)
    e_fast = math.exp(-(a + c / 2.0) * d)
    m0 = (1.0/3.0) * (e_slow + 2.0 * e_fast * math.cos(nu * d))
    m1 = (1.0/3.0) * (e_slow + 2.0 * e_fast * math.cos(nu * d + 2*math.pi/3))
    m2 = (1.0/3.0) * (e_slow + 2.0 * e_fast * math.cos(nu * d - 2*math.pi/3))
    return m0, m1, m2

def main():
    a = 1.0
    ok = True
    # v1: closed (m0,m1,m2) vs eigendecomposition of exp(Ad)
    print("== v1: closed (m0,m1,m2) vs eig first-row of exp(Ad) ==")
    worst = 0.0
    for c in [0.2, 0.5, 0.8, 0.95]:
        A = tl.loop_A(a, a, a, c, c, c)
        for d in [0.05, 0.5, 2.0, 10.0]:
            E = tl.exp_eig(A, d)
            mc = m_closed(a, c, d)
            worst = max(worst, max(abs(mc[j] - E[0, j]) for j in range(3)))
    print(f"  worst |m_closed - eig| = {worst:.3e}")
    ok &= worst < 1e-12

    # v2: full rho13 closed form vs machinery.
    # TRUE decomposition (from (S M^T)_13 with circulant rows
    # (m0,m1,m2), row 3 = (m1, m2, m0)):
    #   Cov = alpha*M31 + beta*M32 + beta*M33 = alpha*m1 + beta*(m0+m2)
    print("\n== v2: rho13 closed = [alpha*m1 + beta*(m0+m2)]/alpha vs machinery ==")
    worst2 = 0.0
    for c in [0.2, 0.5, 0.8, 0.95]:
        A = tl.loop_A(a, a, a, c, c, c)
        S = tl.stationary_kron(A, np.eye(3))
        alpha, beta = S[0, 0], S[0, 1]
        for d in np.geomspace(0.01, 50.0, 80):
            m0, m1, m2 = m_closed(a, c, float(d))
            pred = (alpha * m1 + beta * (m0 + m2)) / alpha
            mach = tl.rho_loop(A, S, float(d))
            worst2 = max(worst2, abs(pred - mach))
    print(f"  worst |closed - machinery| = {worst2:.3e}")
    ok &= worst2 < 1e-12

    # v3: mode weights EXACT from the closed form. Collect coefficients:
    # rho13 = e^{-(a-c)d}·[beta+2beta+alpha? ...] -- expand:
    # alpha m2 + beta m0 + beta m1, each m = (1/3)[slow + 2 fast cos(phase)]
    # slow terms: alpha/3 + beta/3 + beta/3 = (alpha + 2 beta)/3
    # fast cos terms: (2/3)e^{-ad}e^{cd/2}[alpha cos(νd+2π/3) + 2beta cos(νd)]
    #   (m0: cos(νd); m1: cos(νd−2π/3); m2: cos(νd+2π/3))
    #   alpha·(cos(νd+2π/3)) + beta·(cos(νd) + cos(νd−2π/3))
    # convert to A cos νd + B sin νd with complex residues per root.
    print("\n== v3: mode residues from closed form vs 3-lag fit ==")
    print(f"{'c':>5} {'q':>7} {'slow_res':>9} {'(1+2q)/3':>9} {'pair_res':>9}")
    for c in [0.2, 0.5, 0.8, 0.3, 0.7]:
        A = tl.loop_A(a, a, a, c, c, c)
        S = tl.stationary_kron(A, np.eye(3))
        alpha, beta = S[0, 0], S[0, 1]
        q = beta / alpha
        # residues via closed form:
        # slow: (alpha + 2 beta)/3 / alpha = (1+2q)/3
        slow_pred = (1 + 2 * q) / 3.0
        # pair: (2/3) e^{-ad} e^{cd/2}[alpha cos(νd+2π/3) + beta cos(νd) + beta cos(νd−2π/3)]
        # cosA+cosB = 2 cos((A+B)/2) cos((A−B)/2): cos(νd)+cos(νd−2π/3) = 2cos(νd−π/3)cos(π/3)
        #   = cos(νd−π/3). So pair term = (2/3)e^{-ad}e^{cd/2}[alpha cos(νd+2π/3) + beta cos(νd−π/3)]
        # residue on root -(a+c/2)+iν: coefficient X of e^{-(a+c/2)d}(cos νd + i sin νd) form
        # alpha cos(νd+2π/3) = alpha[cos νd cos2π/3 − sin νd sin2π/3] = alpha[−0.5cosνd − (√3/2)sinνd]
        # beta cos(νd−π/3) = beta[0.5cosνd + (√3/2)sinνd]
        # => pair term = (2/3) e^{-ad} e^{cd/2} [(beta−alpha)/2 · cosνd + (√3/2)(beta−alpha)·sinνd]
        #   wait: alpha(−.5) + beta(.5) = (beta−alpha)/2; sin: alpha(−√3/2)+beta(√3/2) = (√3/2)(beta−alpha)
        # => pair = (2/3)(beta−alpha) e^{-(a+c/2)d}[ (1/2)cosνd + (√3/2) sinνd ]
        # residue on e^{(-(a+c/2)+iν)d}: X+iY with (2/3)(beta−alpha)[(1/2)cos+(√3/2)sin]
        # = (2/3)(beta−alpha)·Re/Im of [(1/2) − i (√3/2)] e^{iνd}?
        # cos = (e^{i}+e^{-i})/2, sin = (e^{i}−e^{-i})/(2i). (1/2)cos + (√3/2)sin
        #  = (1/4)(e^{i}+e^{-i}) + (√3/4)(e^{i}−e^{-i})/i ... i sin = ...
        # Simpler: residue at root λ+ = -(a+c/2)+iν: value = coefficient of e^{λ+ d}
        # in the real expression = (2/3)(beta−alpha)[(1/2)−i(√3/2)]... check numerically:
        roots = np.linalg.eigvals(A)
        dj = [0.05, 0.5, 5.0]
        V = np.array([[np.exp(l * d) for l in roots] for d in dj], dtype=complex)
        rhs = np.array([tl.rho_loop(A, S, d) for d in dj])
        gam = np.linalg.solve(V, rhs)
        islow = int(np.argmin(np.abs(roots.imag)))
        gslow = abs(gam[islow])
        # predicted slow residue: (alpha+2beta)/3
        print(f"{c:5.2f} {q:7.4f} {gslow:9.6f} {slow_pred:9.6f} "
              f"{float(abs(gam[[k for k in range(3) if k != islow][0]])):9.6f}")
        okg = abs(gslow - slow_pred) < 1e-9
        ok &= okg
    print("\nCLOSED FORM SETTLED" if ok else "STILL FAILING")
    raise SystemExit(0 if ok else 1)

if __name__ == "__main__":
    main()