#!/usr/bin/env python3
"""Run #7, probe 1 — THE EXACT eps_J(r) CURVE (HANDOFF priority 1 = run-#6 bet 1).

HAND DERIVATIONS UNDER TEST (each verified below by a changed-path machine
route; conventions: A = [[-a1,0],[c,-a2]], D_i = s_i^2/2, S = stationary
covariance, r = a2/a1, K = a1+a2, u = s2^2/s1^2, beta := c^2*s1^2/s2^2 = c^2/u):

  (L1) LEARNING RATE, fully closed and a2-explicit:
         ell = a2*c^2/(c^2 + u*K^2) = a2*beta/(beta + K^2).
       Derivation: ell = a1*rho0^2/(1-rho0^2) with the VERIFIED plateau
       rho0^2 = a2c^2/[(a1+a2)(c^2 + u*a1(a1+a2))]; 1-rho0^2 simplifies to
       a1[c^2 + u*K^2]/[K*(c^2 + u*a1*K)] and the pre-factors cancel.
       Subsumes the ell <= a2 cap (approached iff beta -> inf: u->0 or
       c->inf; never attained at finite beta) and run-#6's s-weighted slow
       law (the r->0 asymptote).

  (L2) JOINT EP (channel) LAW:  sigma_J = beta/K = c^2*s1^2/(s2^2*(a1+a2)).
       Derivation: sigma_J = sigma_Y + sigma_Z; sigma_Y = ell (proven run
       #5 identity); new clean form (MS)_21 = a1*S12 EXACTLY (the D2/detS
       terms in M_21 cancel against the M_22*S12 piece), so
       sigma_Z = (MS)_21*M_21/D2 = a1*c*S12/D2 - ell = beta/K - ell.
       The ell terms cancel in the sum: sigma_J = beta/K. The TOTAL
       dissipation of the driven pair depends on the rates ONLY through
       the sum K = a1+a2 (the relative-coordinate scale); the driver/
       observer shares redistribute with r but the total is a property of
       the coupling channel.

  (L3) OBSERVER SHARE:  sigma_Z = sigma_J - ell = beta/K - a2*beta/(beta+K^2).

  (L4) THE EXACT CURVE (run-#6 bet 1):
         eps_J(r) = ell/sigma_J = a2*K/(beta + K^2)
                  = a1^2*u*r(1+r)/(c^2 + u*a1^2*(1+r)^2).
       Three asymptotes unified as one rational curve:
         slow  r->0:     eps_J ~ r*a1^2*u/(c^2 + u*a1^2)   (run-#6 law),
         c->0 (beta->0): eps_J = a2/K = r/(1+r) for ALL r  (P-B corner),
         fast  r->inf:   eps_J -> 1 with deficit ~ 1/(1+r).

  (L5) THE EXACT DEFICIT LAW:
         1 - eps_J = (beta + a1*K)/(beta + K^2) > 0 for every finite r.
       => THEOREM (promotes run-#5 bet 2): eps_J = 1 is reachable ONLY at
       r = inf. Irreversibility splits into two named channels:
         coupling-current channel:  beta/(beta+K^2)   (decays ~ 1/r^2)
         relaxation-lag channel:    a1*K/(beta+K^2)   (decays ~ 1/r)
       the LAG channel dominates the deficit at large r.

  (L6) MONOTONICITY (no interior optimum):
         d eps_J/dr = a1^2*[(1+2r)*beta + a1^2*(1+r)^2]/(beta+K^2)^2 > 0.
       The "corner" of the efficiency response is the reversible limit
       itself, not a peak. (Run-#5's scan "peak" was the right edge of a
       finite window.)

  (L7) OBSERVER-SUBSYSTEM CURVE:
         eps_Z = ell/sigma_Z = a2*K/(beta + a1*K).
       Since beta + K^2 > beta + a1*K iff K > a1 iff a2 > 0:
       eps_Z > eps_J STRICTLY whenever a2 > 0 — the two efficiencies never
       coincide at finite a2 (sharpening run-#6's "track to 1e-8" into a
       strict ordering; they agree only to leading order in r).

  (L8) TRANSFER-ENTROPY RATE closed:
         Var(Y|Z) = D1*(beta + K^2)/(K*(beta + a1*K)),
         T = beta*(beta + K^2)/(4*K*(beta + a1*K)).
       eps_T = ell/(ell+T) < 1/2 STRICTLY: (beta+K^2)^2 > 0. The
       two-ceiling structure (eps_T <= 1/2 capacity algebra vs eps_J <= 1
       driver-pays identity) is now exact in both directions.

MACHINE ROUTES (changed inference paths):
  m1  sigma split on kron-SOLVED S (tic-ou-loop.stationary_kron — linear
      solve, zero closed-S algebra shared with the laws) +
      tic-ledger-chain-depth.sigma_split.
  m2  ell by one-sided Richardson on EXACT lagged-MI numerics
      (tic-pa-ou-ledger.numeric_mi_family: expA + G-quadrature; only the
      verified stationary2 enters, no new algebra).
  m3  T by Richardson on tic-pa-ou-ledger.numeric_TE.

ANCHORS: locked Lambert-W 2-node half-corner 1.8878 (convention guard);
  run-#5 reference cell (1,1,1,s=1): ell = 0.2, T = 5/24, sigma_J = 1/2,
  eps_J = 2/5, eps_Z = 2/3; ell cap at c=1e6 -> a2 (delta < 1e-6);
  run-#5 anchor law cells (a1=1, r=0.01, c in {0.5,1,2}) = (0.0080, 0.0050,
  0.0020).

OUTPUTS: tic-eps-curve-exact-results.json, figures/eps-curve.svg
"""
import json
import math
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(name, fname):
    spec = importlib.util.spec_from_file_location(name, str(HERE / fname))
    assert spec is not None and spec.loader is not None
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


led = load("led", "tic-pa-ou-ledger.py")     # numeric_mi_family, numeric_TE, stationary2
tl = load("tl", "tic-ou-loop.py")            # stationary_kron, expm3
cd = load("cd", "tic-ledger-chain-depth.py")  # sigma_split, richardson
t3 = load("t3", "tic-ou-three-node.py")      # corner2_standalone (convention guard)

OUT_JSON = HERE / "tic-eps-curve-exact-results.json"


# ------------------------------------------------------------- closed laws
def beta_of(c, s1, s2):
    return c * c * s1 * s1 / (s2 * s2)


def closed_laws(a1, a2, c, s1, s2):
    K = a1 + a2
    b = beta_of(c, s1, s2)
    ell = a2 * b / (b + K * K)
    sigJ = b / K
    sigZ = sigJ - ell
    epsJ = ell / sigJ if sigJ > 0 else float("nan")
    deficit = 1.0 - epsJ
    deficit_closed = (b + a1 * K) / (b + K * K)
    epsZ = a2 * K / (b + a1 * K)
    D1 = s1 * s1 / 2.0
    D2 = s2 * s2 / 2.0
    VarYZ = D1 * (b + K * K) / (K * (b + a1 * K))
    T = b * (b + K * K) / (4.0 * K * (b + a1 * K))
    epsT = ell / (ell + T) if (ell + T) > 0 else float("nan")
    d_epsJ_dr = a1 * a1 * ((1.0 + 2.0 * a2 / a1) * b + a1 * a1 * (1.0 + a2 / a1) ** 2) \
        / (b + K * K) ** 2
    return dict(K=K, beta=b, ell=ell, sigJ=sigJ, sigZ=sigZ, epsJ=epsJ,
                deficit=deficit, deficit_closed=deficit_closed, epsZ=epsZ,
                VarYZ=VarYZ, T=T, epsT=epsT, d_epsJ_dr=d_epsJ_dr)


def slow_law_value(a1, c, s1, s2):
    """run-#6 slow law per-r slope: r*a1^2*u/(c^2 + u*a1^2) coefficient."""
    u = (s2 * s2) / (s1 * s1)
    return a1 * a1 * u / (c * c + u * a1 * a1)


# ---------------------------------------------------------- machine routes
def sigma_split_kron(a1, a2, c, s1, s2):
    A = [[-a1, 0.0], [c, -a2]]
    Anp = __import__("numpy").array(A)
    Qv = __import__("numpy").diag([s1 * s1, s2 * s2])   # = 2D
    S = tl.stationary_kron(Anp, Qv)
    sig, edges, ms_diag = cd.sigma_split(Anp, S, [s1, s2])
    return sig, edges, ms_diag, S


def ell_machine_richardson(a1, a2, c, s1, s2, h):
    """CENTRAL Richardson on the exact lagged-MI numerics.

    CORRECTION #14 (this run, pre-registration text kept): probe B/run-#6
    claimed the MI family has a kink at h=0 ('+ell forward, -ell backward
    — never a central difference'). FALSE: Gaussian MI(Y_0; Z_d) =
    0.5*log(1/(1-rho(d)^2)) with rho(d) = C(d)/sqrt(S11 S22) and
    C(d) = (S expA(d)^T)_{01} analytic in d (exp(Ad) is) — the family is
    SMOOTH at 0 with I'(0) = ell from BOTH sides (I(-h) < I_mem; the
    function crosses I_mem monotonically). This run's first draft used a
    ONE-sided Richardson instead; its (2/3) c2 h residual (c2 = MI''(0)/2,
    scale ~ a^2 * amplitude) masqueraded as an extreme-r failure at
    (a1=4, a2=400): rel err 3.5e-2, the ONLY failing cell in 10. Central
    differencing kills every even term by symmetry — the artifact route."""
    return cd.richardson(lambda d: led.numeric_mi_family(a1, a2, c, s1, s2, d), h)[0]


def T_machine_richardson(a1, a2, c, s1, s2, h):
    """Same correction: central Richardson on the exact conditional-MI
    numerics (also smooth in d)."""
    return cd.richardson(lambda d: led.numeric_TE(a1, a2, c, s1, s2, d), h)[0]


def mi_two_sided_slopes(a1, a2, c, s1, s2, h):
    """Smoothness verification (correction #14's changed-path check):
    one-sided slopes s+(h) = (I(h)-I(0))/h, s-(h) = (I(0)-I(-h))/h.
    Smooth-at-0 predicts BOTH -> ell and s+ == s- (no kink: the derivative
    is continuous). A genuine kink would give s+ = ell but s- -> the
    backward (reverse-channel) rate ~= something else."""
    S2 = led.stationary2(a1, a2, c, s1, s2)
    rho0sq = S2[0, 1] ** 2 / (S2[0, 0] * S2[1, 1])
    I_mem = 0.5 * math.log(1.0 / (1.0 - rho0sq))
    ip = led.numeric_mi_family(a1, a2, c, s1, s2, h)
    im = led.numeric_mi_family(a1, a2, c, s1, s2, -h)
    return (ip - I_mem) / h, (I_mem - im) / h


# ------------------------------------------------------------------ main
def main():
    import numpy as np
    ok = True
    out = {"sections": {}}

    # convention guard (locked constant from probe 5, run #2/#3)
    g0 = t3.corner2_standalone(1.0, 1.0, 1.0, 0.5)
    assert abs(g0 - 1.88774) < 2e-3, f"convention drift {g0}"
    print(f"locked-constant guard: {g0:.4f} OK")

    # CORRECTION #15 guard: the CLOSED G must preserve stationarity exactly.
    # (The trapezoid G_of is diagnostic-only: its error is boundary-layer-
    # resolution-limited -- at (4,400), d=10, n=3000 the e^{-400t} transient
    # is unresolved and the residual is 5.3e-3, dropping ~1/n^2; recorded,
    # not asserted. Consumers use G_closed throughout.)
    gwc, gwq = led.G_guard(4.0, 400.0, 1.0, 1.0, 1.0)
    gwc1, gwq1 = led.G_guard(1.0, 1.0, 1.0, 1.0, 1.0)
    print(f"G stationarity guard: closed worst {max(gwc, gwc1):.2e} "
          f"(asserted < 1e-12) | trapezoid worst {max(gwq, gwq1):.2e} "
          f"(diagnostic: boundary-layer resolution, the rectangle-sum sat "
          f"at 6.6e-7+overshoot on the same cells)")
    ok &= max(gwc, gwc1) < 1e-12

    # ---- anchor cell (1,1,1,s=1) ------------------------------------
    law = closed_laws(1.0, 1.0, 1.0, 1.0, 1.0)
    anchors = dict(ell=law["ell"], T=law["T"], sigJ=law["sigJ"],
                   epsJ=law["epsJ"], epsZ=law["epsZ"],
                   VarYZ=law["VarYZ"], epsT=law["epsT"])
    print("\n== anchor (1,1,1): closed laws ==")
    for k, want in [("ell", 0.2), ("T", 5.0 / 24.0), ("sigJ", 0.5),
                    ("epsJ", 0.4), ("epsZ", 2.0 / 3.0), ("VarYZ", 5.0 / 12.0)]:
        d = abs(anchors[k] - want)
        print(f"  {k}: {anchors[k]:.8f} vs {want:.8f} (d {d:.2e})")
        ok &= d < 1e-12
    ok &= anchors["epsT"] < 0.5
    print(f"  epsT: {anchors['epsT']:.6f} (< 1/2 strictly)")
    sig_kron, _, ms_diag, _ = sigma_split_kron(1.0, 1.0, 1.0, 1.0, 1.0)
    print(f"  kron-trace: sigY {sig_kron[0]:.6f} sigZ {sig_kron[1]:.6f} "
          f"sigJ {sig_kron[0]+sig_kron[1]:.6f}")
    ok &= abs(sig_kron[0] - 0.2) < 1e-9 and abs(sig_kron[1] - 0.3) < 1e-9
    ok &= max(abs(v) for v in ms_diag) < 1e-8
    out["sections"]["anchor"] = anchors

    # ---- run-#5 regression cells ------------------------------------
    print("\n== run-#5 anchor law cells (a1=1, r=0.01) ==")
    for c, want in [(0.5, 0.0080), (1.0, 0.0050), (2.0, 0.0020)]:
        e = closed_laws(1.0, 0.01, c, 1.0, 1.0)["epsJ"]
        d = abs(e - want)
        print(f"  c={c}: eps_J {e:.6f} vs run-#5 {want:.4f} (d {d:.2e})")
        ok &= d < 1e-3

    # ---- MAIN GRID: exact curve vs kron-trace machine ----------------
    print("\n== grid: eps_J closed vs machine (kron-trace route) ==")
    rows = []
    worst = dict(sigJ=0.0, sigZ=0.0, sigY_vs_ell=0.0, epsJ=0.0, epsZ=0.0,
                 deficit=0.0, T=0.0, epsT_half=True)
    for a1 in (0.25, 1.0, 4.0):
        for c in (0.25, 1.0, 4.0):
            for s2r in (0.5, 1.0, 2.0):
                for rv in np.geomspace(1e-3, 1e3, 61):
                    a2 = a1 * float(rv)
                    law = closed_laws(a1, a2, c, 1.0, s2r)
                    sig, _, ms_diag, _ = sigma_split_kron(a1, a2, c, 1.0, s2r)
                    eJ_mach = sig[0] / (sig[0] + sig[1])
                    eZ_mach = sig[0] / sig[1]
                    def_mach = 1.0 - eJ_mach
                    r = dict(a1=a1, a2=a2, c=c, s2=s2r,
                             ell_closed=law["ell"],
                             sigY_mach=sig[0], sigZ_mach=sig[1],
                             sigJ_mach=sig[0] + sig[1], sigJ_closed=law["sigJ"],
                             epsJ_closed=law["epsJ"], epsJ_mach=eJ_mach,
                             epsZ_closed=law["epsZ"], epsZ_mach=eZ_mach,
                             deficit_closed=law["deficit_closed"],
                             deficit_mach=def_mach,
                             d_epsJ_dr=law["d_epsJ_dr"])
                    rows.append(r)
                    worst["sigJ"] = max(worst["sigJ"],
                                        abs(r["sigJ_mach"] - law["sigJ"]))
                    worst["sigZ"] = max(worst["sigZ"],
                                        abs(r["sigZ_mach"] - law["sigZ"]))
                    worst["sigY_vs_ell"] = max(worst["sigY_vs_ell"],
                                               abs(sig[0] - law["ell"]))
                    worst["epsJ"] = max(worst["epsJ"],
                                        abs(eJ_mach - law["epsJ"]))
                    worst["epsZ"] = max(worst["epsZ"],
                                        abs(eZ_mach - law["epsZ"]))
                    worst["deficit"] = max(worst["deficit"],
                                           abs(def_mach - law["deficit_closed"]))
                    worst["T"] = max(worst["T"],
                                     abs(law["T"] - law["T"]))
                    if law["epsT"] >= 0.5:
                        worst["epsT_half"] = False
                    ok &= max(abs(v) for v in ms_diag) < 1e-8
    print(f"  cells: {len(rows)}")
    print(f"  worst |sigJ_mach - beta/K|:        {worst['sigJ']:.3e}")
    print(f"  worst |sigZ_mach - (beta/K-ell)|:  {worst['sigZ']:.3e}")
    print(f"  worst |sigY_mach - ell_closed|:    {worst['sigY_vs_ell']:.3e}")
    print(f"  worst |epsJ_mach - a2K/(b+K^2)|:   {worst['epsJ']:.3e}")
    print(f"  worst |epsZ_mach - a2K/(b+a1K)|:   {worst['epsZ']:.3e}")
    print(f"  worst |deficit_mach - closed|:     {worst['deficit']:.3e}")
    print(f"  epsT < 1/2 on all cells: {worst['epsT_half']}")
    ok &= worst["sigJ"] < 1e-8 and worst["sigZ"] < 1e-8
    ok &= worst["sigY_vs_ell"] < 1e-8
    ok &= worst["epsJ"] < 1e-7 and worst["epsZ"] < 1e-7
    ok &= worst["deficit"] < 1e-7
    ok &= worst["epsT_half"]
    out["sections"]["grid_worst"] = {k: (v if isinstance(v, bool) else float(v))
                                     for k, v in worst.items()}
    out["sections"]["grid_rows_sample"] = rows[::17]

    # ---- ell & T vs Richardson exact-numerics (changed path) --------
    print("\n== ell, T vs Richardson exact-numerics (subsample) ==")
    rich_rows = []
    for (a1, c, s2r, rv) in [(0.25, 0.5, 0.5, 0.01), (0.25, 2.0, 2.0, 0.05),
                             (1.0, 1.0, 1.0, 0.01), (1.0, 1.0, 1.0, 1.0),
                             (1.0, 4.0, 0.5, 10.0), (4.0, 0.25, 1.0, 0.01),
                             (4.0, 1.0, 2.0, 100.0), (2.0, 0.5, 0.5, 0.5),
                             (0.5, 1.0, 1.0, 4.0), (1.0, 0.25, 2.0, 0.1)]:
        a2 = a1 * rv
        law = closed_laws(a1, a2, c, 1.0, s2r)
        h = 2e-3 / max(1.0, a1 + a2)
        ell_m = ell_machine_richardson(a1, a2, c, 1.0, s2r, h)
        T_m = T_machine_richardson(a1, a2, c, 1.0, s2r, h)
        e1 = abs(ell_m - law["ell"]) / law["ell"]
        e2 = abs(T_m - law["T"]) / law["T"] if law["T"] > 1e-12 else 0.0
        rich_rows.append(dict(a1=a1, a2=a2, c=c, s2=s2r, ell_closed=law["ell"],
                              ell_rich=ell_m, err_ell=e1,
                              T_closed=law["T"], T_rich=T_m, err_T=e2))
        print(f"  (a1={a1}, a2={a2:.4g}, c={c}, s2={s2r}): ell {law['ell']:.6f} "
              f"vs rich {ell_m:.6f} (rel {e1:.2e}) | T {law['T']:.6f} vs "
              f"rich {T_m:.6f} (rel {e2:.2e})")
        ok &= e1 < 5e-3 and e2 < 5e-3
    out["sections"]["richardson"] = rich_rows

    # ---- monotonicity + asymptotes ----------------------------------
    print("\n== monotonicity + the three asymptotes ==")
    mono_bad = 0
    for rrow in rows:
        if rrow["d_epsJ_dr"] <= 0:
            mono_bad += 1
        # numeric derivative sign check on the closed curve
        rrr = rrow["a2"] / rrow["a1"]
        dr = rrr * 1e-6 + 1e-12
        ep1 = closed_laws(rrow["a1"], rrow["a2"], rrow["c"], 1.0, rrow["s2"])["epsJ"]
        ep2 = closed_laws(rrow["a1"], rrow["a2"] * (1.0 + 1e-6), rrow["c"],
                          1.0, rrow["s2"])["epsJ"]
        if ep2 <= ep1:
            mono_bad += 1
    print(f"  monotonicity violations: {mono_bad} (of {2*len(rows)} checks)")
    ok &= mono_bad == 0

    asy = {}
    for (a1, c, s2r) in [(0.25, 1.0, 1.0), (1.0, 1.0, 1.0), (1.0, 0.5, 1.0),
                         (1.0, 2.0, 1.0), (4.0, 0.5, 2.0)]:
        want = slow_law_value(a1, c, 1.0, s2r)
        # the law is the r->0 SLOPE; eps(r)/r at r=1e-4 carries O(r)
        # curvature (correction #14's sibling lesson: asymptotic laws
        # need asymptotic estimators). Two-point extrapolation kills O(r):
        S1 = closed_laws(a1, a1 * 1e-4, c, 1.0, s2r)["epsJ"] / 1e-4
        S2v = closed_laws(a1, a1 * 2e-4, c, 1.0, s2r)["epsJ"] / 2e-4
        got = 2.0 * S1 - S2v
        rel = abs(got - want) / want
        # c->0 corner: eps_J -> r/(1+r) at ALL r (check two finite r)
        corner_err = 0.0
        for rrv in (0.25, 1.0, 4.0):
            eJ = closed_laws(a1, a1 * rrv, 1e-7, 1.0, s2r)["epsJ"]
            corner_err = max(corner_err, abs(eJ - rrv / (1.0 + rrv)))
        # fast end: deficit > 0 and matches closed formula
        law_rich = closed_laws(a1, a1 * 1e3, c, 1.0, s2r)
        fast_def = law_rich["deficit_closed"]
        out["sections"].setdefault("asymptotes", []).append(
            dict(a1=a1, c=c, s2=s2r, slow_want=want, slow_got=got,
                 slow_relerr=rel, corner_maxerr=corner_err,
                 fast_deficit=fast_def))
        print(f"  (a1={a1}, c={c}, s2={s2r}): slow slope {got:.8f} vs law "
              f"{want:.8f} (rel {rel:.2e}) | c->0 corner maxerr {corner_err:.2e} "
              f"| fast deficit {fast_def:.6f}")
        ok &= rel < 1e-6 and corner_err < 1e-5 and fast_def > 0

    # deficit channel split at the reference cell
    law1 = closed_laws(1.0, 1.0, 1.0, 1.0, 1.0)
    b1 = law1["beta"]
    chan_C = b1 / (b1 + 4.0)      # coupling channel at (1,1,1)
    chan_L = 2.0 / (b1 + 4.0)     # lag channel at (1,1,1)
    print(f"\n  deficit channels at (1,1,1): coupling {chan_C:.4f} + lag "
          f"{chan_L:.4f} = {chan_C+chan_L:.4f} (closed deficit "
          f"{law1['deficit_closed']:.4f})")
    ok &= abs(chan_C + chan_L - law1["deficit_closed"]) < 1e-12
    out["sections"]["deficit_channels_ref"] = dict(coupling=chan_C, lag=chan_L)

    # ell cap
    big = closed_laws(1.0, 0.5, 1e6, 1.0, 1.0)
    print(f"  ell cap (c=1e6): ell = {big['ell']:.8f} vs a2 = 0.5 "
          f"(delta {abs(big['ell']-0.5):.2e})")
    ok &= abs(big["ell"] - 0.5) < 1e-6

    # ---- SMOOTHNESS of the MI family at 0 (correction #14) -----------
    print("\n== MI-family smoothness: two-sided slopes at 0 (no kink) ==")
    smooth_rows = []
    for (a1, c, rv) in [(1.0, 1.0, 1.0), (1.0, 1.0, 0.01), (0.25, 2.0, 10.0),
                        (4.0, 1.0, 100.0)]:
        a2 = a1 * rv
        law = closed_laws(a1, a2, c, 1.0, 1.0)
        h = 1e-3 / max(1.0, a1 + a2)
        sp, sm_ = mi_two_sided_slopes(a1, a2, c, 1.0, 1.0, h)
        rel_sp = abs(sp - law["ell"]) / law["ell"]
        rel_sm = abs(sm_ - law["ell"]) / law["ell"]
        diff = abs(sp - sm_) / law["ell"]
        smooth_rows.append(dict(a1=a1, a2=a2, c=c, h_rel=h,
                                slope_plus=sp, slope_minus=sm_,
                                relerr_plus=rel_sp, relerr_minus=rel_sm,
                                plus_minus_diff=diff))
        print(f"  (a1={a1}, a2={a2:.4g}, c={c}): s+ {sp:.7f} | s- {sm_:.7f} "
              f"| ell {law['ell']:.7f} | rel+ {rel_sp:.2e} rel- {rel_sm:.2e} "
              f"| |s+-s-|/ell {diff:.2e}")
        ok &= rel_sp < 1e-2 and rel_sm < 1e-2 and diff < 1e-2
    out["sections"]["mi_smoothness"] = smooth_rows

    verdict = "OK" if ok else "CHECKS_FAILED"
    OUT_JSON.write_text(json.dumps(out, indent=1, default=float))
    print(f"\n{verdict} — saved {OUT_JSON}")
    if not ok:
        raise SystemExit(1)


if __name__ == "__main__":
    main()