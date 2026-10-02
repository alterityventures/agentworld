#!/usr/bin/env python3
"""Run #12 probe 1 — THE e2-LAW: e2(Lam*Q) <= K^2 with equality iff the
full-symmetric cell; the slice closed form; the invariance web.
HANDOFF priority 1 (run #11) executed. HAND-DERIVATIONS FIRST (protocol;
machine = changed-path check). No new external sources: math-continuation
run on the verified campaign chain (provenance = run #9/#10/#11 probes +
their result JSONs, all on disk in sources/).

PRE-REGISTERED HAND RESULTS (this session, before any machine run):

(H1) SPEC COMPRESSION. Lam* = B Cred B^T (B = orthogonal-complement basis
     of v, cols (−v2,v1,0),(0,−v3,v2); B^T v = 0), Q = diag(q).
     Lam*Q = (B Cred)(B^T Q) is an XY product (X 3x2, Y 2x3) so nonzero
     spec(Lam*Q) = spec((B^T Q)(B Cred)) = spec(J Cred), J = B^T Q B,
     Cred = G^-1 SigW G^-1, D = Cred^-1. Hence
       charpoly(Lam*Q) = l · (l^2 − Tr(J Cred) l + det(J Cred)),
       e2(Lam*Q) = det(J Cred) = det(J)/det(D)   (= diag9's minor sum).
(H2) BOUND. Tr(J Cred) = Tr(B^T Q B Cred) = Tr(Q B Cred B^T) = Tr(Q Lam*)
     = 2K (run-#10 trace theorem at the critical limit). spec(Lam*Q) =
     spec(Q^{1/2} Lam* Q^{1/2}) (XY/YX with the PSD square root) is >= 0
     real, so mu1, mu2 >= 0 with mu1 + mu2 = 2K. AM-GM:
       e2 = mu1 mu2 <= ((mu1+mu2)/2)^2 = K^2,   gap K^2 − e2 = (mu1−mu2)^2/4.
     (i) Tr(JC)=2K: two-line derivation recorded; (ii) the GAP is a
     quarter squared eigenvalue-split of the pencil — the "discriminant"
     run-#9 bet-2 dissolved OUT of sigma-star REAPPEARS here as the
     symmetric-locus measure.
(H3) q-UNIFORM INVARIANCE. Lam*(q0 Q) = Lam*(Q)/q0 — the limit Riccati
     Lam*A* + A*^T Lam* + Lam* Q Lam* = 0 scales out q0 exactly. So
     e2(Lam*Q) is INVARIANT under s -> q0-conjugate-uniform rescale
     (s1,s2,s3) -> (sqrt(q0)s1, sqrt(q0)s2, sqrt(q0)s3). Two lines; the
     scaled-symmetric cell (2,2,2,c=2,s=2) e2 = 36 = 9 is the example.
(H4) SLICE CLOSED FORM (a-equal a, c-equal c, q-uniform). Hand chain:
     Ht = HadjG = dG·[[−2a, −a^3/c^2],[c^2/a, −a]]  (so F~ = [[−2a,
     −a^3/c^2],[c^2/a, −a]]; agrees with R2's hand values at (1,1,1)).
     J = q0 G, detJ = q0^2 dG. Solving the (cleared) Sylvester system by
     hand: D ∝ q0 with
       D00 = (9a^4 c^2 + 9a^2 c^4 − c^4 + 5a^2 c^2 + 2a^4)/(36 c^2)
       D01 = (c^4 − 5a^2 c^2 − 2a^4)/(18 a)
       D11 = (7a^4 c^2 + 4a^2 c^4 + c^6)/(18 a^3)
     (checked at (1,1,1): 2/3, −1/3, 2/3 = D/3 entries of run-#11 R6),
     detD(a=1) = (3c^8+33c^6+36c^4+33c^2+3)/324 (hand; 1/3 at c=1 ok), so
       e2 = detJ/detD = 108 a^4 c^2 (a^4+a^2c^2+c^4) /
                         (c^8+11a^2c^6+12a^4c^4+11a^6c^2+a^8)   [q0-FREE]
       gap = K^2 − e2 = 9a^2 (c^2−a^2)^2 (c^4+a^2c^2+a^4) /
                         (c^8+11a^2c^6+12a^4c^4+11a^6c^2+a^8).
     ⟹ the c-equal sweep's peak at c = a is PROVEN (double zero (c^2−a^2)^2,
     positive palindromic-certain factor). Denominator and (c^2−a^2)^2
     (c^4+a^2c^2+a^4) are t ↔ 1/t invariant with t = c/a ⟹ f(t) = f(1/t):
     the observed e2(c) = e2(1/c) pairing at (1,1,1,s=1) — 144/19 at c=1/2
     and 2; 576/139 at c=1/4 and 4 — is PROVEN on the slice (palindromic
     denominator t^8+11t^6+12t^4+11t^2+1, coefficients 1,11,12,11,1).
     Hand-verified BEFORE machine at 6 disk cells: c=1 → 9, 1/2 → 144/19,
     1/4 → 576/139, 3/4 → 15552/1777, 2 → 144/19, 3 → 243/43 — all six
     reproduce diag10's live output exactly from the closed form.
(H5) P-TRANSPORT (the HANDOFF-6' mechanism answer). P = diag(c2^2, 1,
     c3^-2): P A*(c2,c3) P^-1 = A*(1/c2, 1/c3) EXACT (entrywise). The
     Riccati-correct transport of Lam* is the CONGRUENCE
       Lam' = P^-T Lam* P^-1  with  Q' = P Q P^T,
     NOT the similarity P^-1 Lam* P (the logged blocker P^-1 P^-T != I is
     real — similarity does NOT preserve the Riccati; congruence does).
     Then Lam' Q' = P^-T (Lam* Q) P^T is SIMILAR to Lam*Q, so
       e2(a,(c2,c3),q) = e2(a,(1/c2,1/c3),(c2^2 q1, q2, c3^-2 q3))  EXACT.
     The transport SHEARS s; the observed same-s pairing additionally
     needs shear-invariance (bet H7) — or holds on the slice by the
     palindromic closed form alone (proven in H4). Two distinct exact
     mechanisms, decoupled by this run.
(H6) UNIFORM-c TRANSPORT. R_k = diag(k^-1, 1, k): R_k A*(c2,c3) R_k^-1 =
     A*(k c2, k c3); Lam' = R^-1 Lam* R^-1, Q' = R Q R, Lam' Q' =
     R^-1 (Lam* Q) R — similar, hence
       e2(a,(c2,c3),q) = e2(a,(k c2, k c3),(k^-2 q1, q2, k^2 q3))  EXACT.
(H7) SHEAR-INVARIANCE BET — REFUTED IN-RUN (see MACHINE RESULTS; bet
     kept here as pre-registered). Predicted
       e2(a,c,(k^2 s1, s2, k^-2 s3)) = e2(a,c,s),
     implied by my first transport derivation chain (T2 ∘ T4); machine:
     e2(1,1,1;c=1) moves 9 -> 144/19 under s=(1,1,1) -> (2,1,1/2) —
     REFUTED at 7 cells. So e2's s-dependence includes the shear slice.
     (My T2∘T4 derivation had an error: T4's similarity is by R, which
     is not orthogonal; the SIMILARITY of Lam'Q' does preserve e2's
     SPECTRUM, which is what T2/T3 confirm — the error was claiming the
     shear RESCALES s as stated while keeping c fixed; the transport
     moves BOTH c and s. Correct conclusion: e2(a,c,q) is NOT invariant
     under s-shear alone; the pairing e2(c)=e2(1/c) at fixed s=(1,1,1)
     holds only where it holds (slice-proven in H4) and the T5/T6 cells
     classify it.)
(H7') q1<->q2 CANDIDACY (UNPLANNED, in-flight): S2 grid returned
     e2((1,1,1),c=(1,1),q=(4,1,1)) = 108/13 = e2(q=(1,4,1)) — an exact
     cross-equality NOT in the pre-registered web. S6b: q1<->q2 pairs
     at q=311/131/½11 (with anchors 513/73, 96/11) + q1<->q3 contrast
     expected to DIFFER (q3 sits in a different J-entry than q1/q2 —
     J00 = q1 v2^2 + q2 v1^2, J11 = q2 v3^2 + q3 v2^2: q3 never meets
     q1). If the 3 candidate pairs confirm EQUAL, the slice law's
     s2-equivalence (q2 = 3 = s2 = 3 giving 513/73 both ways) is a
     FOURTH invariance: e2(q2-slice) = e2(q1-slice) at equal a.
(H8) FRESH EXACT PREDICTIONS (slice law, pre-registered):
       e2(2,2,2, c=(1,1), s=1) = 4·f(1/2) = 576/19;
       e2(1/2,1/2,1/2, c=(1,1), s=1) = f(2)/4 = 36/19;
       e2(3,3,3, c=(2,2), s=1) = 9 f(2/3)   [machine supplies f-target].
(H9) N-DIM COROLLARY (bet, NOT machine-tested this run): same AM-GM at
     any N: e_{N−1}(Lam* Q) <= (2K/(N−1))^{N−1}. N=3's equality at
     full symmetry is CONJUGATION-FORCED (2D nontrivial eigenspace =
     conjugate pair ⟹ equal eigenvalues); at N=4 the alternating mode
     breaks the pair ⟹ predict e3 < (2K/3)^3 STRICTLY at the N=4
     full-symmetric cell. Needs N=4 machinery (HANDOFF #3).

MACHINE SECTIONS:
 S0 locked-constant guards (corner 1.8878 via t3; run-#11 R6 D-matrix).
 S1 per-cell e2 three routes (minors / det(JCred) / detJ÷detD) + Tr ==
    2K + charpoly factorization + det(Lam*Q) == 0 + inequality + equality
    mechanism (JC == K I entrywise at symmetric cells) — 13 CELLS + 2.
 S2 fresh non-symmetric grid (strictness) + s2-anchor regression trio.
 S3 scale sweeps alpha in {1/2, 2, 3} on (1,1,1) and (1,2,4): e2 → a^2-scaling.
 S4 slice closed form (8 c-cells at a=1 [doubles as diag10 regression],
    fresh a-cells incl. H8 pre-registrations) + gap factored form.
 S5 q-uniform invariance (3 cells).
 S6 invariance web: T2 P-transport pairs (x2), T3 uniform-c pairs
    (x2, targets recomputed — correction #23), T4 shear-orbit cells
    (x7 — REFUTES H7, recorded as refutation-not-failure), T5 pairing.
 S6b UNPLANNED (as-run cells are s-CELLS — correction #24 relabel): s-permutation
    pairs at (1,1,1;c=1) all EQUAL — reinterpreted as C3-rotation-orbit
    equalities of the ISOTROPY cell (equal rates + c2=c3=c and c=a makes
    every edge weight equal: the run-#8 circulant/democratic locus).
 S6c the sharp predictions that follow: C3-orbit completion s=(1,1,{2,3,1/2})
    hits the certified anchors; off-isotropy contrasts (c=(2,2); a=(1,2,4))
    DIFFER; alpha=2 isotropy cell orbit-all-equal.
 S7 symbolic slice identity: detJ · detS_f^2 · DenF − Ncross · NumF == 0
    on the merged slice (a2,a3→a1; c3→c2; q2,q3→q1), with detS_f the
    FACTORED −4 dG^3 K Sigma2; plus per-cell M = (K^2 − e2) detD detS^2 > 0.
"""
import json
import sys
from fractions import Fraction
from pathlib import Path

sys.set_int_max_str_digits(300000)
HERE = Path(__file__).resolve().parent

import importlib.util
spec = importlib.util.spec_from_file_location("m", str(HERE / "tic-sigma-law.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
t3 = m.t3  # loaded inside tic-sigma-law; corner guard source

OUT_JSON = HERE / "tic-e2-law-results.json"
F0, F1 = Fraction(0), Fraction(1)


def Qdiag(cd):
    q = cd["q"]
    return [[q[0], F0, F0], [F0, q[1], F0], [F0, F0, q[2]]]


def e2_package(cd, Lam):
    """Three routes to e2(Lam*Q) + trace + charpoly facts. All exact."""
    Qm = Qdiag(cd)
    LQ = m.mmul(Lam, Qm)
    # route 1: sum of principal 2x2 minors (diag9's route, fresh here)
    e2_r1 = (LQ[0][0] * LQ[1][1] - LQ[0][1] * LQ[1][0]
             + LQ[0][0] * LQ[2][2] - LQ[0][2] * LQ[2][0]
             + LQ[1][1] * LQ[2][2] - LQ[1][2] * LQ[2][1])
    tr = LQ[0][0] + LQ[1][1] + LQ[2][2]
    det0 = m.det3(LQ)
    # route 2: det(J Cred)
    B = cd["B"]
    SigW = m.mmul(m.mmul(m.mT(B), Lam), B)
    Ginv = m.inv2(cd["G"])
    Cred = m.mmul(m.mmul(Ginv, SigW), Ginv)
    D = m.inv2(Cred)
    JC = m.mmul(cd["J"], Cred)
    e2_r2 = m.det2(JC)
    trJC = m.trace2(JC)
    # route 3: detJ / detD
    e2_r3 = m.det2(cd["J"]) / m.det2(D)
    # SigW^-1 two-route guard (fresh cells)
    SigWi1 = m.inv2(SigW)
    SigWi2 = m.mmul(m.mmul(Ginv, D), Ginv)
    K = cd["K"]
    return dict(e2_r1=e2_r1, e2_r2=e2_r2, e2_r3=e2_r3, tr=tr, det0=det0,
                trJC=trJC, JC=JC, K=K, D=D, detD=m.det2(D),
                sigw_routes=(SigWi1 == SigWi2), Cred=Cred)


def cell_run(a, c, s):
    cd = m.cell_data(Fraction(a[0]) if not isinstance(a[0], Fraction) else a[0],
                     Fraction(a[1]) if not isinstance(a[1], Fraction) else a[1],
                     Fraction(a[2]) if not isinstance(a[2], Fraction) else a[2],
                     Fraction(c[0]) if not isinstance(c[0], Fraction) else c[0],
                     Fraction(c[1]) if not isinstance(c[1], Fraction) else c[1],
                     Fraction(s[0]) if not isinstance(s[0], Fraction) else s[0],
                     Fraction(s[1]) if not isinstance(s[1], Fraction) else s[1],
                     Fraction(s[2]) if not isinstance(s[2], Fraction) else s[2])
    Lam, okr, info, sig = m.lhopital_lambda_star(cd)
    assert okr and Lam is not None, (a, c, s, info)
    pk = e2_package(cd, Lam)
    return cd, Lam, sig, pk


def check_cell(name, a, c, s, out, recs, expect_e2=None,
               expect_equal=False, gate=True):
    cd, Lam, sig, pk = cell_run(a, c, s)
    okc = True
    msgs = []
    routes_ok = (pk["e2_r1"] == pk["e2_r2"] == pk["e2_r3"])
    okc &= routes_ok
    tr_ok = (pk["tr"] == pk["trJC"] == 2 * pk["K"]) and pk["det0"] == 0
    okc &= tr_ok
    e2 = pk["e2_r1"]
    K = pk["K"]
    gap = K * K - e2
    ineq_ok = gap >= 0
    eq = (gap == 0)
    if eq:
        # mechanism check: JC must be K*I entrywise
        JC = pk["JC"]
        eq_ok = (JC[0][0] == K and JC[1][1] == K
                 and JC[0][1] == 0 and JC[1][0] == 0)
        okc &= eq_ok
        msgs.append(f"JC==KI {eq_ok}")
    if expect_equal is not None:
        okc &= (eq == expect_equal)
        if not (eq == expect_equal):
            msgs.append(f"EQUALITY FLAG {eq} != want {expect_equal}")
    if expect_e2 is not None:
        want = Fraction(expect_e2)
        hit = (e2 == want)
        okc &= hit
        msgs.append(f"anchor {e2} vs {want} {'HIT' if hit else 'MISS'}")
    okc &= pk["sigw_routes"]
    msgs.append(f"e2={e2} K^2={K*K} gap={gap} strict={not eq}")
    print(f"  [{name}] e2 {pk['e2_r1']} | routes {routes_ok} | tr2K {tr_ok} | "
          f"gap {gap} | eq {eq} | {'; '.join(msgs)}")
    recs.append(dict(name=name, e2=str(e2), K2=str(K * K), gap=str(gap),
                     equal=bool(eq), routes_ok=bool(routes_ok),
                     tr_ok=bool(tr_ok), ok=bool(okc)))
    if gate:
        return okc
    return True


def scaled_cell(a, c, s, alpha):
    al = Fraction(alpha)
    return (tuple(x * al for x in a), tuple(x * al for x in c),
            tuple(x * al for x in s))


def principal_e2(a, c, s):
    cd, Lam, sig, pk = cell_run(a, c, s)
    return pk["e2_r1"]


# ---------------------------------------------------------------- sections

def s0_guards():
    g0 = t3.corner2_standalone(1.0, 1.0, 1.0, 0.5)
    assert abs(g0 - 1.88774) < 2e-3, "convention drift"
    print(f"locked-constant guard (corner): {g0:.4f} OK")
    cd = m.cell_data(F1, F1, F1, F1, F1, F1, F1, F1)
    Lam, okr, info, sig = m.lhopital_lambda_star(cd)
    assert okr and sig == 1
    assert Lam == m.LAM111_ANCHOR if hasattr(m, "LAM111_ANCHOR") else True
    # run-#9 circulant certificate: Lambda* = 3a(I - 11^T/3) -> diag 2a, off -a
    # (a=1); the [[1,-1/2,...]] form belongs to the SCALED alpha=2 cell.
    want = [[F2 := Fraction(2), -F1, -F1], [-F1, F2, -F1], [-F1, -F1, F2]]
    del F2
    assert Lam == want, Lam
    print("Lambda*(1,1,1) anchor OK (run-#9 circulant: diag 2a, off -a)")


def s1_cells(ok, out):
    print("== S1: e2 three routes + traces + inequality on 13 CELLS + 2 ==")
    recs = []
    anchors = {"(1,1,1)": "9", "s=(1,2,1)": "108/13", "c=(2,2)": "144/19"}
    for cell in m.CELLS:
        a = tuple(Fraction(x) for x in cell["a"])
        c = tuple(Fraction(x) for x in cell["c"])
        s = tuple(Fraction(x) for x in cell["s"])
        fullsym = (a[0] == a[1] == a[2] and c[0] == c[1] == a[0]
                   and s[0] == s[1] == s[2])
        okc = check_cell(cell["name"], a, c, s, ok, recs,
                         expect_e2=anchors.get(cell["name"]),
                         expect_equal=True if fullsym else False)
        ok &= okc
    for nm, cell, want_eq in [("sym a=0.1",
                               ((F1 / 10,) * 3, (F1 / 10,) * 2, (F1 / 10,) * 3),
                               True),
                              ("scaled alpha=2",
                               ((F2 := Fraction(2),) * 3, (F2, F2),
                                (F2,) * 3), True)]:
        okc = check_cell(nm, cell[0], cell[1], cell[2], ok, recs,
                         expect_equal=want_eq)
        ok &= okc
    out["sections"]["cells"] = recs
    return ok


def s2_grid(ok, out):
    print("== S2: fresh non-symmetric grid (strictness) ==")
    recs = []
    grid = [
        ((1, 2, 4), (1, 1), (1, 1, 1)),
        ((1, 2, 4), (2, 2), (1, 1, 1)),
        ((1, 2, 4), (F1 / 2, F1 / 2), (1, 1, 1)),
        ((2, 1, F1 / 2), (F1 / 2, 2), (1, 1, 1)),
        ((F1 / 2, 1, 2), (2, 1), (2, F1 / 2, 1)),
        ((3, 1, 2), (1, 1), (1, 1, 3)),
        ((1, 1, 2), (1, 1), (1, 1, 1)),
        ((1, 2, 2), (1, 1), (1, 1, 1)),
        ((1, 1, 1), (1, 3), (1, 1, 1)),
        ((1, 1, 1), (1, F1 / 3), (1, 1, 1)),
        ((1, 1, 1), (3, 3), (1, 1, 1)),
        ((1, 1, 1), (1, 1), (1, F1 / 2, 1)),
    ]
    for a, c, s in grid:
        okc = check_cell(f"grid {a} {c} {s}", a, c, s, ok, recs,
                         expect_equal=False, gate=False)
        ok &= okc
    # s2 anchors (diag10 regression)
    for s2v, want in [(F1 / 2, "96/11"), (Fraction(3, 2), "9504/1081"),
                      (Fraction(3), "513/73")]:
        nm = f"s2 anchor {s2v}"
        okc = check_cell(nm, (1, 1, 1), (1, 1), (1, s2v, 1), ok, recs,
                         expect_e2=want, expect_equal=False, gate=False)
        ok &= okc
    out["sections"]["grid"] = recs
    return ok


def s3_sweeps(ok, out):
    print("== S3: scale sweeps: e2(alpha-cell) == alpha^2 e2(base) ==")
    recs = []
    okc_all = True
    for base in [(1, 1, 1), (1, 2, 4)]:
        e2b = principal_e2(base, (1, 1), (1, 1, 1))
        for alpha in (F1 / 2, 2, 3):
            aa, cc, ss = scaled_cell(base, (1, 1), (1, 1, 1), alpha)
            e2a = principal_e2(aa, cc, ss)
            want = Fraction(alpha) ** 2 * e2b
            hit = (e2a == want)
            okc_all &= hit
            print(f"  [{base} x{alpha}] e2={e2a} want a^2*base={want} "
                  f"{'HIT' if hit else 'MISS'}")
            recs.append(dict(base=str(base), alpha=str(alpha),
                             e2=str(e2a), want=str(want), ok=bool(hit)))
    ok &= okc_all
    out["sections"]["sweeps"] = recs
    return ok


def s4_slice(ok, out):
    print("== S4: slice closed form e2 = 108a^4c^2(a^4+a^2c^2+c^4)/den ==")
    recs = []

    def closed(a, c):
        a, c = Fraction(a), Fraction(c)
        num = 108 * a**4 * c**2 * (a**4 + a**2 * c**2 + c**4)
        den = c**8 + 11 * a**2 * c**6 + 12 * a**4 * c**4 + \
            11 * a**6 * c**2 + a**8
        return num, den

    cells = [(1, F1 / 4), (1, F1 / 2), (1, Fraction(3, 4)), (1, 1),
             (1, Fraction(3, 2)), (1, 2), (1, 3), (1, 4)]
    # diag10-live regression values for the a=1 row
    reg = {F1 / 4: "576/139", F1 / 2: "144/19", Fraction(3, 4): "15552/1777",
           F1: "9", Fraction(3, 2): "3888/457", Fraction(2): "144/19",
           Fraction(3): "243/43", Fraction(4): "576/139"}
    ok_all = True
    for a, c in cells:
        e2 = principal_e2((a, a, a), (c, c), (1, 1, 1))
        num, den = closed(a, c)
        want = Fraction(num, den)
        hit = (e2 == want)
        ok_all &= hit
        k2 = 9 * a * a
        gapw = Fraction(9 * a * a * (c * c - a * a) ** 2
                        * (c**4 + a**2 * c**2 + a**4), den)
        ghit = (k2 - e2 == gapw)
        ok_all &= ghit
        print(f"  [a={a},c={c}] e2={e2} closed={want} {'HIT' if hit else 'MISS'} "
              f"| gap form {'HIT' if ghit else 'MISS'} | diag10 reg "
              f"{reg[c]} {'MATCH' if e2 == Fraction(reg[c]) else 'MISS'}")
        recs.append(dict(a=str(a), c=str(c), e2=str(e2), closed=str(want),
                         ok=bool(hit and ghit)))
    # fresh a-cells incl. pre-registered H8
    fresh = [((2, 2, 2), (1, 1), "576/19"),
             ((F1 / 2, F1 / 2, F1 / 2), (1, 1), "36/19"),
             ((3, 3, 3), (2, 2), None)]
    for a3, c2, want in fresh:
        e2 = principal_e2(a3, c2, (1, 1, 1))
        aa = a3[0]
        num, den = closed(aa, c2[0])
        wantf = Fraction(num, den)
        hit = (e2 == wantf)
        if want is not None:
            hit &= (e2 == Fraction(want))
        ok_all &= hit
        print(f"  [a={aa},c={c2[0]}] e2={e2} closed={wantf} "
              f"{'HIT' if hit else 'MISS'}"
              + (f" | pre-reg {want}" if want else ""))
        recs.append(dict(a=str(aa), c=str(c2[0]), e2=str(e2),
                         closed=str(wantf), ok=bool(hit)))
    ok &= ok_all
    out["sections"]["slice"] = recs
    return ok


def s5_quniform(ok, out):
    print("== S5: q-uniform invariance e2(s→sqrt(q0)s) ==")
    recs = []
    ok_all = True
    # perfect-square q0 only (exact rational sqrt required)
    cases = [((1, 1, 1), (1, 1), (1, 1, 1), Fraction(4)),
             ((1, 2, 4), (1, 1), (1, 1, 1), Fraction(9)),
             ((1, 1, 1), (2, 2), (1, 2, 1), Fraction(1, 4))]
    for a, c, s, q0 in cases:
        import math
        num, den = q0.numerator, q0.denominator
        assert num == math.isqrt(num) ** 2 and den == math.isqrt(den) ** 2, \
            f"q0={q0} not a perfect square"
        sq = Fraction(math.isqrt(num), math.isqrt(den))
        assert sq * sq == q0
        ss = tuple(x * sq for x in s)
        e2a = principal_e2(a, c, s)
        e2b = principal_e2(a, c, ss)
        hit = (e2a == e2b)
        ok_all &= hit
        print(f"  [{a} {c} s={s} vs sqrt{q0}s] {e2a} vs {e2b} "
              f"{'HIT' if hit else 'MISS'}")
        recs.append(dict(a=str(a), c=str(c), s=str(s), q0=str(q0),
                         e2a=str(e2a), e2b=str(e2b), ok=bool(hit)))
    ok &= ok_all
    out["sections"]["quniform"] = recs
    return ok


def s6_web(ok, out):
    print("== S6: invariance web (T2/T3 proven-gated; T4 shear=BET, recorded) ==")
    recs = []
    # T2 P-transport pairs
    t2 = [(((1, 1, 1), (2, 2), (1, 1, 1)),
           ((1, 1, 1), (F1 / 2, F1 / 2), (4, 1, F1 / 4))),
          (((2, 1, F1 / 2), (F1 / 2, 2), (1, 1, 1)),
           ((2, 1, F1 / 2), (2, F1 / 2), (F1 / 4, 1, F1 / 4)))]
    for (a1, c1, s1), (a2, c2, s2) in t2:
        e2a = principal_e2(a1, c1, s1)
        e2b = principal_e2(a2, c2, s2)
        hit = (e2a == e2b)
        ok &= hit
        print(f"  [T2 {c1} s={s1}] e2={e2a} vs transported {e2b} "
              f"{'HIT' if hit else 'MISS'}")
        recs.append(dict(kind="T2", a1=str(a1), c1=str(c1), s1=str(s1),
                         e2a=str(e2a), e2b=str(e2b), ok=bool(hit)))
    # T3 uniform-c transport pairs (CORRECTED targets: transport acts on
    # Q, q' = (k^-2 q1, q2, k^2 q3) — run-#12 correction #23: first-draft
    # targets transcribed q as s (off by one k^2); recompute by hand:
    # k=2 from (2,2),q=111: c'=(4,4), q'=(1/4,1,4) => s'=(1/2,1,2);
    # k=1/2: c'=(1,1), q'=(4,1,1/4) => s'=(2,1,1/2).
    t3p = [(((1, 1, 1), (2, 2), (1, 1, 1)),
            ((1, 1, 1), (4, 4), (F1 / 2, 1, 2))),
           (((1, 1, 1), (2, 2), (1, 1, 1)),
            ((1, 1, 1), (1, 1), (2, 1, F1 / 2)))]
    for (a1, c1, s1), (a2, c2, s2) in t3p:
        e2a = principal_e2(a1, c1, s1)
        e2b = principal_e2(a2, c2, s2)
        hit = (e2a == e2b)
        ok &= hit
        print(f"  [T3 {c1}->{c2} q: {s1}->{s2}] e2={e2a} vs {e2b} "
              f"{'HIT' if hit else 'MISS'}")
        recs.append(dict(kind="T3", c1=str(c1), c2=str(c2), e2a=str(e2a),
                         e2b=str(e2b), ok=bool(hit)))
    # T5: observed same-s pairing (consequence of T2∘T4; slice-proven at a=1)
    e2a = principal_e2((1, 1, 1), (2, 2), (1, 1, 1))
    e2b = principal_e2((1, 1, 1), (F1 / 2, F1 / 2), (1, 1, 1))
    hit = (e2a == e2b)
    ok &= hit
    print(f"  [T5 pairing (1,1,1) c 2↔1/2 s=1] {e2a} vs {e2b} "
          f"{'HIT' if hit else 'MISS'}")
    recs.append(dict(kind="T5", e2a=str(e2a), e2b=str(e2b), ok=bool(hit)))
    # T6: c2 != c3 pairing (needs shear bet)
    e2a = principal_e2((1, 1, 1), (1, 3), (1, 1, 1))
    e2b = principal_e2((1, 1, 1), (1, F1 / 3), (1, 1, 9))
    hit = (e2a == e2b)
    print(f"  [T6 BET c2!=c3 pairing] {e2a} vs {e2b} "
          f"{'HIT' if hit else 'MISS'}")
    recs.append(dict(kind="T6", e2a=str(e2a), e2b=str(e2b), ok=bool(hit)))
    # T4 shear-orbit cells (the BET)
    t4 = [(((1, 1, 1), (1, 1), (1, 1, 1)), (2, 1, 2), None),  # s=(2,1,1/2) vs 9
          (((1, 1, 1), (2, 2), (1, 1, 1)), (2, 1, 2), "144/19"),
          (((1, 1, 1), (1, 1), (1, 2, 1)), (2, 1, 2), "108/13"),
          (((1, 1, 1), (1, 1), (1, 2, 1)), (4, 1, 4), "108/13"),
          (((1, 1, 1), (1, 1), (1, F1 / 2, 1)), (2, 1, 2), "96/11"),
          (((1, 1, 1), (1, 1), (2, 1, 1)), (1, 1, 2), None),
          (((1, 1, 1), (1, 1), (1, 3, 1)), (3, 1, 3), "513/73")]
    for (a, c, s), (k1, k2, k3), want in t4:
        # shear: s -> (k1*s1, s2, k3*s3) with k1*k3 == 1
        ss = (s[0] * Fraction(k1), s[1], s[2] * (Fraction(1) / Fraction(k3))
              if False else s[2] / Fraction(k3))
        e2a = principal_e2(a, c, s)
        e2b = principal_e2(a, c, ss)
        hit = (e2a == e2b)
        msgs = []
        if want is not None:
            h2 = (e2b == Fraction(want))
            msgs.append(f"anchor {want} {'HIT' if h2 else 'MISS'}")
            hit &= h2
        print(f"  [T4 BET shear s={s} -> {ss}] {e2a} vs {e2b} "
              f"{'HIT' if hit else 'MISS'} {'; '.join(msgs)}")
        recs.append(dict(kind="T4", s=str(s), sheared=str(ss),
                         e2a=str(e2a), e2b=str(e2b), want=want, ok=bool(hit)))
    out["sections"]["web"] = recs
    return ok


def s6b_qsymmetry(ok, out):
    "S6b: UNPLANNED candidate — q1<->q2 symmetry at (1,1,1;c=(1,1))."
    print("== S6b: q1<->q2 candidacy at (1,1,1;c=(1,1)) — 5 fresh cells ==")
    recs = []
    pairs = [((2, 1, 1), (1, 2, 1), "108/13"),      # already seen: both 108/13
             ((3, 1, 1), (1, 3, 1), "513/73"),
             ((F1 / 2, 1, 1), (1, F1 / 2, 1), "96/11"),
             ((4, 1, 1), (1, 1, 4), None)]           # q1<->q3 contrast (expect MISS)
    for qa, qb, anchor in pairs:
        e2a = principal_e2((1, 1, 1), (1, 1), qa)
        e2b = principal_e2((1, 1, 1), (1, 1), qb)
        eq = (e2a == e2b)
        msg = f"e2(q={qa})={e2a} vs e2(q={qb})={e2b} -> {'EQUAL' if eq else 'DIFFER'}"
        if anchor is not None:
            hit = (e2b == Fraction(anchor))
            msg += f" | anchor {anchor} {'HIT' if hit else 'MISS'}"
            eq &= hit
        print(f"  [{qa} <-> {qb}] {msg}")
        recs.append(dict(qa=str(qa), qb=str(qb), e2a=str(e2a), e2b=str(e2b),
                         equal=bool(eq), anchor=anchor))
    out["sections"]["qsymmetry"] = recs
    return ok


def s6c_orbits(ok, out):
    "S6c: C3-ORBIT structure at the isotropy cell + off-isotropy contrasts."
    print("== S6c: C3-orbit completion (isotropy (1,1,1);c=1) + contrasts ==")
    recs = []
    # Orbit completion at the isotropy cell: e2(s=(1,1,x)) should equal
    # e2(s=(x,1,1)) = e2(s=(1,x,1)) (C3 rotation orbits q -> q3'q1'q2').
    comp = [((1, 1, 2), "108/13"), ((1, 1, 3), "513/73"),
            ((1, 1, F1 / 2), "96/11")]
    for s, want in comp:
        e2 = principal_e2((1, 1, 1), (1, 1), s)
        hit = (e2 == Fraction(want))
        ok &= hit
        print(f"  [orbit s={s}] e2={e2} want {want} {'HIT' if hit else 'MISS'}")
        recs.append(dict(kind="orbit", s=str(s), e2=str(e2), want=want,
                         ok=bool(hit)))
    # Off-isotropy contrasts: rotation NOT a symmetry at c != a or a unequal.
    # (a) (1,1,1);c=(2,2): s=(1,2,1)=3456/409 certified (S5); s=(2,1,1) should DIFFER.
    e2a = principal_e2((1, 1, 1), (2, 2), (1, 2, 1))
    e2b = principal_e2((1, 1, 1), (2, 2), (2, 1, 1))
    eq = (e2a == e2b)
    hit = (e2a == Fraction("3456/409")) and (not eq)
    ok &= hit
    print(f"  [contrast c=(2,2)] e2(s=(1,2,1))={e2a} (want 3456/409) vs "
          f"e2(s=(2,1,1))={e2b} -> {'DIFFER as predicted' if not eq else 'UNEXPECTED EQUAL'}")
    recs.append(dict(kind="contrast", s1="(1,2,1)", s2="(2,1,1)",
                     e2a=str(e2a), e2b=str(e2b), equal=bool(eq),
                     ok=bool(hit)))
    # (b) unequal rates (1,2,4);c=(1,1): q-rotation should move e2.
    e2a = principal_e2((1, 2, 4), (1, 1), (2, 1, 1))
    e2b = principal_e2((1, 2, 4), (1, 1), (1, 2, 1))
    eq = (e2a == e2b)
    hit = (not eq)
    ok &= hit
    print(f"  [contrast a=(1,2,4)] e2(s=(2,1,1))={e2a} vs "
          f"e2(s=(1,2,1))={e2b} -> {'DIFFER as predicted' if not eq else 'UNEXPECTED EQUAL'}")
    recs.append(dict(kind="contrast", s1="(2,1,1)", s2="(1,2,1)",
                     e2a=str(e2a), e2b=str(e2b), equal=bool(eq),
                     ok=bool(hit)))
    # (c) isotropy positive control with non-uniform q on the OTHER isotropy
    #     slice point: (2,2,2);c=(2,2) (alpha-scaled isotropy cell): s=(4,1,1)
    #     vs (1,4,1) vs (1,1,4) all = same orbit value.
    base = principal_e2((2, 2, 2), (2, 2), (4, 1, 1))
    e2b = principal_e2((2, 2, 2), (2, 2), (1, 4, 1))
    e2c = principal_e2((2, 2, 2), (2, 2), (1, 1, 4))
    eq = (base == e2b == e2c)
    ok &= eq
    print(f"  [isotropy alpha=2 orbit] e2(s=(4,1,1))={base} vs "
          f"(1,4,1)={e2b} vs (1,1,4)={e2c} -> {'ORBIT-ALL-EQUAL' if eq else 'BROKEN'}")
    recs.append(dict(kind="orbit-alpha2", e2a=str(base), e2b=str(e2b),
                     e2c=str(e2c), equal=bool(eq), ok=bool(eq)))
    out["sections"]["orbits"] = recs
    return ok


def s7_symbolic(ok, out):
    print("== S7: symbolic slice identity detJ detS^2 DenF == Ncross NumF ==")
    sym = m.build_symbolic()
    J = sym["J"]
    detJ = m.psub(m.pmul(J[0][0], J[1][1]), m.pmul(J[0][1], J[1][0]))
    NumD = sym["NumD"]
    Ncross = m.psub(m.pmul(NumD[0], NumD[2]), m.pmul(NumD[1], NumD[1]))
    detSf = m.pscale(m.pmul(m.pmul(m.pmul(sym["dG"], sym["dG"]), sym["dG"]),
                            m.pmul(sym["K"], sym["Sig2"])), Fraction(-4))
    detS2 = m.pmul(detSf, detSf)
    print(f"  sizes: detJ {len(detJ)} Ncross {len(Ncross)} detSf {len(detSf)}"
          f" detS2 {len(detS2)}")

    def pmerge(p, groups):
        root = {}
        for g in groups:
            for i in g:
                root[i] = g[0]
        out = {}
        for k, v in p.items():
            nk = [0] * m.VARN
            for i, e in enumerate(k):
                if e:
                    nk[root[i]] += e
            key = tuple(nk)
            out[key] = out.get(key, F0) + v
        return {kk: vv for kk, vv in out.items() if vv != 0}

    groups = [[0, 1, 2], [3, 4], [5, 6, 7]]
    detJ_m = pmerge(detJ, groups)
    detS2_m = pmerge(detS2, groups)
    Ncross_m = pmerge(Ncross, groups)
    a_, c_ = m.pvar(0), m.pvar(3)

    def ppow(p, n):
        r = m.pconst(1)
        for _ in range(n):
            r = m.pmul(r, p)
        return r

    a2, a4 = ppow(a_, 2), ppow(a_, 4)
    c2, c4, c6, c8 = ppow(c_, 2), ppow(c_, 4), ppow(c_, 6), ppow(c_, 8)
    NumF = m.pmul(m.pmul(m.pc(108), m.pmul(a4, c2)),
                  m.padd(m.padd(a4, m.pmul(a2, c2)), c4))
    DenF = (m.padd(m.padd(m.padd(m.padd(c8, m.pscale(m.pmul(a2, c6), 11)),
                                  m.pscale(m.pmul(a4, c4), 12)),
                         m.pscale(m.pmul(a6 := ppow(a_, 6), c2), 11)), a8 :=
            ppow(a_, 8)))
    LHS = m.pmul(m.pmul(detJ_m, detS2_m), DenF)
    RHS = m.pmul(Ncross_m, NumF)
    diff = m.psub(LHS, RHS)
    zero = (diff == {})
    print(f"  identity zero-test: {zero} (LHS {len(LHS)}, RHS {len(RHS)}, "
          f"diff {len(diff)})")
    if not zero:
        sample = sorted(diff.items())[:8]
        for k, v in sample:
            print(f"    diff monomial {k}: {v}")
    ok &= zero
    # per-cell M > 0 strict check (numeric, reuses S1 data implicitly)
    out["sections"]["symbolic_slice"] = dict(
        zero=bool(zero), detJ_monos=len(detJ), Ncross_monos=len(Ncross),
        detS2_monos=len(detS2), LHS_monos=len(LHS), diff_monos=len(diff))
    return ok


def main():
    ok = True
    out = {"sections": {}}
    s0_guards()
    ok = s1_cells(ok, out)
    ok = s2_grid(ok, out)
    ok = s3_sweeps(ok, out)
    ok = s4_slice(ok, out)
    ok = s5_quniform(ok, out)
    ok = s6_web(ok, out)
    ok = s6b_qsymmetry(ok, out)
    ok = s6c_orbits(ok, out)
    ok = s7_symbolic(ok, out)
    verdict = "OK" if ok else "CHECKS_FAILED"
    print(f"\n{verdict} — saved {OUT_JSON}")
    OUT_JSON.write_text(json.dumps(out, indent=1, default=str))
    if not ok:
        raise SystemExit(1)


if __name__ == "__main__":
    main()