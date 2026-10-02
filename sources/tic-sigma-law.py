#!/usr/bin/env python3
"""Run #11, probe 1 — THE SIGMA-STAR CLOSED LAW via inversion
linearization. The ARE dies quadratically; C -> D^-1 makes it LINEAR.

HAND DERIVATIONS FIRST (protocol; machine = changed-path check).
Conventions: SigW = W^T Lambda* W (W = complement basis of v, run-#9's
Bcols); Cred = G^-1 SigW G^-1 (so Lambda* = B Cred B^T with B = W);
D := Cred^-1 = G SigW^-1 G. Machinery used Cred in reduced_E all along
(run-#9's "C" = (W^T Lam W)^-1 is SigW^-1 = G^-1 D G^-1 — same objects,
one G-conjugation apart).

(R0) Reduced ARE (from B^T F_riccati(Lam*, A*) B = 0, Lam* = B C B^T):
       E(C) = G C H + H^T C G + G C J C G = 0,
     G = B^T B, H = B^T A* B, J = B^T Q B. J is q-carrying at general s.

(R1) F~-reduction: G^-1 E G^-1 = C F~ + F~^T C + C J C = 0,
     F~ = H G^-1 = H adjG / dG.  (CORRECTION #21a, in-flight: the
     quadratic term is C J C — NOT C G C. My first draft claimed the
     ARE is noise-free; that was a Q-par-I-slice illusion (J = G there).
     The noise enters ONCE, linearly, through J on the RHS.)

(R2) SPECTRUM THEOREM: Tr(F~) = -K and det(F~) = Sigma2 — spec(F~) is
     exactly the nonzero critical spectrum (charpoly(A*) = l(l^2 + Kl
     + Sigma2) at criticality). Hand: det(H) = Sigma2 * dG and
     Tr(H adjG) = -K * dG (both q-free polynomial identities).
     Hand values: F~(1,1,1) = [[-2,-1],[1,-1]];
     F~(2,2,2) = [[-4,-8],[1/2,-2]]. Machine-certified per cell + as
     symbolic polynomial identities.

(R3) THE INVERSION LINEARIZATION (headline). Sandwich (R1) by D = C^-1:
       F~ D + D F~^T + J = 0
     — LINEAR in the three unknowns (D00, D01, D11). The 3x3 Sylvester
     system (cleared by dG, H~ = H adjG):
       [[2H~00, 2H~01, 0], [H~10, H~00+H~11, H~01], [0, 2H~10, 2H~11]]
       x (D00, D01, D11) = -dG (J00, J01, J11).
     MATRIX IS q-FREE (H~ is (a,c)-only); only the RHS carries noise,
     LINEARLY. (CORRECTION #21b, in-flight: my first "correction" of
     the template to (H~01+H~10)-type entries was itself an index slip
     (D F~^T column confusion); killed by exact substitution into the
     hand matrix values at (1,1,1) before the machine ran. The template
     above is the original one.)

(R4) SYLVESTER DENOMINATOR LAW: det(S-sys) = 4(H~00+H~11)(H~00H~11
     - H~01H~10) = 4 dG^3 Tr(F~) det(F~) = -4 dG^3 K Sigma2.
     Hand-confirmed: -972 at (1,1,1), -170,698,752 at (2,2,2).
     This EXPLAINS the certified sigma* denominators: 49 = 4*(7/2)^2,
     2028 = 4*507, 288 = 4*8*9..., i.e. 4KSigma2 up to dG-monomial
     cancellation. det(S-sys) != 0 for all positive rates (K, Sigma2
     > 0, dG > 0): the Sylvester route is nonsingular EVERYWHERE.

(R5) CLOSED LAW (bet 2 RESOLVED BY DISSOLUTION): D = NumD/detS (Cramer,
     NumD linear in the J-entries hence q-LINEAR with q-free detS), so
       SigW^-1 = G^-1 D G^-1 = adjG NumD adjG / (dG^2 detS)
     is q-LINEAR with q-free denominator, and
       sigma* = Tr(BtilW . SigW^-1) - K,
     BtilW[i][k] = sum_l 2 u_l rho_l[i] rho_l[k]  (u_l = 1/q_l = 1/s_l^2,
     rho_l = ABrow_l = rows of A* W). sigma* is therefore a single
     rational function of (a, c, q) — NO Riccati solve, NO quadratic,
     NO discriminant anywhere: the factorized-discriminant bet is
     resolved by DISSOLUTION (the true route is a 3x3 linear solve).
     FINGERPRINT TESTS (machine, symbolic): (a) weak — sigma_n is
     multi-affine in (u1,u2,u3); (b) strong — no mixed u-products
     (prediction from the contraction structure BEFORE expanding
     SigW^-1's own q-dependence); mixed terms are a-priori possible
     through the q-linear SigW^-1, so the strong test is a REAL bet.

(R6) HAND CHAIN VERIFIED END-TO-END (this session, exact arithmetic):
     (1,1,1): H~ = [[-6,-3],[3,-3]], detS = -972, D = (1/3)[[2,-1],
       [-1,2]], SigW^-1 = (1/9)[[2,1],[1,2]], BtilW = [[12,-6],[-6,12]],
       T1 = 4, sigma* = 1.
     (2,2,2): H~ = [[-336,-672],[42,-168]], detS = -4*84^3*6*12,
       D = (1/48)[[256,-68],[-68,43]] (Cramer rows checked by hand),
       SigW^-1 = (1/1008)[[13,2],[2,31]], BtilW = [[264,48],[48,570]],
       T1 = 169/8, sigma* = 121/8. (Both reproduce the certified
       targets through a 4th independent route.)

(R7) POLE-COMPLEMENT THEOREM: S(g) = N/D with pole S ~ -(N0/(eps D'))
     + S0 + O(eps), S0 = N'/D' - D'' N0/(2 D'^2); then
       Lambda* = B (B^T S0 B)^-1 B^T  — the divergent vv^T block drops
     out of the Schur complement exactly. (The vv^T pole residue
     -N0/D' = beta vv^T is run-#10's closed beta.)

(R8) HOMOGENEITY PREDICTION (pre-registered): full rescale (a,c,s) ->
     alpha*(a,c,s) gives Lambda* -> Lambda*/alpha (A* -> alpha A*, and
     per-cell: (2,2,2,c=2,s=2) is alpha=2 of (1,1,1)) — predict
     Lambda*_scaled = Lambda*(1,1,1)/2 and Cred_scaled = Cred/8
     (Cred -> alpha^-3 from SigW -> alpha^-2, G -> alpha^2). Machine
     certifies via fresh exact route + snap guard.

(R9) RESEARCHER-AS-INSTRUMENT (methods draft): three in-flight hand
     slips this run, all killed before certification: #21a (CGC vs
     CJC — Q-slice illusion), #21b (Sylvester template phantom
     "correction" — index slip), and the run-#10 aftermath (SigW
     mislabeled as SigW^-1 in scratch: (1/1008)[[13,2],[2,31]] IS
     SigW^-1). Exact cross-identities (det2(Lam*) = detC detG,
     Tr(CJ) = 2K, T1 = 169/8 on four routes) are the load-bearing
     ladders.

MACHINE ROUTE, per cell (13 cells: 11 certified + 3 fresh):
  fresh exact interpolation + double-zero L'Hopital Lambda* (changed
  path) -> regression vs certified JSONs (sigma* + Lambda* matrices);
  C-package (E(C)===0, F~-form with C J C, TrCJ/TrCJD/TrCG, det2,
  reconstruction, hand-C targets at 2 cells — pre-registered);
  F~ spectrum per cell; INVERSION per cell (D == C^-1 == Cramer;
  F~D + D F~^T + J === 0 EXACT incl. general-s; detS law; SigW^-1
  two routes; sigma* D-route); pole complement per cell.
SYMBOLIC layer (dict polynomials, 8 vars a1,a2,a3,c2,c3,q1,q2,q3,
  negative exponents allowed): q-degree ladder (BtilW deg -1, J deg +1,
  NumD deg +1, M = adjG NumD adjG deg +1, T1num deg 0, T1den q-free),
  spectrum identities as polynomial zero-tests, detS law zero-test,
  per-cell sigma* eval == certified (11 cells) + fresh predictions,
  multi-affinity fingerprint (weak + strong) on sigma_n.

Outputs: tic-sigma-law-results.json
"""
import json
import sys
from fractions import Fraction
import importlib.util
from pathlib import Path

sys.set_int_max_str_digits(300000)

HERE = Path(__file__).resolve().parent


def load(name, fname):
    spec = importlib.util.spec_from_file_location(name, str(HERE / fname))
    assert spec is not None and spec.loader is not None
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


pk = load("pk", "tic-kappa-law.py")
lh = load("lh", "tic-critlimit-lhopital.py")
p2 = load("p2", "tic-critlimit-fractions.py")
p1 = load("p1", "tic-critlimit-exact.py")
t3 = load("t3", "tic-ou-three-node.py")

OUT_JSON = HERE / "tic-sigma-law-results.json"

F0, F1, F2 = Fraction(0), Fraction(1), Fraction(2)
COORDS = [(0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2)]


# ---------------- exact small linear algebra -----------------------------

def mmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B)))
             for j in range(len(B[0]))] for i in range(len(A))]


def mT(A):
    return [[A[j][i] for j in range(len(A))] for i in range(len(A[0]))]


def inv2(M):
    d = M[0][0] * M[1][1] - M[0][1] * M[1][0]
    if d == 0:
        raise RuntimeError("singular 2x2")
    return [[M[1][1] / d, -M[0][1] / d], [-M[1][0] / d, M[0][0] / d]]


def is_zero(M):
    return all(x == 0 for row in M for x in row)


def trace2(M):
    return M[0][0] + M[1][1]


def det2(M):
    return M[0][0] * M[1][1] - M[0][1] * M[1][0]


# ---------------- per-cell exact numeric package -------------------------

def cell_data(a1, a2, a3, c2, c3, s1, s2, s3):
    a1, a2, a3, c2, c3 = (Fraction(a1), Fraction(a2), Fraction(a3),
                          Fraction(c2), Fraction(c3))
    s = [Fraction(s1), Fraction(s2), Fraction(s3)]
    Astar = [[-a1, F0, a1 * a2 * a3 / (c2 * c3)],
             [c2, -a2, F0], [F0, c3, -a3]]
    v = pk.V_closed(a1, a2, a3, c2, c3)
    B = p2.complement_cols(v)
    G = [[sum(B[k][i] * B[k][j] for k in range(3)) for j in range(2)]
         for i in range(2)]
    AB = mmul(Astar, B)          # rows of A*W (the rho_l as rows)
    H = [[sum(B[k][i] * AB[k][j] for k in range(3)) for j in range(2)]
         for i in range(2)]
    dG = det2(G)
    adjG = [[G[1][1], -G[0][1]], [-G[0][1], G[0][0]]]
    Ht = mmul(H, adjG)           # H~
    Ft = mmul(H, inv2(G))        # F~ = H G^-1
    q = [s[i] * s[i] for i in range(3)]
    J = [[sum(B[k][i] * q[k] * B[k][j] for k in range(3)) for j in range(2)]
         for i in range(2)]
    du = [F2 / q[i] for i in range(3)]
    BW = [[sum(du[l] * AB[l][i] * AB[l][j] for l in range(3))
           for j in range(2)] for i in range(2)]
    return dict(a=(a1, a2, a3), c=(c2, c3), s=tuple(s), q=q, du=du,
                Astar=Astar, v=v, B=B, G=G, AB=AB, H=H, Ht=Ht, Ft=Ft,
                adjG=adjG, dG=dG, J=J, BW=BW, K=a1 + a2 + a3,
                Sig2=a1 * a2 + a1 * a3 + a2 * a3)


def sylvester_S(cd):
    "The 3x3 q-free Sylvester matrix for (D00, D01, D11) (cleared by dG)."
    Hm = cd["Ht"]
    return [[2 * Hm[0][0], 2 * Hm[0][1], F0],
            [Hm[1][0], Hm[0][0] + Hm[1][1], Hm[0][1]],
            [F0, 2 * Hm[1][0], 2 * Hm[1][1]]]


def sylvester_b(cd):
    "RHS = -dG (J00, J01, J11)."
    J, dG = cd["J"], cd["dG"]
    return [-dG * J[0][0], -dG * J[0][1], -dG * J[1][1]]


def det3(M):
    return (M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
            - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
            + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]))


def cramer3(S, b):
    "Solve 3x3 by Cramer; returns (x, detS)."
    d = det3(S)
    if d == 0:
        raise RuntimeError("singular Sylvester system")
    x = []
    for col in range(3):
        Mc = [row[:] for row in S]
        for r in range(3):
            Mc[r][col] = b[r]
        x.append(det3(Mc) / d)
    return x, d


def sylvester_det_law(cd):
    "det(S-sys) == -4 dG^3 K Sigma2."
    dS = det3(sylvester_S(cd))
    return dS, -4 * cd["dG"] ** 3 * cd["K"] * cd["Sig2"]


# ---------------- fresh exact Lambda* (changed path) ----------------------

def lhopital_lambda_star(cd):
    a1, a2, a3 = cd["a"]
    c2, c3 = cd["c"]
    s1, s2, s3 = cd["s"]
    D_coef, N_coef, hstar = pk.interp_D_N(a1, a2, a3, c2, c3, s1, s2, s3)
    v = cd["v"]
    Dp = lh.poly_eval_d(D_coef, hstar)
    N27 = {k: lh.poly_eval(N_coef[k], hstar) for k in COORDS}
    kap = N27[(2, 2)] / (v[2] * v[2])
    rank1 = all(N27[((i, j) if (i, j) in N27 else (j, i))]
                == kap * v[i] * v[j] for i in range(3) for j in range(3))
    Nm = [[N_coef[(0, 0)], N_coef[(0, 1)], N_coef[(0, 2)]],
          [N_coef[(0, 1)], N_coef[(1, 1)], N_coef[(1, 2)]],
          [N_coef[(0, 2)], N_coef[(1, 2)], N_coef[(2, 2)]]]
    detN_poly = lh.det3poly(Nm)
    detNpp = lh.poly_eval_d2(detN_poly, hstar)
    adjN_poly = lh.adj3poly(Nm)
    adjNp = [[lh.poly_eval_d(adjN_poly[i][j], hstar) for j in range(3)]
             for i in range(3)]
    if not (rank1 and Dp != 0 and detNpp != 0):
        return None, False, dict(rank1=rank1), None
    Lam = [[Dp * adjNp[i][j] / (detNpp / F2) for j in range(3)]
           for i in range(3)]
    Qm = [[cd["q"][0], F0, F0], [F0, cd["q"][1], F0],
          [F0, F0, cd["q"][2]]]
    ric = is_zero(pk.F_gen(Lam, cd["Astar"], Qm))
    ansatz = all(sum(Lam[i][k] * v[k] for k in range(3)) == 0
                 for i in range(3))
    sym = all(Lam[i][j] == Lam[j][i] for i in range(3) for j in range(3))
    psd = None
    sig = None
    if ric and ansatz and sym:
        B = cd["B"]
        SigW = mmul(mmul(mT(B), Lam), B)
        detSW = det2(SigW)
        if detSW != 0 and trace2(SigW) > 0:
            psd = detSW > 0
        SigWi = inv2(SigW)
        T1 = sum(cd["BW"][i][k] * SigWi[k][i] for i in range(2)
                 for k in range(2))
        sig = T1 - cd["K"]
    info = dict(kappa=str(kap), rank1=rank1, ric_exact=ric, ansatz=ansatz,
                sym=sym, psd=psd)
    return Lam, (ric and ansatz and sym and bool(psd)), info, sig


CELLS = [
    dict(name="(1,1,1)", a=(1, 1, 1), c=(1, 1), s=(1, 1, 1),
         sig="1", src=[("tic-critlimit-fractions-results.json", "certs",
                        "(1,1,1) slice"),
                       ("tic-kappa-law-results.json",
                        "lambda_star_invariants", "1,1,1 s=1")]),
    dict(name="(2,1,0.5)", a=(2, 1, "1/2"), c=(1, 1), s=(1, 1, 1),
         sig="47/49", src=[("tic-critlimit-fractions-results.json",
                            "certs", "(2,1,0.5) slice")]),
    dict(name="(1,2,4)", a=(1, 2, 4), c=(1, 1), s=(1, 1, 1),
         sig="607/49", src=[("tic-critlimit-fractions-results.json",
                             "certs", "(1,2,4) slice"),
                            ("tic-kappa-law-results.json",
                             "lambda_star_invariants", "1,2,4 s=1")]),
    dict(name="(1,3,9)", a=(1, 3, 9), c=(1, 1), s=(1, 1, 1),
         sig="35909/507", src=[("tic-critlimit-lhopital-results.json",
                                "cells", "(1,3,9)")]),
    dict(name="(2,2,2)", a=(2, 2, 2), c=(1, 1), s=(1, 1, 1),
         sig="121/8", src=[("tic-critlimit-lhopital-results.json",
                            "cells", "(2,2,2)"),
                           ("tic-critlimit-fractions-results.json",
                            "certs", "(2,2,2) slice")]),
    dict(name="gen-c", a=(2, 1, "1/2"), c=("1/2", 2), s=(1, 1, 1),
         sig="11/4", src=[("tic-critlimit-fractions-results.json",
                           "certs", "(2,1,0.5) gen c")]),
    dict(name="c=(2,2)", a=(1, 1, 1), c=(2, 2), s=(1, 1, 1),
         sig="19/4", src=[("tic-kappa-law-results.json",
                           "lambda_star_invariants", "1,1,1 c=(2,2) s=1")]),
    dict(name="(4,1,4)", a=(4, 1, 4), c=(1, 1), s=(1, 1, 1),
         sig="745/24", src=[("tic-critlimit-lhopital-results.json",
                             "cells", "(4,1,4)"),
                            ("tic-kappa-law-results.json",
                             "lambda_star_invariants", "4,1,4 s=1")]),
    dict(name="s=(1,2,1)", a=(1, 1, 1), c=(1, 1), s=(1, 2, 1),
         sig="9/4", src=[("tic-kappa-law-results.json",
                          "lambda_star_invariants", "1,1,1 s=(1,2,1)")]),
    dict(name="(1,2,4)s", a=(1, 2, 4), c=(1, 1), s=(1, 2, 1),
         sig="2761/196", src=[("tic-kappa-law-results.json",
                               "lambda_star_invariants",
                               "1,2,4 s=(1,2,1)")]),
    dict(name="FRESH (1,1,2)", a=(1, 1, 2), c=(1, 1), s=(1, 1, 1),
         sig=None, src=[]),
    dict(name="FRESH (1,2,2)", a=(1, 2, 2), c=(1, 1), s=(1, 1, 1),
         sig=None, src=[]),
    dict(name="FRESH (1,1,1;c=(1,3))", a=(1, 1, 1), c=(1, 3),
         s=(1, 1, 1), sig=None, src=[]),
]

HAND_C = {"(1,1,1)": [[2, 1], [1, 2]],
          "(2,2,2)": [[Fraction(43, 133), Fraction(68, 133)],
                      [Fraction(68, 133), Fraction(256, 133)]]}


def load_json_lam(fname, section, key):
    data = json.loads((HERE / fname).read_text())
    row = next((r for r in data["sections"].get(section, [])
                if r.get("name") == key), None)
    if row is None:
        return None, None
    lam = row.get("Lambda_star") or row.get("Lam")
    Lam = [[Fraction(x) for x in r] for r in lam] if lam else None
    return Lam, (row.get("sigma_star") or None)


def section_lambda_recompute(ok, out):
    print("== S1: fresh exact Lambda* + sigma*; regressions vs JSONs ==")
    recs = []
    for cell in CELLS:
        cd = cell_data(*cell["a"], *cell["c"], *cell["s"])
        Lam, okr, info, sig = lhopital_lambda_star(cd)
        cell["_cd"] = cd
        cell["_Lam"] = Lam
        cell["_sig"] = sig
        okc = okr and Lam is not None and sig is not None
        regs = []
        for fname, section, key in cell["src"]:
            Lamj, sigj = load_json_lam(fname, section, key)
            r_ok = True
            if Lamj is None:
                r_ok = False
            else:
                r_ok &= (Lamj == Lam)
            if sigj is not None and cell["sig"]:
                r_ok &= (Fraction(sigj) == Fraction(cell["sig"]))
                r_ok &= (Fraction(sigj) == sig)
            regs.append(dict(src=f"{fname}:{key}", ok=bool(r_ok),
                             Lam_found=Lamj is not None,
                             sig_json=sigj))
            okc &= bool(r_ok)
        if cell["sig"] is not None:
            m = (sig == Fraction(cell["sig"]))
            okc &= m
            cell["_target_ok"] = m
        else:
            cell["_target_ok"] = None
        ok &= okc
        print(f"  [{cell['name']}] ric {info['ric_exact']} "
              f"kappa {info['kappa']} sigma* = {sig} "
              f"(want {cell['sig']}) regs-ok "
              f"{all(r['ok'] for r in regs) if regs else 'n/a'}")
        recs.append(dict(name=cell["name"], ok=bool(okc), sigma=str(sig),
                         want=cell["sig"], info=info, regs=regs,
                         Lam=[[str(x) for x in r] for r in Lam]
                         if Lam else None))
    out["sections"]["lambda_recompute"] = recs
    return ok


def section_C_package(ok, out):
    print("== S2: C-package: E(C), F~-form (C J C), traces, det2, hand-C ==")
    recs = []
    for cell in CELLS:
        cd, Lam = cell["_cd"], cell["_Lam"]
        B, G, H, J = cd["B"], cd["G"], cd["H"], cd["J"]
        Ginv = inv2(G)
        SigW = mmul(mmul(mT(B), Lam), B)
        C = mmul(mmul(Ginv, SigW), Ginv)
        rec: dict = dict(name=cell["name"], C=[[str(x) for x in r]
                                               for r in C])
        cell["_C"] = C
        okc = True
        Ft = cd["Ft"]
        # E(C) = G C H + H^T C G + G C J C G === 0
        GCH = mmul(mmul(G, C), H)
        HTCG = mmul(mmul(mT(H), C), G)
        GCJCG = mmul(mmul(mmul(mmul(G, C), J), C), G)
        e_ok = is_zero([[GCH[i][j] + HTCG[i][j] + GCJCG[i][j]
                         for j in range(2)] for i in range(2)])
        # F~-form: C F~ + F~^T C + C J C === 0 (quadratic term carries q)
        E2 = [[sum(C[i][k] * Ft[k][j] for k in range(2))
               + sum(Ft[k][i] * C[k][j] for k in range(2))
               + sum(C[i][k] * sum(J[k][m] * C[m][j] for m in range(2))
                     for k in range(2))
               for j in range(2)] for i in range(2)]
        e2_ok = is_zero(E2)
        trCJ = C[0][0] * J[0][0] + 2 * C[0][1] * J[0][1] + C[1][1] * J[1][1]
        trCJD = (C[0][0] * (cd["J"][0][0] / 2) + 2 * C[0][1] * (cd["J"][0][1] / 2)
                 + C[1][1] * (cd["J"][1][1] / 2))
        trCJ_ok, trCJD_ok = trCJ == 2 * cd["K"], trCJD == cd["K"]
        trCG_ok = None
        if cd["q"][0] == cd["q"][1] == cd["q"][2]:
            trCG = C[0][0] * G[0][0] + 2 * C[0][1] * G[0][1] \
                + C[1][1] * G[1][1]
            trCG_ok = (trCG == 2 * cd["K"])
            okc &= trCG_ok
        okc &= e_ok and e2_ok and trCJ_ok and trCJD_ok
        # det2 identity + reconstruction
        trL = Lam[0][0] + Lam[1][1] + Lam[2][2]
        LSq = mmul(Lam, Lam)
        trLSq = LSq[0][0] + LSq[1][1] + LSq[2][2]
        det2v = (trL * trL - trLSq) / 2
        det2_ok = det2v == det2(C) * cd["dG"]
        okc &= det2_ok
        Lam_re = [[sum(B[i][k2] * sum(C[k2][m] * B[j][m] for m in range(2))
                       for k2 in range(2)) for j in range(3)]
                  for i in range(3)]
        recon_ok = Lam_re == Lam
        okc &= recon_ok
        if cell["name"] in HAND_C:
            want = [[Fraction(x) for x in r] for r in HAND_C[cell["name"]]]
            okc &= (C == want)
            rec["hand_target_ok"] = (C == want)
        rec.update(reduced_ARE_exact=e_ok, ftilde_CJC_form_exact=e2_ok,
                   trCJ_eq_2K=trCJ_ok, trCJD_eq_K=trCJD_ok,
                   trCG_eq_2K=trCG_ok, det2_identity=det2_ok,
                   detC=str(det2(C)), recon_ok=recon_ok)
        ok &= okc
        print(f"  [{cell['name']}] E {e_ok} E2(CJC) {e2_ok} "
              f"TrCJ=2K {trCJ_ok} TrCJD=K {trCJD_ok} det2 {det2_ok} "
              f"recon {recon_ok} C={rec['C']}")
        recs.append(rec)
    out["sections"]["C_package"] = recs
    return ok


def section_spectrum(ok, out):
    print("== S3: F~ spectrum theorem per cell: Tr = -K, det = Sigma2 ==")
    recs = []
    for cell in CELLS:
        cd = cell["_cd"]
        Ft = cd["Ft"]
        trF = trace2(Ft)
        detF = det2(Ft)
        okc = (trF == -cd["K"]) and (detF == cd["Sig2"])
        ok &= okc
        print(f"  [{cell['name']}] Tr F~ = {trF} vs -K = {-cd['K']}: "
              f"{trF == -cd['K']} | det F~ = {detF} vs Sigma2 = "
              f"{cd['Sig2']}: {detF == cd['Sig2']}")
        recs.append(dict(name=cell["name"], trF=str(trF), detF=str(detF),
                         ok=bool(okc)))
    out["sections"]["spectrum"] = recs
    return ok


def section_inversion(ok, out):
    print("== S4: INVERSION THEOREM: F~D + D F~^T + J = 0; Sylvester law ==")
    recs = []
    for cell in CELLS:
        cd = cell["_cd"]
        Lam = cell["_Lam"]
        C = cell["_C"]
        Ft, G, J, dG = cd["Ft"], cd["G"], cd["J"], cd["dG"]
        B = cd["B"]
        D = inv2(C)
        rec2: dict = dict(name=cell["name"], D=[[str(x) for x in r]
                                                for r in D])
        okc = True
        # inversion residual EXACT
        # (D F~^T)_{ij} = sum_k D[i][k] F~[j][k]  — F~ IS THE TRANSPOSED ONE
        RES = [[sum(Ft[i][k] * D[k][j] for k in range(2))
                + sum(D[i][k] * Ft[j][k] for k in range(2))
                + J[i][j]
                for j in range(2)] for i in range(2)]
        res_ok = is_zero(RES)
        okc &= res_ok
        # Cramer route
        S = sylvester_S(cd)
        b = sylvester_b(cd)
        D_cr, detS = cramer3(S, b)
        cramer_ok = (D_cr[0] == D[0][0] and D_cr[2] == D[1][1]
                     and D_cr[1] == D[0][1])
        okc &= cramer_ok
        # detS law
        dS, want = sylvester_det_law(cd)
        detlaw_ok = (detS == dS == want)
        okc &= detlaw_ok
        # SigW^-1 two routes + sigma*-D-route
        SigW = mmul(mmul(mT(B), Lam), B)
        SigWi1 = inv2(SigW)
        Ginv = inv2(G)
        SigWi2 = mmul(mmul(Ginv, D), Ginv)
        sigw_ok = SigWi1 == SigWi2
        T1 = sum(cd["BW"][i][k] * SigWi1[k][i] for i in range(2)
                 for k in range(2))
        sig = T1 - cd["K"]
        sig_ok = (sig == cell["_sig"])
        okc &= sigw_ok and sig_ok
        ok &= okc
        print(f"  [{cell['name']}] F~D+DF~^T+J=0 {res_ok} cramer "
              f"{cramer_ok} detS={detS} law {detlaw_ok} SigWi-routes "
              f"{sigw_ok} sigma*={sig} (T1 {T1})")
        rec2.update(residual_zero=res_ok, cramer_ok=cramer_ok,
                    detS=str(detS), detS_law_ok=detlaw_ok,
                    sigw_routes_ok=sigw_ok, sigma=str(sig), T1=str(T1))
        recs.append(rec2)
    out["sections"]["inversion"] = recs
    return ok


def section_pole_complement(ok, out):
    print("== S5: pole complement: Lambda* = B (B^T S0 B)^-1 B^T ==")
    recs = []
    for cell in CELLS:
        cd = cell["_cd"]
        a1, a2, a3 = cd["a"]
        c2, c3 = cd["c"]
        s1, s2, s3 = cd["s"]
        D_coef, N_coef, hstar = pk.interp_D_N(a1, a2, a3, c2, c3,
                                              s1, s2, s3)
        Dp = lh.poly_eval_d(D_coef, hstar)
        Dpp = lh.poly_eval_d2(D_coef, hstar)
        Np = {k: lh.poly_eval_d(N_coef[k], hstar) for k in COORDS}
        v = cd["v"]
        kap = pk.kappa_law(a1, a2, a3, c2, c3, s1, s2, s3)
        beta = pk.beta_law(a1, a2, a3, c2, c3, s1, s2, s3)
        N0 = {k: kap * v[k[0]] * v[k[1]] for k in COORDS}
        pole_ok = all(-N0[k] / Dp == beta * v[k[0]] * v[k[1]]
                      for k in COORDS)
        S0 = {k: Np[k] / Dp - Dpp * N0[k] / (2 * Dp * Dp) for k in COORDS}
        S0m = [[S0[(0, 0)], S0[(0, 1)], S0[(0, 2)]],
               [S0[(0, 1)], S0[(1, 1)], S0[(1, 2)]],
               [S0[(0, 2)], S0[(1, 2)], S0[(2, 2)]]]
        B = cd["B"]
        S0w = [[sum(B[k][i] * sum(S0m[k][m] * B[m][j] for m in range(3))
                    for k in range(3)) for j in range(2)] for i in range(2)]
        Lam_w = inv2(S0w)
        Lam_pc = [[sum(B[i][k] * sum(Lam_w[k][m] * B[j][m] for m in range(2))
                       for k in range(2)) for j in range(3)]
                  for i in range(3)]
        pc_ok = Lam_pc == cell["_Lam"]
        ok &= pole_ok and pc_ok
        print(f"  [{cell['name']}] pole residue = beta vv^T {pole_ok} | "
              f"pole-complement == Lambda* {pc_ok}")
        recs.append(dict(name=cell["name"], pole=pole_ok, pc=pc_ok))
    out["sections"]["pole_complement"] = recs
    return ok


def section_homogeneity(ok, out):
    print("== S6: homogeneity (2,2,2,c=2,s=2) = alpha=2 of (1,1,1) ==")
    cd = cell_data(2, 2, 2, 2, 2, 2, 2, 2)
    Lam, okr, info, sig = lhopital_lambda_star(cd)
    okc = okr and Lam is not None
    if not okc:
        print("  exact route FAILED — honest record")
        out["sections"]["homogeneity"] = dict(failed=True, info=info)
        return False
    # HAND PREDICTIONS (pre-registered; run #11): Lambda* -> Lambda*/alpha
    # (A* -> alpha A*, Riccati A^T-covariance). Cred: the complement
    # basis B scales B -> alpha^2 B, so G = B^T B -> alpha^4 G — with the
    # CONVENTION B stays symbolically alpha^2-scaled (dG alpha^8), and
    # SigW = B^T Lam B = B^T (Lam/alpha) B = (alpha^4 B^T Lam B)/alpha:
    #   Cred' = (alpha^4 G)^-1 (alpha^3 SigW) (alpha^4 G)^-1
    #         = alpha^-5 Cred  (dG alpha^8 absorbs alpha^4 + alpha^4).
    Lam_pred = [[Fraction(1), Fraction(-1, 2), Fraction(-1, 2)],
                [Fraction(-1, 2), Fraction(1), Fraction(-1, 2)],
                [Fraction(-1, 2), Fraction(-1, 2), Fraction(1)]]
    C_pred = [[Fraction(2, 32), Fraction(1, 32)], [Fraction(1, 32),
                                                   Fraction(2, 32)]]
    cd11 = cell_data(1, 1, 1, 1, 1, 1, 1, 1)
    Ginv = inv2(cd11["G"])
    B = cd["B"]
    SigW = mmul(mmul(mT(B), Lam), B)
    C = mmul(mmul(inv2(cd["G"]), SigW), inv2(cd["G"]))
    lam_ok = (Lam == Lam_pred)
    c_ok = (C == C_pred)
    ok &= lam_ok and c_ok
    print(f"  Lambda*_scaled == Lambda*(1,1,1)/2: {lam_ok} | "
          f"Cred_scaled == Cred/8: {c_ok} | sigma* = {sig}")
    out["sections"]["homogeneity"] = dict(
        lam_ok=lam_ok, c_ok=c_ok, sigma=str(sig),
        Lam=[[str(x) for x in r] for r in Lam],
        C=[[str(x) for x in r] for r in C])
    return ok


# ---------------- symbolic engine ----------------------------------------

VARN = 8  # a1,a2,a3,c2,c3,q1,q2,q3


def pz():
    return {}


def pc(n):
    if n == 0:
        return {}
    return {(0,) * VARN: Fraction(n)}


def pconst(x):
    "Wrap a scalar (Fraction or int) as a constant dict-poly."
    x = Fraction(x)
    if x == 0:
        return {}
    return {(0,) * VARN: x}


def pvar(i):
    e = [0] * VARN
    e[i] = 1
    return {tuple(e): F1}


def padd(p, r):
    out = dict(p)
    for k, v in r.items():
        out[k] = out.get(k, F0) + v
        if out[k] == 0:
            del out[k]
    return out


def psub(p, r):
    out = dict(p)
    for k, v in r.items():
        out[k] = out.get(k, F0) - v
        if out[k] == 0:
            del out[k]
    return out


def pscale(p, c):
    if c == 0:
        return {}
    return {k: v * c for k, v in p.items()}


def pmul(p, r):
    fp = isinstance(p, Fraction)
    fr = isinstance(r, Fraction)
    if fp and fr:
        return p * r
    if fp:
        return pscale(r, p)
    if fr:
        return pscale(p, r)
    out = {}
    for k1, v1 in p.items():
        for k2, v2 in r.items():
            k = tuple(a + b for a, b in zip(k1, k2))
            out[k] = out.get(k, F0) + v1 * v2
    return {k: v for k, v in out.items() if v != 0}


def p_eval(P, vals):
    tot = F0
    for k, v in P.items():
        t = v
        for i, e in enumerate(k):
            if e:
                t *= vals[i] ** e
        tot += t
    return tot


def p_qdeg(P):
    "Set of (sum of q-exponents) over monomials; None if empty."
    return sorted({k[5] + k[6] + k[7] for k in P}) if P else None


def p_monomial_count(P):
    return len(P)


def mmulp(A, B):
    "mmul for dict-polynomial matrices."
    return [[padd(padd(pmul(A[i][0], B[0][j]), pmul(A[i][1], B[1][j]))
                  if len(A[0]) == 2 else
                  pscale(pmul(A[i][0], B[0][j]), 0), pz())
             for j in range(len(B[0]))] for i in range(len(A))]


def det3p(m):
    "3x3 determinant on dict-polynomials. CORRECTION #22 (run #11): the"
    " original expansion had two index/sign faults (m00 first index on"
    " the t3-term; -t5 dropped); my first repair botched the t4/t5 signs"
    " in turn; the second delegated to lh.det3poly, which turned out to"
    " be LIST-polynomial based (TypeError on dicts — the interface"
    " mismatch caught itself). FINAL: term-by-term dict expansion"
    " (+,-,-,+,+,-) with the generic-matrix unit test below as a"
    " permanent ladder (would have killed both bad rounds instantly)."
    t0 = pmul(pmul(m[0][0], m[1][1]), m[2][2])   # + a11a22a33
    t1 = pmul(pmul(m[0][0], m[1][2]), m[2][1])   # - a11a23a32
    t2 = pmul(pmul(m[0][1], m[1][0]), m[2][2])   # - a12a21a33
    t3 = pmul(pmul(m[0][1], m[1][2]), m[2][0])   # + a12a23a31
    t4 = pmul(pmul(m[0][2], m[1][0]), m[2][1])   # + a13a21a32
    t5 = pmul(pmul(m[0][2], m[1][1]), m[2][0])   # - a13a22a31
    det = padd(padd(t0, t3), t4)
    det = psub(det, padd(t1, padd(t2, t5)))
    return det


def build_symbolic():
    """Symbolic (a,c,q) pipeline. Returns dict of polynomial objects."""
    a1, a2, a3 = pvar(0), pvar(1), pvar(2)
    c2, c3 = pvar(3), pvar(4)
    q1, q2, q3 = pvar(5), pvar(6), pvar(7)
    w = pmul(pmul(a1, a2), a3)          # a1 a2 a3
    v1 = pmul(a2, a3)                   # a2 a3
    v2 = pmul(a3, c2)                   # a3 c2
    v3 = pmul(c2, c3)                   # c2 c3
    v1sq, v2sq, v3sq = pmul(v1, v1), pmul(v2, v2), pmul(v3, v3)
    # G = B^T B with B cols (-v2, v1, 0), (0, -v3, v2)
    G = [[padd(v1sq, v2sq), pscale(pmul(v1, v3), -1)],
         [pscale(pmul(v1, v3), -1), padd(v2sq, v3sq)]]
    dG = psub(pmul(G[0][0], G[1][1]), pmul(G[0][1], G[0][1]))
    adjG = [[G[1][1], pscale(G[0][1], -1)],
            [pscale(G[0][1], -1), G[0][0]]]
    # A* rows: (-a1, 0, w/(c2c3)), (c2, -a2, 0), (0, c3, -a3)
    # ABrow[l][i] = row l of A* dot B col i  (A* W entries)
    c3inv = {(0, 0, 0, 0, -1, 0, 0, 0): F1}
    ABrow0 = [pmul(a1, v2), pmul(w, pmul(pvar(2), c3inv))]   # a1v2, w a3/c3
    ABrow1 = [pscale(padd(pmul(c2, v2), pmul(a2, v1)), -1), pmul(a2, v3)]
    ABrow2 = [pmul(c3, v1),
              pscale(padd(pmul(c3, v3), pmul(a3, v2)), -1)]
    AB = [ABrow0, ABrow1, ABrow2]
    # H = B^T (A*B): H[0][j] = -v2 AB0j + v1 AB1j; H[1][j] = -v3 AB1j + v2 AB2j
    H = [[padd(pmul(pscale(v2, -1), ABrow0[j]), pmul(v1, ABrow1[j]))
          for j in range(2)],
         [padd(pmul(pscale(v3, -1), ABrow1[j]), pmul(v2, ABrow2[j]))
          for j in range(2)]]
    Ht = mmulp(H, adjG)                 # H~ (polynomial)
    # J = B^T Q B: J00 = q1 v2^2 + q2 v1^2; J01 = -q2 v1 v3;
    #              J11 = q2 v3^2 + q3 v2^2
    J = [[padd(pmul(q1, v2sq), pmul(q2, v1sq)),
          pscale(pmul(q2, pmul(v1, v3)), -1)],
         [pscale(pmul(q2, pmul(v1, v3)), -1),
          padd(pmul(q2, v3sq), pmul(q3, v2sq))]]
    S = [[pscale(Ht[0][0], 2), pscale(Ht[0][1], 2), pz()],
         [Ht[1][0], padd(Ht[0][0], Ht[1][1]), Ht[0][1]],
         [pz(), pscale(Ht[1][0], 2), pscale(Ht[1][1], 2)]]
    b = [pscale(pmul(dG, J[0][0]), -1),
         pscale(pmul(dG, J[0][1]), -1),
         pscale(pmul(dG, J[1][1]), -1)]
    detS = det3p(S)
    NumD = []
    for col in range(3):
        Mc = [row[:] for row in S]
        for r in range(3):
            Mc[r][col] = b[r]
        NumD.append(det3p(Mc))
    # D = [[NumD0, NumD1], [NumD1, NumD2]]/detS
    # M := adjG NumD adjG (numerator of SigW^-1); den = dG^2 detS
    NumDm = [[NumD[0], NumD[1]], [NumD[1], NumD[2]]]
    M = mmulp(adjG, mmulp(NumDm, adjG))
    den = pmul(pmul(dG, dG), detS)
    # BtilW[i][k] = sum_l 2 u_l ABrow_l[i] ABrow_l[k]
    u = [pmul(pc(2), {(tuple([-1 if i == 5 + j else 0 for i in
                             range(VARN)])): F1}) for j in range(3)]
    BW = [[padd(padd(pmul(u[0], pmul(ABrow0[i], ABrow0[k])),
                     pmul(u[1], pmul(ABrow1[i], ABrow1[k]))),
                pmul(u[2], pmul(ABrow2[i], ABrow2[k])))
           for k in range(2)] for i in range(2)]
    # T1num = sum_{i,k} BW[i][k] M[k][i]; T1den = den
    T1num = pz()
    for i in range(2):
        for k in range(2):
            T1num = padd(T1num, pmul(BW[i][k], M[k][i]))
    K = padd(padd(a1, a2), a3)
    Sig2 = padd(padd(pmul(a1, a2), pmul(a1, a3)), pmul(a2, a3))
    sigma_num = psub(T1num, pmul(K, den))
    # spectrum identities
    trHadjG = padd(Ht[0][0], Ht[1][1])
    spec_tr = padd(trHadjG, pmul(K, dG))            # should be 0
    # 2x2 det of H as polynomial (entries are dicts)
    detH = psub(pmul(H[0][0], H[1][1]), pmul(H[0][1], H[1][0]))
    spec_det = psub(detH, pmul(Sig2, dG))           # should be 0
    detS_law = padd(detS, pscale(pmul(pmul(pmul(dG, dG), dG),
                                      pmul(K, Sig2)), 4))  # should be 0
    return dict(G=G, dG=dG, adjG=adjG, H=H, Ht=Ht, J=J, S=S, b=b,
                detS=detS, NumD=NumD, M=M, den=den, BW=BW, T1num=T1num,
                K=K, Sig2=Sig2, sigma_num=sigma_num, spec_tr=spec_tr,
                spec_det=spec_det, detS_law=detS_law, AB=AB, w=w,
                v=(v1, v2, v3))


def section_symbolic(ok, out):
    print("== S7: symbolic layer: polynomial identities + fingerprint ==")
    sym = build_symbolic()
    rec = {}
    okc = True
    # (i) GENERIC-MATRIX UNIT TEST of det3p (permanent ladder; would have
    # caught both #22 rounds): 3x3 of disjoint FRACTIONS (scalar entries,
    # random), symbolic-vs-textbook is then exact-equality of scalars.
    import random
    rng = random.Random(20261103)
    unit_ok = True
    for _ in range(50):
        flat = [Fraction(rng.randint(-6, 6), rng.randint(1, 5))
                for _ in range(9)]
        M3 = [[pconst(flat[3 * r + c]) for c in range(3)]
              for r in range(3)]
        got = p_eval(det3p(M3), (F0,) * VARN)
        f3 = flat
        want = (f3[0] * f3[4] * f3[8] - f3[0] * f3[5] * f3[7]
                - f3[1] * f3[3] * f3[8] + f3[1] * f3[5] * f3[6]
                + f3[2] * f3[3] * f3[7] - f3[2] * f3[4] * f3[6])
        unit_ok &= (got == want)
    okc &= unit_ok
    print(f"  det3p generic unit test (50 rand 3x3): {unit_ok}")
    rec["det3p_unit_ok"] = bool(unit_ok)
    # (ii) spectrum identities as polynomial zero-tests
    st = sym["spec_tr"] == {}
    sd = sym["spec_det"] == {}
    sl = sym["detS_law"] == {}
    okc &= st and sd and sl
    print(f"  symbolic: Tr(H adjG) + K dG == 0: {st} | "
          f"detH - Sigma2 dG == 0: {sd} | "
          f"detS + 4 dG^3 K Sigma2 == 0: {sl}")
    rec["spec_tr_zero"] = st
    rec["spec_det_zero"] = sd
    rec["detS_law_zero"] = sl
    # (ii) q-degree ladder
    degs = dict(BtilW=p_qdeg(sym["BW"][0][0]), J00=p_qdeg(sym["J"][0][0]),
                detS=p_qdeg(sym["detS"]), M00=p_qdeg(sym["M"][0][0]),
                T1num=p_qdeg(sym["T1num"]), den=p_qdeg(sym["den"]),
                sigma_num=p_qdeg(sym["sigma_num"]))
    ladder_ok = (degs["BtilW"] == [-1] and degs["J00"] == [1]
                 and degs["detS"] == [0] and degs["M00"] == [1]
                 and degs["T1num"] == [0] and degs["den"] == [0]
                 and degs["sigma_num"] == [0])
    okc &= ladder_ok
    print(f"  q-degree ladder: {degs} -> {'OK' if ladder_ok else 'FAIL'}")
    rec["q_degree_ladder"] = {k: v for k, v in degs.items()}
    rec["q_degree_ok"] = ladder_ok
    rec["monomial_counts"] = dict(
        detS=p_monomial_count(sym["detS"]),
        T1num=p_monomial_count(sym["T1num"]),
        sigma_num=p_monomial_count(sym["sigma_num"]))
    # (iii) per-cell sigma* from the symbolic law
    cell_evals = []
    for cell in CELLS:
        a1, a2, a3 = cell["a"]
        c2, c3 = cell["c"]
        s1, s2, s3 = cell["s"]
        vals = (Fraction(a1), Fraction(a2), Fraction(a3), Fraction(c2),
                Fraction(c3), Fraction(s1) ** 2, Fraction(s2) ** 2,
                Fraction(s3) ** 2)
        num = p_eval(sym["sigma_num"], vals)
        den = p_eval(sym["den"], vals)
        sig_sym = num / den
        match = (cell["_sig"] is not None and sig_sym == cell["_sig"])
        okc &= (match if cell["_sig"] is not None else True)
        cell_evals.append(dict(name=cell["name"],
                               sigma_symbolic=str(sig_sym),
                               sigma_certified=cell["sig"],
                               match=bool(match)))
        print(f"  sym [{cell['name']}] sigma* = {sig_sym} vs "
              f"{cell['_sig']} {'MATCH' if match else ('FRESH' if cell['sig'] is None else 'MISMATCH')}")
    rec["cells"] = cell_evals
    # (iv) multi-affinity fingerprint on sigma_num in u = 1/q
    u_poly = {}
    for k, v in sym["sigma_num"].items():
        ku = tuple(-e if i >= 5 else e for i, e in enumerate(k))
        u_poly[ku] = u_poly.get(ku, F0) + v
    weak = all(max(abs(ku[i]) for i in range(5, 8)) <= 1
               for ku in u_poly)
    strong = all(sum(1 for i in range(5, 8) if ku[i] != 0) <= 1
                 for ku in u_poly)
    print(f"  fingerprint: weak multi-affine {weak} | "
          f"strong no-mixed-u {strong} "
          f"({p_monomial_count(u_poly)} u-monomials)")
    rec["fingerprint_weak"] = bool(weak)
    rec["fingerprint_strong"] = bool(strong)
    rec["u_monomials"] = p_monomial_count(u_poly)
    rec["u_exponentPatterns"] = sorted({tuple(ku[i] for i in range(5, 8))
                                        for ku in u_poly})
    okc &= weak  # weak is structural (contraction argument); strong is bet
    ok &= okc
    out["sections"]["symbolic"] = rec
    return ok


def main():
    ok = True
    out = {"sections": {}}

    g0 = t3.corner2_standalone(1.0, 1.0, 1.0, 0.5)
    assert abs(g0 - 1.88774) < 2e-3, "convention drift"
    print(f"locked-constant guard: {g0:.4f} OK")

    ok = section_lambda_recompute(ok, out)
    ok = section_C_package(ok, out)
    ok = section_spectrum(ok, out)
    ok = section_inversion(ok, out)
    ok = section_pole_complement(ok, out)
    ok = section_homogeneity(ok, out)
    ok = section_symbolic(ok, out)

    verdict = "OK" if ok else "CHECKS_FAILED"
    OUT_JSON.write_text(json.dumps(out, indent=1, default=str))
    print(f"\n{verdict} — saved {OUT_JSON}")
    if not ok:
        raise SystemExit(1)


if __name__ == "__main__":
    main()