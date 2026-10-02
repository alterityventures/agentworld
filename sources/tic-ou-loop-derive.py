#!/usr/bin/env python3
"""Re-derive the equal-coupling loop rho13(d) FROM THE CIRCULANT S --
machinery-checked this time, not by hand. The addendum's first claimed
closed form failed verification (a3 worst err 0.31), so this script
derives every step symbolically-then-floats, checking each algebraic
move against the kron-solved S and the exp machinery.

Equal-rate, equal-coupling loop: A = -aI + cP, P = cyclic permutation.
S is symmetric-circulant (VERIFIED): S11=S22=S33=alpha, Sij=beta.
rho13(d) = Cov(Y_0,W_d)/alpha = (S M^T)_{13}/alpha where M=exp(Ad).

M = exp(Ad) is ALSO circulant (functions of circulant matrices
commute and are circulant): M_ij = m(delta_{i,j}) for some vector
(m0, m1, m2) -- with m1 = m2 for REAL A (P and P^2 conjugate).
Wait: P is the FORWARD cyclic shift. A = -aI + cP is circulant but
NOT symmetric (P != P^T=P^2). exp(Ad) = e^{-ad} exp(c d P) --
exp of a non-symmetric circulant is still circulant (same eigvecs),
but its entries are NOT symmetric: m1 != m2 in general.

M^T_{13} = M_{31}. For circulant M with first row (m0, m1, m2):
row i = (m0, m1, m2) rolled. Row 3 = (m2, m0, m1). So M_{31} = m2.
=> Cov(Y_0,W_d) = S_{11} M_{31} + S_{12} M_{32} + S_{13} M_{33}
               = alpha*m2 + beta*m1 + beta*m0.

So the CORRECT decomposition needs (m0, m1, m2) of exp(c d P):
P has eigvals {1, w, w^2}: exp(c d P) = f0 I + f1 P + f2 P^2 with
f_j(x) = (1/3) sum_k w_k^{-j} e^{w_k x} -- complex in general, but
f0 real, f1 = conj(f2) for real x. This script:
  (1) solves (m0,m1,m2) from the eigen decomposition numerically,
  (2) verifies Cov = alpha*m2 + beta*(m0+m1) against machinery,
  (3) extracts the CORRECT closed form in terms of (f0,f1,f2),
  (4) re-fits mode weights and compares against the (4/3,1/3,1/3)
      claim (which FAILED a4 -- so the correct structure is what
      the fit says, not the claim).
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

def froots(x, j):
    return sum(W[k] ** (-j) * np.exp(W[k] * x) for k in range(3)) / 3.0

def mvec(a, c, d):
    """(m0, m1, m2) first-row entries of exp(Ad) = e^{-ad}(f0,f1,f2)(cd)."""
    x = c * d
    return (math.exp(-a * d) * froots(x, 0).real,
            math.exp(-a * d) * froots(x, 1).real,
            math.exp(-a * d) * froots(x, 2).real)

def main():
    a = 1.0
    print("== (1)(2) correct decomposition: Cov = alpha*m2 + beta*(m0+m1) ==")
    worst = 0.0
    for c in [0.2, 0.5, 0.8, 0.95]:
        A = tl.loop_A(a, a, a, c, c, c)
        S = tl.stationary_kron(A, np.eye(3))
        alpha, beta = S[0, 0], S[0, 1]
        for d in np.geomspace(0.01, 50.0, 60):
            m0, m1, m2 = mvec(a, c, float(d))
            pred = alpha * m2 + beta * (m0 + m1)
            mach = tl.cov_Y0_Wd_loop(A, S, float(d))
            worst = max(worst, abs(pred - mach))
    print(f"  worst |alpha*m2+beta*(m0+m1) - Cov_machinery| = {worst:.3e}")
    assert worst < 1e-10, "decomposition still wrong"

    # NOTE m1 == m2 for real x: f1(x)=conj(f2(x)) and x real => equal.
    # Then Cov = alpha*m2 + beta*(m0+m1) = alpha*m1 + beta*(m0+m1)
    # (m1=m2). Check:
    print("\n== (2b) m1 == m2 (real x): P and P^2 conjugate-eigvals ==")
    worstb = 0.0
    for c in [0.2, 0.5, 0.95]:
        for d in [0.05, 0.5, 2.0, 10.0]:
            m0, m1, m2 = mvec(a, c, d)
            worstb = max(worstb, abs(m1 - m2))
    print(f"  worst |m1-m2| = {worstb:.3e}")

    # (3) the honest closed form: rho13 = [alpha*m1 + beta*(m0+m1)]/alpha
    # with m0 = e^{-ad} f0, m1 = m2 = e^{-ad} f1:
    #   rho13 = e^{-ad} [ (f0-? ...] -- write f0,f1 in re/im:
    # f0 = (1/3)[e^{cd} + 2 e^{-cd/2} cos(nu d)],  nu = sqrt3/2 c
    # f1 = (1/3)[e^{cd} + w^2 e^{-cd/2}e^{i nu d} + w e^{-cd/2}e^{-i nu d}]
    #    = (1/3)[e^{cd} + 2 e^{-cd/2} cos(nu d - 2pi/3)]   (real!)
    print("\n== (3) closed form: rho13 = e^{-ad}[beta/alpha*f0 + (1+beta/alpha)*f1] ==")
    worst3 = 0.0
    for c in [0.2, 0.5, 0.8, 0.95]:
        A = tl.loop_A(a, a, a, c, c, c)
        S = tl.stationary_kron(A, np.eye(3))
        alpha, beta = S[0, 0], S[0, 1]
        q = beta / alpha
        nu = math.sqrt(3.0) / 2.0 * c
        for d in np.geomspace(0.01, 50.0, 60):
            x = c * d
            f0 = (np.exp(x) + 2 * np.exp(-x / 2) * math.cos(nu * d)) / 3.0
            f1 = (np.exp(x) + 2 * np.exp(-x / 2) * math.cos(nu * d - 2 * math.pi / 3)) / 3.0
            pred = math.exp(-a * d) * (q * f0 + (1 + q) * f1)
            mach = tl.rho_loop(A, S, float(d))
            worst3 = max(worst3, abs(pred - mach))
    print(f"  worst |closed - machinery| = {worst3:.3e}")
    assert worst3 < 1e-10, "closed form wrong"

    # (4) mode weights: slow residue (e^{-(a-c)d} term of rho13):
    # slow (x=cd): f0 has e^{x}/3, f1 has e^{x}/3:
    #   residue = q/3 + (1+q)/3 = (1+2q)/3   on e^{-(a-c)d}
    # pair (x complex, |w|=1): residues q/3 + (1+q) w^{?}/3 ...
    # normalized by rho0=q: beta_slow_norm = (1+2q)/(3q)
    print("\n== (4) normalized mode weights vs fit (c-indep claim DEAD if fit differs) ==")
    print(f"{'c':>5} {'q':>8} {'gslow_fit':>9} {'(1+2q)/3q':>10} {'gpair_fit':>9} {'2/3':>6}")
    rows = []
    for c in [0.2, 0.5, 0.8, 0.95]:
        A = tl.loop_A(a, a, a, c, c, c)
        S = tl.stationary_kron(A, np.eye(3))
        q = S[0, 1] / S[0, 0]
        roots = np.linalg.eigvals(A)
        dj = [0.05, 0.5, 5.0]
        V = np.array([[np.exp(l * d) for l in roots] for d in dj], dtype=complex)
        rhs = np.array([tl.rho_loop(A, S, d) for d in dj])
        gam = np.linalg.solve(V, rhs)
        islow = int(np.argmin(np.abs(roots.imag)))
        pair = [k for k in range(3) if k != islow]
        gslow = float(abs(gam[islow]) / q)
        gpair = float(max(abs(gam[pair[0]]), abs(gam[pair[1]])) / q)
        pred_slow = (1 + 2 * q) / (3 * q)
        print(f"{c:5.2f} {q:8.5f} {gslow:9.5f} {pred_slow:10.5f} {gpair:9.5f} {2/3:.4f}")
        okslow = abs(gslow - pred_slow) < 1e-9
        okpair = abs(gpair - (2.0 / 3.0) * (1 - q) / q * 0.5) < 1e-9  # probe below
        rows.append(dict(c=c, q=q, gslow=gslow, pred_slow=pred_slow, gpair=gpair))
    # exact pair residue: from f0,f1 pair terms:
    #   pair residue of rho13 (each of w,w^2): q/3 * w^0? -- f0 pair term:
    #   (2/3)q e^{-cd/2}cos(nu d); f1 pair: (2/3)(1+q) e^{-cd/2}cos(nu d-2pi/3)
    #   converting to complex exponentials gives per-root residues:
    #   q/3 (on both) + (1+q)/3 * w^{+/−} ... verify numerically instead:
    print("\n== (4b) exact pair residues (numeric, against closed form) ==")
    for c in [0.2, 0.5, 0.8, 0.95]:
        A = tl.loop_A(a, a, a, c, c, c)
        S = tl.stationary_kron(A, np.eye(3))
        q = S[0, 1] / S[0, 0]
        roots = np.linalg.eigvals(A)
        # residues of rho13 at roots (contour-free: solve 3x3 with 3 lags)
        dj = [0.05, 0.5, 5.0]
        V = np.array([[np.exp(l * d) for l in roots] for d in dj], dtype=complex)
        rhs = np.array([tl.rho_loop(A, S, d) for d in dj])
        gam = np.linalg.solve(V, rhs)
        # prediction from decomposition:
        # slow residue: (1+2q)/3 / q   [normalized]
        # pair residues: [q + (1+q) w^{+/−}] / (3q)  -- from f1's w-weights
        # NOTE: f1 = sum_k w^{-1k} e^{w_k x}/3: coefficient of root w (k=1)
        # is w^{-1}=w^2; of w^2 is w^{-2}=w.
        islow = int(np.argmin(np.abs(roots.imag)))
        for k in range(3):
            if k == islow:
                pred = (1 + 2 * q) / (3 * q)
            else:
                sgn = 1 if roots[k].imag > 0 else -1
                pred = (q + (1 + q) * (complex(W[1]) ** sgn)) / (3 * q)
                pred = abs(pred)
            fit = abs(gam[k]) / q
            print(f"  c={c}: root {roots[k]:.4f}: |fit|={fit:.5f} pred={abs(pred):.5f} "
                  f"{'OK' if abs(fit-abs(pred)) < 1e-6 else 'MISMATCH'}")

    print("\nRE-DERIVATION: decomposition VERIFIED" if worst < 1e-10 and worst3 < 1e-10
          else "RE-DERIVATION: still failing")
    raise SystemExit(0 if (worst < 1e-10 and worst3 < 1e-10) else 1)

if __name__ == "__main__":
    main()