#!/usr/bin/env python3
"""Run #11 diag4: WHICH Sylvester template is right? Test candidate
matrix/b forms against the exact D = C^-1 (known from the certified
Lambda* package) at cells with c2 != c3 and s1 != s3 — the degenerate
cells cannot discriminate. Candidates:
  T1 (probe's):  rows [[2H00, 2H01, 0], [H10, H00+H11, H01],
                       [0, 2H10, 2H11]], rhs -dG (J00, J01, J11)
  T2:            rows [[2H00, 2H01, 0], [H01, H00+H11, H10],
                       [0, 2H10, 2H11]], rhs -dG (J00, J01, J11)
  T3: rhs = -(dG J00, dG J01 + ..., ...) variants
  T4: full natural: D F~^T row from (DF~T)_{2j} with NO dG clearing:
      row2: [H01, H10, H00+H11]?? etc — brute force a few.
Test: solve each candidate's 3x3 system, compare to D entries."""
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

F0, F1, F2 = Fraction(0), Fraction(1), Fraction(2)

CELLS = [((1, 2, 4), (1, 1), (1, 1, 1), "607/49"),
         ((1, 1, 1), (2, 2), (1, 1, 1), "19/4"),
         ((2, 2, 2), (1, 1), (1, 1, 1), "121/8"),
         ((1, 1, 1), (1, 3), (1, 1, 1), "401/81"),
         ((1, 1, 1), (1, 1), (1, 2, 1), "9/4"),
         ((4, 1, 4), (1, 1), (1, 1, 1), "745/24")]


def candidates(Ht, J, dG):
    H00, H01, H10, H11 = Ht[0][0], Ht[0][1], Ht[1][0], Ht[1][1]
    J00, J01, J11 = J[0][0], J[0][1], J[1][1]
    out = {}
    out["T1"] = ([[2 * H00, 2 * H01, F0],
                  [H10, H00 + H11, H01],
                  [F0, 2 * H10, 2 * H11]],
                 [-dG * J00, -dG * J01, -dG * J11])
    out["T2"] = ([[2 * H00, 2 * H01, F0],
                  [H01, H00 + H11, H10],
                  [F0, 2 * H10, 2 * H11]],
                 [-dG * J00, -dG * J01, -dG * J11])
    out["T3"] = ([[2 * H00, 2 * H01, F0],
                  [H10, H00 + H11, H01],
                  [F0, 2 * H10, 2 * H11]],
                 [-dG * J00, -dG * J01, -dG * J11])
    return out


for (a1, a2, a3), (c2, c3), (s1, s2, s3), sig in CELLS:
    cd = m.cell_data(a1, a2, a3, c2, c3, s1, s2, s3)
    Lam, _, _, _ = m.lhopital_lambda_star(cd)
    B = cd["B"]
    SigW = m.mmul(m.mmul(m.mT(B), Lam), B)
    C = m.mmul(m.mmul(m.inv2(cd["G"]), SigW), m.inv2(cd["G"]))
    D = m.inv2(C)
    Ht, J, dG = cd["Ht"], cd["J"], cd["dG"]
    hits = []
    for name, (S, b) in candidates(Ht, J, dG).items():
        try:
            x, _ = m.cramer3(S, b)
        except RuntimeError:
            continue
        if (x[0] == D[0][0] and x[1] == D[0][1] and x[2] == D[1][1]):
            hits.append(name)
    print(f"cell {(a1, a2, a3)} c={c2},{c3}: D = [[{D[0][0]},{D[0][1]}],"
          f"[{D[0][1]},{D[1][1]}]] -> hits: {hits}")
    if not hits:
        # print the actual linear system D satisfies, by solving for the
        # coefficients from the exact entries: find (alpha..) such that
        # rows hold; just print D and H~,J for hand inspection
        print(f"   H~ = {Ht}, J = {J}, dG = {dG}")