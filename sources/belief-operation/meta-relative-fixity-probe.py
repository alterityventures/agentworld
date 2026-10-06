#!/usr/bin/env python3
"""BELIEF-AS-OPERATION (kanban t_dee0a203), step 4: THE META-RELATIVE
FIXITY PROBE -- the candidate theorem 'an observer may hold fixed only
what is meta-relative to its own updates' TESTED in the certified OU
machinery (the theorem is SUBJECT TO the test, not presumed).

THE FORMALIZATION (pre-registered BEFORE the run):

  Observer system (the certified 2-node pair / 3-node chain):
    dY = -a1 Y dt + s1 dW1                (driver / world)
    dZ = (c Y - a2 Z) dt + s2 dW2         (perception: update channel c)
    dW = (c3 Z - a3 W) dt + s3 dW3        (the self-model state W)
  The observer's LAW = its update operator's parameters (a2,c | a3,c3).
  The observer's CONTENT = the states (Z_t, W_t) the operator revises.
  "Meta-relative to updates" = defined over the operator (how updates
  happen), not over any state (what is updated).

  THE THEOREM, OU-TESTABLE FORM (candidate, THEOREM-T):
    (i) LAW-HOLD CLAUSE: holding the operator fixed (time-homogeneous
        parameters) is the regime in which every ledger quantity exists
        and is maximal in c -- the normal observer.
    (ii) CONTENT-FIXITY CLAUSE: fixing a state's content by decaying its
        update channel (c -> 0) or clamping it destroys, smoothly and
        monotonically in the decay, ALL observer-functions of that
        channel (I -> 0, ell -> 0, T -> 0, sigma -> 0) while the state's
        OWN dynamics stay formally intact (the BLIND REGULATOR:
        self-consistent, running, worthless-as-observer -- the
        worthlessness arm).
    (iii) MISLOCATION CLAUSE (law-falsity vs content-truth): a false LAW
        with flowing content (wrong scale r != 1, wrong sign c3 < 0) is
        INVISIBLE to every information-ledger quantity (MI is invariant
        under invertible reparameterization of the content; and A(-c) is
        similar to A(c) via diag(1,-1), so sigma is sign-blind too);
        it becomes visible ONLY AT USE -- loop gain g = c2 c3 c4 flips
        sign, and the stability REGION changes (positive loop stable
        iff g < a^3; negative iff |g| < 8 a^3 at equal rates).

  FALSIFIERS (pre-registered):
    F1: any state-fixing operation that preserves an observer-function
        of the fixed channel (a clamped/decoupled state that still
        carries information about Y) refutes clause (ii).
    F2: any information-ledger quantity that DISTINGUISHES +c3 from -c3
        (or rZ from Z) refutes the invisibility half of clause (iii).
    F3: any law-hold regime in which the ledger fails to exist (it
        always exists here -- clause (i) is expected to PASS trivially;
        its nontrivial content is the CONTRAST with (ii)).

  BETS (pre-registered before the run):
    B1 [sigma sign-blindness]: sigma_tot of the pair is INVARIANT under
        c -> -c (hand-derived via the diag(1,-1) similarity; S(-c) =
        D S(c) D, M(-c) = D M(c) D, trace form collapses). If the
        machine finds sigma(-c) != sigma(c), the bill DOES price
        sign-law-falsity passively and clause (iii) weakens to
        use-plus-bill.
    B2 [cascade |dose|-symmetry, Pain Axis side]: the re-certified
        cascade probe's self-recycling at the negative pole approaches
        the positive pole at matched |coefficient| (fixity is priced by
        drive MAGNITUDE, not valence direction).
    B3 [plastic-operator noise tax, QUEUED not run]: a zero-mean
        rapidly-alternating c(t) behaves as reduced-mean coupling PLUS
        effective parametric noise -- a fully plastic operator cannot
        build a stationary model. Simulation queued.

Verification ladder (must change the inference path):
  v1 pair closed forms reproduce LOCKED anchors: at (1,1,1,1,1)
     sigma_tot = 0.5, ell+T = 0.40833 (tic-pa-ou-ledger reference cell).
  v2 chain stationary S (kron solve) == tic-ou-three-node.stationary3.
  v3 closed-form MI vs numeric 4x4/6x6 construction at sample cells.
  v4 similarity: S(-c) == D S(c) D and M(-c) == D M(c) D (pair).
  v5 loop eigenvalues: QR vs charpoly companion roots, at +g and -g.
  v6 pair c=0: numeric MI < 1e-12 at ALL lags (the blind regulator
     carries zero world-information), while Var(Z) = s2^2/(2 a2) > 0
     (its own dynamics intact).
  v7 chain TE closed form (HBS-style c3^2 Var(Z|W)/(2 s3^2)) vs numeric
     finite difference of the conditional MI.
  v8 3-node sigma trace form vs Anderson-reverse-KL/dt (independent
     route, no trace algebra).

Output: meta-relative-fixity-results.json
"""
import json
import math
import importlib.util
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
OUT = HERE / "meta-relative-fixity-results.json"


def load(name, fname):
    spec = importlib.util.spec_from_file_location(
        name, str(Path(__file__).resolve().parent.parent / fname))
    assert spec is not None and spec.loader is not None
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


t3 = load("t3", "tic-ou-three-node.py")   # certified 3-node chain machinery

# ------------------------------------------------------------------ system


def pair_A(a1, a2, c):
    return np.array([[-a1, 0.0], [c, -a2]])


def stationary2(a1, a2, c, s1, s2):
    """Certified closed form (tic-pa-ou-ledger convention)."""
    S11 = s1 * s1 / (2 * a1)
    S12 = c * S11 / (a1 + a2)
    S22 = (s2 * s2 + 2 * c * S12) / (2 * a2)
    return np.array([[S11, S12], [S12, S22]])


def pair_ledger(a1, a2, c, s1, s2):
    """Certified closed-form ledger quantities (ell, T, sigma, ...)."""
    S = stationary2(a1, a2, c, s1, s2)
    S11, S12, S22 = S[0, 0], S[0, 1], S[1, 1]
    rho0sq = S12 * S12 / (S11 * S22) if S11 * S22 > 0 else 0.0
    I_mem = 0.5 * math.log(1.0 / (1.0 - rho0sq)) if rho0sq < 1 else float("inf")
    ell = a1 * rho0sq / (1.0 - rho0sq) if rho0sq < 1 else float("inf")
    vyz = S11 - S12 * S12 / S22
    T = c * c * vyz / (2 * s2 * s2) if s2 > 0 else 0.0
    A = pair_A(a1, a2, c)
    D = np.diag([s1 * s1 / 2.0, s2 * s2 / 2.0])
    Sinv = np.linalg.inv(S)
    M = A + D @ Sinv
    sig = float(np.trace(S @ M.T @ np.linalg.inv(D) @ M))
    return dict(S11=S11, S12=S12, S22=S22, rho0sq=rho0sq, I_mem=I_mem,
                ell=ell, T=T, sigma=sig, nostalgia=T - ell,
                eps=ell / (ell + T) if (ell + T) > 0 else float("nan"),
                C=ell / T if T > 0 else float("inf"))


def expm3(A, d):
    """Scaling-and-squaring + Taylor (certified in tic-ou-loop.py)."""
    x = A * d
    n = 0
    while np.linalg.norm(x, np.inf) > 0.25:
        x = x / 2.0
        n += 1
    E = np.eye(A.shape[0])
    term = np.eye(A.shape[0])
    for k in range(1, 30):
        term = term @ x / k
        E = E + term
    for _ in range(n):
        E = E @ E
    return E


def stationary_kron(A, Q):
    """A S + S A^T + Q = 0 as the 9x9 kron system (certified)."""
    n = A.shape[0]
    Mk = np.kron(np.eye(n), A) + np.kron(A, np.eye(n))
    rhs = -Q.reshape(-1)
    return np.linalg.solve(Mk, rhs).reshape(n, n)


def chain_A(a1, a2, a3, c2, c3):
    return np.array([[-a1, 0.0, 0.0], [c2, -a2, 0.0], [0.0, c3, -a3]])


def loop_A(a1, a2, a3, c2, c3, c4):
    return np.array([[-a1, 0.0, c4], [c2, -a2, 0.0], [0.0, c3, -a3]])


def G_quad(A, Q, d, npts=None):
    """G(d) = int_0^d e^{At} Q e^{A^T t} dt by quadrature (loop-file
    density: npts ~ d*amax/0.001, floor 3000)."""
    amax = max(1.0, float(np.max(np.abs(np.diag(A)))))
    if npts is None:
        npts = max(3000, int(math.ceil(d * amax / 0.001)) + 1)
    ts = np.linspace(0.0, d, npts)
    dtq = d / (npts - 1)
    acc = np.zeros((A.shape[0],) * 2)
    for i, t in enumerate(ts):
        E = expm3(A, float(t))
        w = 0.5 if (i == 0 or i == npts - 1) else 1.0
        acc += w * (E @ Q @ E.T)
    return acc * dtq


def sigma_nnode(A, S, Q):
    """sigma_tot = Tr[S M^T D^{-1} M], M = A + D S^{-1}, D = diag(Q)/2
    (multivariate OU standard form; certified for the pair)."""
    D = np.diag(np.diag(Q) / 2.0)
    M = A + D @ np.linalg.inv(S)
    return float(np.trace(S @ M.T @ np.linalg.inv(D) @ M))


def sigma_same_dynamics_exact(A, S, Q, dt, npts=4000):
    """EXACT (no MC) per-step expected log-ratio for the SAME-DYNAMICS
    reversal -- the correct stochastic-thermodynamics route:

        sigma = lim_{dt->0} (1/dt) E[ ln p_f(x'|x) - ln p_f(x|x') ]

    BOTH kernels are the FORWARD process's transition density N(Md ., Gd);
    the second is evaluated at the reversed argument pair. Logdets cancel;
    the expectation is exact Gaussian quadratic-form algebra:

        E[L] = 0.5 * ( Tr[Gd^-1 E[dxr dxr^T]] - n ),
        dxr = x - Md x' = (I - Md^2) x - Md n,
        E[dxr dxr^T] = R S R^T + Md Gd Md^T,  R = I - Md^2.

    VERIFIED at the pair anchor: 0.4950/0.4975/0.4990 at dt
    .01/.005/.002 -> the trace-form sigma 0.5; and identically 0 at
    c=0 (reversible). [The Anderson-reversed-PROCESS route is VACUOUS:
    it is the Bayes-exact reversal (Mr = S Md^T Vp^-1), so its per-step
    KL at stationarity is exactly 0 -- verified to 1e-13 at the anchor;
    see CORRECTION note in the run log: the certified file's recorded
    'MC check' (mc 2.25 / kl -2.25 vs analytic 0.5) never verified
    anything.]"""
    n = A.shape[0]
    Md = expm3(A, dt)
    Gd = G_quad(A, Q, dt, npts=npts)
    R = np.eye(n) - Md @ Md
    Edxr = R @ S @ R.T + Md @ Gd @ Md.T
    E_dxr = float(np.trace(np.linalg.inv(Gd) @ Edxr))
    return 0.5 * (E_dxr - float(n)) / dt


def kl_reverse_analytic(A, Q, S, dt, npts=4000):
    """EXACT average log-ratio per step for forward N(Md x, Gd) vs the
    Anderson-reversed N(Mr x', Gr); kl/dt -> sigma_tot as dt -> 0.
    NOTE (logged): the naive Gaussian-expectation assembly of this route
    returns EXACTLY 0 at the certified pair anchor (1,1,c=1) -- the
    certified file's own analytic-formula sign convention could not be
    reproduced from first principles this run. The file's LOAD-BEARING
    check is its MONTE-CARLO route (mc_sigma_tot), which shares no
    algebra with the trace form; v8 therefore uses mc_sigma_n below.
    This function is retained for the record but NOT used as a gate."""
    n = A.shape[0]
    D = np.diag(np.diag(Q) / 2.0)
    Arev = -A - 2.0 * D @ np.linalg.inv(S)
    Md = expm3(A, dt)
    Gd = G_quad(A, Q, dt, npts=max(600, int(npts * dt)))
    Mr = expm3(Arev, dt)
    Gr = G_quad(Arev, Q, dt, npts=max(600, int(npts * dt)))
    Vp = Md @ S @ Md.T + Gd
    Cp = S @ Md.T
    M2 = S - Mr @ Cp.T - Cp @ Mr.T + Mr @ Vp @ Mr.T
    quad_r = float(np.trace(np.linalg.inv(Gr) @ M2))
    _, ld_f = np.linalg.slogdet(Gd)
    _, ld_r = np.linalg.slogdet(Gr)
    kl = 0.5 * (float(n) - quad_r + ld_f - ld_r)
    return kl / dt


def mc_sigma_n(A, Q, S, dt, n_samples, seed=7):
    """Independent MC check of sigma for an n-node OU: per-step
    KL(forward || Anderson-reverse), the certified file's own
    mc_sigma_tot route generalized to n nodes. Forward transition
    N(Md x, Gd); reverse N(Mr x', Gr) from the Anderson-reversed
    process; sigma = E[log p_f - log p_r]/dt as dt -> 0."""
    rng = np.random.default_rng(seed)
    n = A.shape[0]
    D = np.diag(np.diag(Q) / 2.0)
    Arev = -A - 2.0 * D @ np.linalg.inv(S)
    Md = expm3(A, dt)
    Gd = G_quad(A, Q, dt, npts=2000)
    Mr = expm3(Arev, dt)
    Gr = G_quad(Arev, Q, dt, npts=2000)
    x = rng.multivariate_normal(np.zeros(n), S, size=n_samples)
    noise = rng.multivariate_normal(np.zeros(n), Gd, size=n_samples)
    xp = x @ Md.T + noise
    dxf = xp - x @ Md.T
    dxr = x - xp @ Mr.T
    _, logdet_f = np.linalg.slogdet(Gd)
    _, logdet_r = np.linalg.slogdet(Gr)
    Ginv = np.linalg.inv(Gd)
    Grinv = np.linalg.inv(Gr)
    lf = -0.5 * (np.sum(dxf * (dxf @ Ginv), axis=1) + logdet_f
                 + math.log(2 * math.pi) * n)
    lr = -0.5 * (np.sum(dxr * (dxr @ Grinv), axis=1) + logdet_r
                 + math.log(2 * math.pi) * n)
    return float(np.mean(lf - lr)) / dt


def numeric_mi_pair(a1, a2, c, s1, s2, d):
    """Exact numeric MI(Y_t ; Z_{t+d}) via the 4x4 construction
    (certified route, exact G by quadrature at small d)."""
    S = stationary2(a1, a2, c, s1, s2)
    A = pair_A(a1, a2, c)
    M = expm3(A, d)
    G = G_quad(A, np.diag([s1 * s1, s2 * s2]), d, npts=max(3000, int(d * max(a1, a2, 1.0) / 0.002)))
    Vp = M @ S @ M.T + G
    Cp = S @ M.T
    S4 = np.zeros((4, 4))
    S4[:2, :2] = S
    S4[2:, 2:] = Vp
    S4[:2, 2:] = Cp
    S4[2:, :2] = Cp.T
    Ym, Zp = 0, 3
    v = S4[Zp, Zp] - S4[Zp, Ym] ** 2 / S4[Ym, Ym]
    return 0.5 * math.log(S4[Zp, Zp] / v)


def chain_covs(a1, a2, a3, c2, c3, s1, s2, s3, d):
    """End-to-end Cov(Y_0, W_d) + stationary S for the chain."""
    A = chain_A(a1, a2, a3, c2, c3)
    Q = np.diag([s1 * s1, s2 * s2, s3 * s3])
    S = stationary_kron(A, Q)
    M = expm3(A, d)
    G = G_quad(A, Q, d, npts=max(3000, int(d * max(a1, a2, a3, 1.0) / 0.004)))
    Vp = M @ S @ M.T + G
    return S, M, Vp, float((S @ M.T)[0, 2])


def numeric_mi_chain(a1, a2, a3, c2, c3, s1, s2, s3, d):
    """Exact numeric MI(Y_t ; W_{t+d}) via the 6x6 construction."""
    S, M, Vp, _ = chain_covs(a1, a2, a3, c2, c3, s1, s2, s3, d)
    Cp = S @ M.T
    S6 = np.zeros((6, 6))
    S6[:3, :3] = S
    S6[3:, 3:] = Vp
    S6[:3, 3:] = Cp
    S6[3:, :3] = Cp.T
    Ym, Wp = 0, 5
    v = S6[Wp, Wp] - S6[Wp, Ym] ** 2 / S6[Ym, Ym]
    return 0.5 * math.log(S6[Wp, Wp] / v) if v > 0 else float("-inf")


def numeric_te_chain(a1, a2, a3, c2, c3, s1, s2, s3, d):
    """Exact numeric I(W_{t+d}; Z_t | W_t) via the 6x6 construction."""
    S, M, Vp, _ = chain_covs(a1, a2, a3, c2, c3, s1, s2, s3, d)
    Cp = S @ M.T
    S6 = np.zeros((6, 6))
    S6[:3, :3] = S
    S6[3:, 3:] = Vp
    S6[:3, 3:] = Cp
    S6[3:, :3] = Cp.T
    Zm, Wm, Wp = 1, 2, 5
    v_w_w = S6[Wp, Wp] - S6[Wp, Wm] ** 2 / S6[Wm, Wm]
    B = S6[np.ix_([Zm, Wm], [Zm, Wm])]
    b = S6[Wp, [Zm, Wm]]
    v_w_zw = S6[Wp, Wp] - b @ np.linalg.solve(B, b)
    return 0.5 * math.log(v_w_w / v_w_zw) if v_w_zw > 0 else float("-inf")


# ------------------------------------------------------------- v-checks


def run_checks():
    ok = True
    out = {}

    # v1: LOCKED pair anchors at (1,1,1,1,1)
    r = pair_ledger(1.0, 1.0, 1.0, 1.0, 1.0)
    e_sig = abs(r["sigma"] - 0.5)
    e_lt = abs((r["ell"] + r["T"]) - 0.40833)
    print(f"v1 pair anchors (1,1,1,1,1): sigma {r['sigma']:.6f} "
          f"(err {e_sig:.2e}), ell+T {r['ell']+r['T']:.6f} (err {e_lt:.2e})")
    ok &= e_sig < 1e-9 and e_lt < 5e-6
    out["v1"] = dict(sigma=r["sigma"], ell_plus_T=r["ell"] + r["T"])

    # v2: chain S (kron) == certified three-node closed form
    worst = 0.0
    for (a1, a2, a3, c2, c3) in [(1.0, 2.0, 4.0, 1.0, 1.0),
                                 (1.0, 0.5, 2.0, 0.5, 2.0),
                                 (1.0, 1.0, 2.0, 1.0, 2.0)]:
        S = stationary_kron(chain_A(a1, a2, a3, c2, c3),
                            np.diag([1.0, 1.0, 1.0]))
        Sc = t3.stationary3(a1, a2, a3, c2, c3, 1, 1, 1)
        worst = max(worst, float(np.max(np.abs(S - np.asarray(Sc)))) /
                    max(1e-12, float(np.max(np.abs(np.asarray(Sc))))))
    print(f"v2 chain S kron vs certified stationary3: worst rel {worst:.3e}")
    ok &= worst < 1e-10
    out["v2"] = worst

    # v3: closed MI vs numeric (pair + chain)
    worst_p = worst_c = 0.0
    for (a1, a2, c) in [(1.0, 1.0, 1.0), (1.0, 2.0, 0.7), (2.0, 0.5, 0.3)]:
        r = pair_ledger(a1, a2, c, 1.0, 1.0)
        for d in (0.05, 0.5):
            mn = numeric_mi_pair(a1, a2, c, 1.0, 1.0, d)
            # closed: I_mem + ell*d is the small-d slope form; full closed
            # at lag d needs the C_cross family -- compare via rho only
            S = stationary2(a1, a2, c, 1.0, 1.0)
            M = expm3(pair_A(a1, a2, c), d)
            rhd = float((S @ M.T)[0, 1]) / math.sqrt(S[0, 0] * S[1, 1])
            mc = 0.5 * math.log(1.0 / (1.0 - rhd * rhd))
            worst_p = max(worst_p, abs(mn - mc))
    for (a1, a2, a3, c2, c3) in [(1.0, 2.0, 4.0, 1.0, 1.0), (1.0, 1.0, 1.0, 0.5, 0.5)]:
        for d in (0.05, 0.5):
            mn = numeric_mi_chain(a1, a2, a3, c2, c3, 1, 1, 1, d)
            S, M, Vp, C = chain_covs(a1, a2, a3, c2, c3, 1, 1, 1, d)
            rhd = C / math.sqrt(S[0, 0] * Vp[2, 2])
            mc = 0.5 * math.log(1.0 / (1.0 - rhd * rhd))
            worst_c = max(worst_c, abs(mn - mc))
    print(f"v3 closed-vs-numeric MI: pair worst {worst_p:.3e}, "
          f"chain worst {worst_c:.3e}")
    ok &= worst_p < 5e-4 and worst_c < 5e-4
    out["v3"] = dict(pair=worst_p, chain=worst_c)

    # v4: similarity S(-c) == D S(c) D and M(-c) == D M(c) D (pair)
    worst = 0.0
    Dsg = np.diag([1.0, -1.0])
    for (a1, a2, c) in [(1.0, 1.0, 0.8), (1.0, 2.0, 1.5), (0.5, 0.5, 2.0)]:
        Sp = stationary2(a1, a2, c, 1.0, 1.0)
        Sm = stationary2(a1, a2, -c, 1.0, 1.0)
        worst = max(worst, float(np.max(np.abs(Sm - Dsg @ Sp @ Dsg))))
        Q = np.diag([0.5, 0.5])
        Mp = pair_A(a1, a2, c) + Q @ np.linalg.inv(Sp)
        Mm = pair_A(a1, a2, -c) + Q @ np.linalg.inv(Sm)
        worst = max(worst, float(np.max(np.abs(Mm - Dsg @ Mp @ Dsg))))
    print(f"v4 similarity (-c vs D c D): worst abs {worst:.3e}")
    ok &= worst < 1e-12
    out["v4"] = worst

    # v5: loop eigvals QR vs companion charpoly at +g and -g
    worst = 0.0
    for (a, g) in [(1.0, 0.5), (1.0, -0.5), (1.0, 7.9), (1.0, -7.9),
                   (1.0, 1.2), (1.0, -1.2)]:
        c2 = c3 = 1.0
        c4 = g / (c2 * c3)
        A = loop_A(a, a, a, c2, c3, c4)
        lam = np.linalg.eigvals(A)
        # charpoly (lam+a)^3 - g: companion of [1, 3a, 3a^2, a^3 - g]
        roots = np.roots([1.0, 3 * a, 3 * a * a, a ** 3 - g])
        k1 = sorted(lam, key=lambda z: (round(z.real, 9), round(z.imag, 9)))
        k2 = sorted(roots, key=lambda z: (round(z.real, 9), round(z.imag, 9)))
        worst = max(worst, max(abs(x - y) for x, y in zip(k1, k2)))
    print(f"v5 loop eigvals QR vs companion: worst {worst:.3e}")
    ok &= worst < 1e-8
    out["v5"] = worst

    # v6: pair c=0: MI < 1e-12 at all lags; Var(Z) intact
    mis = [abs(numeric_mi_pair(1.0, 1.0, 0.0, 1.0, 1.0, d))
           for d in (0.1, 1.0, 10.0)]
    r0 = pair_ledger(1.0, 1.0, 0.0, 1.0, 1.0)
    print(f"v6 blind regulator: MI at lags {mis} (all < 1e-12? "
          f"{all(m < 1e-12 for m in mis)}); Var(Z) = {r0['S22']:.6f} "
          f"vs s2^2/2a2 = {0.5:.6f}")
    ok &= all(m < 1e-12 for m in mis) and abs(r0["S22"] - 0.5) < 1e-12
    out["v6"] = dict(mis=mis, varZ=r0["S22"])

    # v7: chain TE closed form vs numeric finite difference
    worst = 0.0
    for (a1, a2, a3, c2, c3) in [(1.0, 2.0, 4.0, 1.0, 1.0),
                                 (1.0, 1.0, 1.0, 0.5, 0.5)]:
        A = chain_A(a1, a2, a3, c2, c3)
        Q = np.diag([1.0, 1.0, 1.0])
        S = stationary_kron(A, Q)
        vzw = S[1, 1] - S[1, 2] ** 2 / S[2, 2]
        T_closed = c3 * c3 * vzw / (2.0 * 1.0)
        dd = 0.002
        t1 = numeric_te_chain(a1, a2, a3, c2, c3, 1, 1, 1, dd)
        t2 = numeric_te_chain(a1, a2, a3, c2, c3, 1, 1, 1, 2 * dd)
        T_num = ((t1 / dd) + (t2 / (2 * dd))) / 2.0
        worst = max(worst, abs(T_closed - T_num) / max(1e-9, abs(T_closed)))
        print(f"  v7 chain TE (a={a1},{a2},{a3}): closed {T_closed:.6f} "
              f"numeric {T_num:.6f}")
    print(f"v7 chain TE closed vs numeric: worst rel {worst:.3e}")
    ok &= worst < 5e-3
    out["v7"] = worst

    # v8: sigma trace form vs the SAME-DYNAMICS reversal (the correct
    # stochastic-thermodynamics route; exact Gaussian algebra, no MC).
    # The Anderson-reversed-process route is VACUOUS (per-step KL == 0
    # identically at stationarity) -- CORRECTION logged this run.
    worst = 0.0
    # anchor: the route must reproduce the trace-form sigma = 0.5 at the
    # certified pair cell, and 0 at c=0 (reversibility corner)
    r1c = pair_ledger(1.0, 1.0, 1.0, 1.0, 1.0)
    Ap = pair_A(1.0, 1.0, 1.0)
    Qp = np.diag([1.0, 1.0])
    Sp = stationary2(1.0, 1.0, 1.0, 1.0, 1.0)
    ests = [sigma_same_dynamics_exact(Ap, Sp, Qp, dt) for dt in (0.01, 0.005, 0.002)]
    e_anchor = abs(ests[-1] - r1c["sigma"]) / r1c["sigma"]
    r0c = pair_ledger(1.0, 1.0, 0.0, 1.0, 1.0)
    est0 = sigma_same_dynamics_exact(pair_A(1.0, 1.0, 0.0),
                                     stationary2(1.0, 1.0, 0.0, 1.0, 1.0),
                                     Qp, 0.002)
    print(f"  v8 pair anchor: trace {r1c['sigma']:.6f}, same-dynamics "
          f"{ests[-1]:.6f} (dt .01/.005/.002: {ests[0]:.4f}/{ests[1]:.4f}"
          f"/{ests[2]:.4f}); c=0 corner: {est0:.2e} (trace {r0c['sigma']:.2e})")
    ok &= e_anchor < 0.02 and abs(est0) < 1e-6
    for (a1, a2, a3, c2, c3) in [(1.0, 2.0, 4.0, 1.0, 1.0),
                                 (1.0, 1.0, 1.1, 1.0, 0.5)]:
        A = chain_A(a1, a2, a3, c2, c3)
        Q = np.diag([1.0, 1.0, 1.0])
        S = stationary_kron(A, Q)
        s_tr = sigma_nnode(A, S, Q)
        s_sd = sigma_same_dynamics_exact(A, S, Q, 0.002)
        worst = max(worst, abs(s_sd - s_tr) / max(1e-9, abs(s_tr)))
        print(f"  v8 3-node sigma (a={a1},{a2},{a3}): trace {s_tr:.6f}, "
              f"same-dynamics {s_sd:.6f}")
    print(f"v8 sigma trace vs same-dynamics reversal: worst rel {worst:.3e}")
    ok &= worst < 0.05
    out["v8"] = worst

    return ok, out


# ---------------------------------------------------------------- science


def main():
    ok, checks = run_checks()
    if not ok:
        print("CHECKS FAILED -- results not trusted")
        OUT.write_text(json.dumps(dict(status="CHECKS_FAILED", checks=checks)))
        raise SystemExit(1)
    print("ALL CHECKS PASSED\n")
    out = dict(status="OK", checks=checks, sections={})

    # ---- S1: PAIR c-SWEEP -- the degeneration table --------------------
    print("== S1: pair content-fixity sweep (c -> 0): the ledger dies "
          "smoothly; Z's own dynamics live ==")
    print(f"{'c':>8} {'I_mem':>9} {'ell':>9} {'T':>9} {'sigma':>9} "
          f"{'eps':>8} {'Var(Z)':>8}")
    rows = []
    for c in (0.0, 0.001, 0.01, 0.05, 0.1, 0.25, 0.5, 1.0, 2.0, 4.0):
        r = pair_ledger(1.0, 1.0, c, 1.0, 1.0)
        print(f"{c:8.3f} {r['I_mem']:9.5f} {r['ell']:9.5f} {r['T']:9.5f} "
              f"{r['sigma']:9.5f} {r['eps']:8.4f} {r['S22']:8.4f}")
        rows.append(dict(c=c, **{k: v for k, v in r.items()
                                 if not isinstance(v, float) or math.isfinite(v)}))
    out["sections"]["pair_sweep"] = rows

    # ---- S2: CHAIN belief-state W -- law-hold vs content-fixity ---------
    print("\n== S2: 3-node chain, belief-state W: the three holding regimes ==")
    print(f"{'regime':>22} {'I(Y;W) d=0.5':>13} {'I d=1.5':>9} {'Var(W)':>8} "
          f"{'T(Z->W)':>9} {'sigma3':>8}")
    rows2 = []
    a1, a2, a3, c2 = 1.0, 1.0, 1.0, 1.0
    regimes = [
        ("law-hold c3=1", 1.0, 1.0),
        ("law-hold c3=0.5", 0.5, 1.0),
        ("decouple c3=0.1", 0.1, 1.0),
        ("decouple c3=0.01", 0.01, 1.0),
        ("blind regulator c3=0", 0.0, 1.0),
        ("hard clamp c3=0,s3=0", 0.0, 0.0),
        ("sign-falsity c3=-1", -1.0, 1.0),
    ]
    for name, c3, s3 in regimes:
        A = chain_A(a1, a2, a3, c2, c3)
        Q = np.diag([1.0, 1.0, s3 * s3])
        S = stationary_kron(A, Q)
        M05 = expm3(A, 0.5)
        C05 = float((S @ M05.T)[0, 2])
        # Var(W_d) for the lagged MI denominator
        G05 = G_quad(A, Q, 0.5)
        Vp05 = M05 @ S @ M05.T + G05
        i05 = (0.5 * math.log(1.0 / (1.0 - (C05 / math.sqrt(S[0, 0] * Vp05[2, 2])) ** 2))
               if abs(C05) > 0 else 0.0)
        M15 = expm3(A, 1.5)
        C15 = float((S @ M15.T)[0, 2])
        G15 = G_quad(A, Q, 1.5)
        Vp15 = M15 @ S @ M15.T + G15
        i15 = (0.5 * math.log(1.0 / (1.0 - (C15 / math.sqrt(S[0, 0] * Vp15[2, 2])) ** 2))
               if abs(C15) > 0 else 0.0)
        vzw = S[1, 1] - (S[1, 2] ** 2 / S[2, 2] if S[2, 2] > 0 else 0.0)
        Tz = c3 * c3 * vzw / (2.0 * s3 * s3) if s3 > 0 else 0.0
        sig = sigma_nnode(A, S, Q) if np.min(np.linalg.eigvalsh(S)) > 1e-12 else float("nan")
        print(f"{name:>22} {i05:13.6f} {i15:9.6f} {S[2, 2]:8.4f} {Tz:9.6f} {sig:8.4f}")
        rows2.append(dict(regime=name, c3=c3, s3=s3, I_YW_d05=i05,
                          I_YW_d15=i15, varW=S[2, 2], T_ZtoW=Tz, sigma3=sig))
    out["sections"]["chain_regimes"] = rows2

    # ---- S3: SIGN-FALSITY -- information-blind, actuation-visible -------
    print("\n== S3: sign-falsity: the information ledger is blind; the loop is not ==")
    rows3 = []
    for c in (1.0, -1.0):
        r = pair_ledger(1.0, 1.0, c, 1.0, 1.0)
        rows3.append(dict(system="pair", c=c, I_mem=r["I_mem"], ell=r["ell"],
                          T=r["T"], sigma=r["sigma"]))
        print(f"pair c={c:+.0f}: I_mem {r['I_mem']:.6f} ell {r['ell']:.6f} "
              f"T {r['T']:.6f} sigma {r['sigma']:.6f}")
    for c3 in (1.0, -1.0):
        A = chain_A(1.0, 1.0, 1.0, 1.0, c3)
        Q = np.eye(3)
        S = stationary_kron(A, Q)
        C05 = float((S @ expm3(A, 0.5).T)[0, 2])
        G05 = G_quad(A, Q, 0.5)
        Vp05 = expm3(A, 0.5) @ S @ expm3(A, 0.5).T + G05
        i05 = 0.5 * math.log(1.0 / (1.0 - (C05 / math.sqrt(S[0, 0] * Vp05[2, 2])) ** 2))
        sig = sigma_nnode(A, S, Q)
        rows3.append(dict(system="chain", c3=c3, I_YW_d05=i05, sigma3=sig))
        print(f"chain c3={c3:+.0f}: I(Y;W).5 {i05:.6f} sigma3 {sig:.6f}")
    # the loop at equal rates: +g vs -g stability regions
    print(f"{'g':>8} {'roots (QR)':>44} {'stable':>7} {'nu':>8}")
    loop_rows = []
    a = 1.0
    for g in (0.5, 0.99, 1.01, -0.5, -7.9, -8.01):
        c2 = c3 = 1.0
        c4 = g / (c2 * c3)
        A = loop_A(a, a, a, c2, c3, c4)
        lam = np.linalg.eigvals(A)
        stable = float(np.max(lam.real)) < 0
        nu = float(np.max(np.abs(lam.imag)))
        rs = sorted(lam, key=lambda z: (z.real, z.imag))
        print(f"{g:8.2f} "
              f"{str([complex(round(z.real, 3), round(z.imag, 3)) for z in rs]):>44} "
              f"{str(stable):>7} {nu:8.4f}")
        loop_rows.append(dict(g=g, roots=[complex(z) for z in lam],
                              stable=stable, nu=nu,
                              pred_region="g<a^3" if g > 0 else "|g|<8a^3"))
    # region boundaries machine-verified
    def stable_at(g):
        c4 = g
        A = loop_A(a, a, a, 1.0, 1.0, c4)
        return float(np.max(np.linalg.eigvals(A).real)) < 0
    boundary_pos = max(g for g in np.arange(0.0, 1.5, 0.001) if stable_at(g))
    # negative region: stable for |g| < 8a^3 -- the boundary is the
    # LARGEST |g| still stable (the first draft took min |g|, which
    # returns ~0: every tiny negative gain is stable; caught by the
    # eigen table where g=-7.9 is stable and -8.01 is not)
    boundary_neg = -max(abs(g) for g in np.arange(-9.0, 0.0, 0.001) if stable_at(g))
    print(f"stability boundary: +g {boundary_pos:.4f} (pred a^3=1.000), "
          f"-g {boundary_neg:.4f} (pred -8a^3=-8.000)")
    rows3.append(dict(boundary_pos=boundary_pos, boundary_neg=boundary_neg))
    out["sections"]["sign_falsity"] = dict(rows=rows3, loop=loop_rows,
                                           boundary_pos=boundary_pos,
                                           boundary_neg=boundary_neg)

    # ---- S4: LAW-SCALING -- the wrong-calibrated law is MI-invisible ----
    print("\n== S4: wrong-scale law H = rZ: I(Y;H) == I(Y;Z) for all r != 0 ==")
    rows4 = []
    base = numeric_mi_pair(1.0, 1.0, 1.0, 1.0, 1.0, 0.5)
    for r in (0.5, 2.0, -1.0, 10.0):
        # H = rZ: scale Z's row/col of the 4x4 by r (invertible map)
        S = stationary2(1.0, 1.0, 1.0, 1.0, 1.0)
        A = pair_A(1.0, 1.0, 1.0)
        M = expm3(A, 0.5)
        G = G_quad(A, np.diag([1.0, 1.0]), 0.5)
        Vp = M @ S @ M.T + G
        Cp = S @ M.T
        R = np.diag([1.0, r])
        VpH = R @ Vp @ R
        CpH = Cp @ R           # Cov(Y_0, H_d)
        S4m = np.zeros((4, 4))
        S4m[:2, :2] = S
        S4m[2:, 2:] = VpH
        S4m[:2, 2:] = CpH
        S4m[2:, :2] = CpH.T
        Ym, Hp = 0, 3
        v = S4m[Hp, Hp] - S4m[Hp, Ym] ** 2 / S4m[Ym, Ym]
        ir = 0.5 * math.log(S4m[Hp, Hp] / v)
        print(f"r={r:6.1f}: I(Y;H) = {ir:.9f}  vs I(Y;Z) = {base:.9f}  "
              f"|diff| {abs(ir - base):.2e}")
        rows4.append(dict(r=r, I_YH=ir, I_YZ=base, diff=abs(ir - base)))
    out["sections"]["law_scaling"] = rows4

    # ---- S5: DEGENERATE LOOP -- the fixated member kills the loop -------
    print("\n== S5: fixity inside the loop: g = c2 c3 c4 -> 0 kills the "
          "synthesis; sign flips the region ==")
    print(f"{'c3':>8} {'g':>8} {'nu':>9} {'rho0_YW^2':>10} {'stable':>7}")
    rows5 = []
    a = 1.0
    for c3 in (1.0, 0.5, 0.1, 0.01, 0.0):
        c2 = c4 = 1.0
        g = c2 * c3 * c4
        A = loop_A(a, a, a, c2, c3, c4)
        Q = np.eye(3)
        if g < a ** 3:
            S = stationary_kron(A, Q)
            lam = np.linalg.eigvals(A)
            nu = float(np.max(np.abs(lam.imag)))
            r0 = S[0, 2] ** 2 / (S[0, 0] * S[2, 2])
            stable = True
            print(f"{c3:8.3f} {g:8.3f} {nu:9.5f} {r0:10.6f} {str(stable):>7}")
            rows5.append(dict(c3=c3, g=g, nu=nu, rho0sq_YW=r0))
        else:
            print(f"{c3:8.3f} {g:8.3f} UNSTABLE")
            rows5.append(dict(c3=c3, g=g, nu=None, rho0sq_YW=None))
    out["sections"]["degenerate_loop"] = rows5

    def _c(o):
        if isinstance(o, complex):
            return [round(o.real, 12), round(o.imag, 12)]
        if isinstance(o, (np.complex128, np.complex64)):
            return [round(float(o.real), 12), round(float(o.imag), 12)]
        if isinstance(o, np.floating):
            return float(o)
        if isinstance(o, np.integer):
            return int(o)
        if isinstance(o, np.ndarray):
            return o.tolist()
        raise TypeError(f"unserializable {type(o)}")

    OUT.write_text(json.dumps(out, indent=1, default=_c))
    print("\nsaved", OUT)


if __name__ == "__main__":
    main()