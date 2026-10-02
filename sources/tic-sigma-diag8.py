#!/usr/bin/env python3
"""Run #11 diag8 (HANDOFF #2): the nonzero spectrum of Lambda* Q.
Lambda* Q is similar to Q^{1/2} Lam* Q^{1/2} (psd): one zero + pair.
Compute Tr, 2-minor sum (= sum of nonzero products), per cell, exact;
test candidate closed forms (run-#10 bet 3)."""
import importlib.util
from fractions import Fraction
from pathlib import Path
import sys

sys.set_int_max_str_digits(300000)
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("m", str(HERE /
                                                      "tic-sigma-law.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

for cell in m.CELLS:
    cd = m.cell_data(*cell["a"], *cell["c"], *cell["s"])
    Lam, okr, info, sig = m.lhopital_lambda_star(cd)
    assert okr, cell["name"]
    a1, a2, a3 = cd["a"]
    c2, c3 = cd["c"]
    q1, q2, q3 = cd["q"]
    # Lambda*Q as exact matrix; invariants of the 3x3:
    LQ = m.mmul(Lam, [[q1, 0, 0], [0, q2, 0], [0, 0, q3]])
    tr = LQ[0][0] + LQ[1][1] + LQ[2][2]
    # 2-minor sum for 3x3: use principal minors of LQ
    M2 = (LQ[0][0] * LQ[1][1] - LQ[0][1] * LQ[1][0]
          + LQ[0][0] * LQ[2][2] - LQ[0][2] * LQ[2][0]
          + LQ[1][1] * LQ[2][2] - LQ[1][2] * LQ[2][1])
    K = a1 + a2 + a3
    Sig2 = a1 * a2 + a1 * a3 + a2 * a3
    # product of the two nonzero eigenvalues = M2 (zero eigen contributes 0)
    print(f"[{cell['name']}] Tr(LQ) = {tr} (2K = {2 * K}) | "
          f"e_2 = {M2} | K*Sig2 = {K * Sig2} | "
          f"e_2 in {{K*Sig2, 2*Sig2, Sig2^2/K}}: "
          f"{M2 in (K * Sig2, 2 * Sig2, Fraction(Sig2 * Sig2, K))}")
    # if the nonzero pair were (x, y): x+y = 2K, xy = M2
    disc = tr * tr - 4 * M2
    print(f"    pair sum {tr} prod {M2} disc {disc} "
          f"(=4*(K^2 - Sigma2*K?) -> K( K-Sig2)*4 = {4 * K * (K - Sig2)})")