#!/usr/bin/env python3
"""Run #11 diag6: is the row-2 difference between the two Sylvester
layouts D-dependent-zero on the SOLUTION (i.e. both solve F~D+DF~^T+J),
or only accidentally-equal at the cells' D*? Derive: the (2,1) vs (1,2)
entry swap corresponds to replacing (DF~^T) row-2 by (F~^T ... )-form.
Direct check at each cell: for the EXACT D*, evaluate both row-2 forms
against rhs: [H10, H00+H11, H01].D2 vs [H01, H00+H11, H10].D2."""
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

for (a1, a2, a3), (c2, c3), (s1, s2, s3), nm in (
        ((1, 2, 4), (1, 1), (1, 1, 1), "607/49"),
        ((1, 1, 1), (2, 2), (1, 1, 1), "19/4"),
        ((1, 1, 1), (1, 3), (1, 1, 1), "401/81"),
        ((1, 1, 1), (1, 1), (1, 2, 1), "9/4")):
    cd = m.cell_data(a1, a2, a3, c2, c3, s1, s2, s3)
    Lam, _, _, _ = m.lhopital_lambda_star(cd)
    B = cd["B"]
    SigW = m.mmul(m.mmul(m.mT(B), Lam), B)
    C = m.mmul(m.mmul(m.inv2(cd["G"]), SigW), m.inv2(cd["G"]))
    D = m.inv2(C)
    Ht, J, dG = cd["Ht"], cd["J"], cd["dG"]
    H00, H01, H10, H11 = Ht[0][0], Ht[0][1], Ht[1][0], Ht[1][1]
    p, q_, r_ = D[0][0], D[0][1], D[1][1]
    rhs2 = -dG * J[0][1]
    lhsA = H10 * p + (H00 + H11) * q_ + H01 * r_   # probe layout row2
    lhsB = H01 * p + (H00 + H11) * q_ + H10 * r_   # diag2 layout row2
    print(f"cell {nm}: rhs2 {rhs2} | probe-layout {lhsA} "
          f"{'=' if lhsA == rhs2 else '!='} | diag2-layout {lhsB} "
          f"{'=' if lhsB == rhs2 else '!='}")