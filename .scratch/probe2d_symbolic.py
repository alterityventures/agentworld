#!/usr/bin/env python3
"""Run #9, probe 2d — (1,3,9) Lambda* SYMBOLICALLY (sympy), no numerics.

Lambda*(g) is rational in g (S = adj Lyapunov / det Lyapunov, entries
linear in the gain; inversion rational). Build S(g) as an EXACT rational
FUNCTION of the symbol g (solve the 6 Lyapunov equations symbolically),
invert, take the limit g -> 27 from below (sympy limit), certify the
limit-Riccati EXACTLY (simplify to 0), then sigma* = Tr(B~C) - K exactly.
Cross-check floats. Outputs: tic-critlimit-cell39-results.json
"""
import json
import sys

import sympy as sp

sys.set_int_max_str_digits(300000)

OUT = "/Users/curtisfox/agentworld/sources/tic-critlimit-cell39-results.json"

g = sp.symbols("g", real=True, positive=True)

a1, a2, a3 = sp.Rational(1), sp.Rational(3), sp.Rational(9)
c2 = c3 = sp.Rational(1)

# A* at criticality
gstar = a1 * a2 * a3
A_star = sp.Matrix([[-a1, 0, gstar], [c2, -a2, 0], [0, c3, -a3]])

# unknowns
S11, S12, S13, S22, S23, S33 = sp.symbols("S11 S12 S13 S22 S23 S33")
S = sp.Matrix([[S11, S12, S13], [S12, S22, S23], [S13, S23, S33]])

# A(g) with symbolic gain
A_g = sp.Matrix([[-a1, 0, g], [c2, -a2, 0], [0, c3, -a3]])

# Lyapunov: A S + S A^T = -I
eqs = list(A_g * S + S * A_g.T + sp.eye(3))
sol = sp.solve(eqs, [S11, S12, S13, S22, S23, S33], dict=True, rational=True)
assert sol, "symbolic solve failed"
sol = sol[0]
S_g = S.subs(sol)
print("symbolic S(g) obtained. Checking Lyapunov residual identically zero:")
res = sp.simplify(A_g * S_g + S_g * A_g.T + sp.eye(3))
print("  residual == 0:", res == sp.zeros(3, 3))

# Lambda(g) = S^-1, simplified
Lam_g = sp.simplify(S_g.inv())
Lam_star = sp.simplify(sp.limit(Lam_g, g, gstar, dir="-"))
print("Lambda* (limit from below):")
print(Lam_star)

# certification
F = sp.expand(Lam_star * A_star + A_star.T * Lam_star + Lam_star ** 2)
F_simpl = sp.simplify(F)
print("limit-Riccati residual == 0:", F_simpl == sp.zeros(3, 3))

v = sp.Matrix([a2 * a3, a3 * c2, c2 * c3])
print("Lambda* v == 0:", sp.simplify(Lam_star * v) == sp.zeros(3, 1))
trL = sp.simplify(Lam_star.trace())
print("Tr(D Lambda*) = Tr(Lambda*)/2 =", sp.simplify(trL / 2),
      "| K =", a1 + a2 + a3)

# sigma* = Tr(B~ C) - K with W the orthonormal complement (via projection
# algebra: use any rational complement; B~C is basis-independent for the
# v-contracted form). Compute exactly.
Dinv_diag = [2, 2, 2]
B_star = A_star.T * sp.DiagMatrix(*[sp.Rational(2) for _ in range(3)]) * A_star


def block_trace_sigma(Lam, A_star):
    """Tr(W^T B W (W^T Lam W)^-1) - K via exact Fraction matrices."""
    from fractions import Fraction

    def toF(M):
        return [[Fraction(int(sp.nsimplify(x).p), int(sp.nsimplify(x).q))
                 if x.is_rational else None for x in row] for row in M]

    Lf = [[Fraction(sp.Rational(x).p, sp.Rational(x).q) for x in row]
          for row in Lam.tolist()]
    Af = [[Fraction(sp.Rational(x).p, sp.Rational(x).q) for x in row]
          for row in A_star.tolist()]
    v1, v2, v3 = 9, 3, 1  # v = (a2a3, a3c2, c2c3) for (1,3,9), c2=c3=1
    cols = [[-v2, 0], [v1, -v3], [0, v2]]
    F0 = Fraction(0)

    def mmul(X, Y):
        return [[sum(X[i][k] * Y[k][j] for k in range(len(Y)))
                 for j in range(len(Y[0]))] for i in range(len(X))]

    B = [[sum(Af[k][i] * 2 * Af[k][j] for k in range(3))
          for j in range(3)] for i in range(3)]
    BC = [[sum(cols[k][i] * sum(B[k][m] * cols[m][j] for m in range(3))
               for k in range(3)) for j in range(2)] for i in range(2)]
    LamF = Lf
    WLW = [[sum(cols[k][i] * sum(LamF[k][m] * cols[m][j] for m in range(3))
                for k in range(3)) for j in range(2)] for i in range(2)]
    detW = WLW[0][0] * WLW[1][1] - WLW[0][1] * WLW[1][0]
    Cinv = [[WLW[1][1] / detW, -WLW[0][1] / detW],
            [-WLW[1][0] / detW, WLW[0][0] / detW]]
    T1 = sum(BC[i][k] * Cinv[k][i] for i in range(2) for k in range(2))
    K = Fraction(13)
    return T1 - K, T1, K


sig, T1, K = block_trace_sigma(Lam_star, A_star)
print(f"sigma* = {sig} = {float(sig):.9f}")

# float cross-check (probe-1 machinery)
import importlib.util
spec = importlib.util.spec_from_file_location(
    "p1", "/Users/curtisfox/agentworld/sources/tic-critlimit-exact.py")
p1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p1)
sig_direct = []
Lam_refit, ric_resid = p1.refit_lam_star(
    lambda rel: p1.A_loop(1.0, 3.0, 9.0, 1.0, 1.0, rel * 27.0),
    [1.0, 1.0, 1.0], sig_direct)
print(f"float direct: {sig_direct[0]:.7f}; dev "
      f"{abs(float(sig) - sig_direct[0]):.1e}")

ok = (F_simpl == sp.zeros(3, 3)) and (sp.simplify(Lam_star * v)
                                      == sp.zeros(3, 1))
ok = ok and (sp.simplify(trL / 2) == a1 + a2 + a3) and abs(
    float(sig) - sig_direct[0]) < 1e-5
rec = dict(sigma_star=str(sig), sigma_float=float(sig),
           float_direct=sig_direct[0],
           float_dev=abs(float(sig) - sig_direct[0]),
           riccati_exact=bool(F_simpl == sp.zeros(3, 3)),
           ansatz_exact=bool(sp.simplify(Lam_star * v) == sp.zeros(3, 1)),
           TrDL_K=str(sp.simplify(trL / 2)), K=str(a1 + a2 + a3),
           Lam_star=[[str(sp.nsimplify(x)) for x in row]
                     for row in Lam_star.tolist()],
           symbolig=True)
with open(OUT, "w") as f:
    json.dump({"sections": {"cell39": rec}}, f, indent=1, default=str)
print(("OK" if ok else "CHECKS_FAILED") + " — saved " + OUT)
if not ok:
    sys.exit(1)