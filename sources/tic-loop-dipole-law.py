#!/usr/bin/env python3
"""Run #8, probe 3 — THE DIPOLE LAW (the -0.15 mechanism, hand derivation
first, machine second). Successor to tic-loop-critical-probe.py.

FROM RUN #8 PROBES 1-2 (already verified, this run's premises):
  * dip branch: the soft mode exists, has amplitude, carries ZERO current
    (identity |Mslow| = 0, exact) => cost stays FINITE through criticality
    (equal-rate cells: exponent -> 0.0000, ratio 0.78 at rel 0.5).
  * explode branch (unequal rates): |Mslow| ~ |lam|^1.000 (locked ~1e-3),
    so per-edge soft currents C_edge = E_edge*|lam| ~ |lam|^2 -> 0 and yet
    the loop total DIVERGES to 12-71x chain while the chain total is
    g-INVARIANT. The growth must therefore be in the CURRENT CAGE
    Q_i = (I - P_i) S (I - P_i), i.e. in S itself.
  * S2: coupling distribution is a cost lever at FIXED lam (ratio x2-8);
    run-#7's lam_slow separator (bet 1) is REFUTED; the (2,2,2) anomaly is
    the c-scaling effect (run-#7 probe-3 note), NOT an extra rate datum.

HAND DERIVATION UNDER TEST (changed-path verification: the law is derived
in the eigenbasis, then checked against kron-S + chain-referenced
instruments sharing NO algebra with the derivation):
  DIPOLE AMPLITUDE: on the slow mode with unit drift eigenvalue (v ~ 1),
  S v = S1 e1 + S2 e2 + S3 e3 has components s_i ~ -C_i/lam with C_i > 0
  closed-form: C_i = (1/2) c2 c4 sum_L in M3 P0[L,0] P1[1,L] P2[2,L] =: Phi
    (i=1); (1/2) c2^2 s2^2 P1[1,2] (i=2); (1/2) c3^2 P2[2,1] (i=3).
    The product Phi ~ c2^2 c3 c4 (a2 - a3... structural) -> 0 as g -> 0
    and as g -> g* (lam -> 0) -- the dipole is RESONANTLY AMPLIFIED at
    finite g and the resonance sharpens as lam -> 0.
  PREDICTED LAW (the -0.15 mechanism): sigma_i(div) = Q_ii D^-1 = s_i^2
  /(2 D_i) ~ (Phi_i)^2 / lam^2: a POWER LAW with exponent -2 in lam --
  provided the per-node dissipation of the BULK modes (the finite part)
  does not also grow. The run-#7 exponent -0.15 (vs (g*-g)) is the
  COMPOSITE of: lam itself vanishing like a positive power of (g*-g)
  (measured here), times the -2 law in lam.
  SECONDARY PREDICTION (sign channel): the mediated edge E[i][k] carries
  the mixed term 2 s_i s_k M[i,k]/D_i whose sign is set by m01 x m02
  (m01 = (c2 - a2) from row-1 stationarity, m02 = -c2 S2[0,2]/S2[0,0] --
  the SLOW-MODE CONTRIBUTIONS CANCEL in the product (s_1^slow x s_2^slow
  against the antisymmetric M) so the SIGN of the divergence-channel edge
  term is NOT the sign of the bulk-term edge E[0][2] > 0 -- measured here
  as the growth-channel decomposition (S1b-style table at two gains).

SECTIONS:
  S0  locked constants: dip-branch lam/total profile (regression vs probe
      1 JSON: (1,1,1)/(2,1,0.5) dip; (1,2,4) explode x6.45 at rel 0.5).
  S1  dipole amplitude + per-node divergence law: 3 explode cells x gains
      {0.9, 0.99, 0.995, 0.999}: log-log slope of (sigma_i - sigma_i^b)
      vs (g*-g) AND vs lam, per node i = 1..3; residual after subtracting
      the closed law (Phi_i)^2/lam^2 vs the bulk-only baseline.
  S1b sign channel: E[0][2] and E[2][0] forward vs (bulk-sign vs divergence
      contribution sign) at rel 0.9 vs 0.99.
  S2  coupling-lever (probe-1 S2 follow-up): within (2,2,2), fixed lam,
      vary (c2,c3): does the growth exponent (alpha_g) differ per split?
      (If YES: the -2 law is per-node but the COUPLING sets which node
      pays the divergence bill -> asymmetric dissipation allocation
      under homogeneous rates -- the "who pays" question for the loop.)
Outputs: tic-loop-dipole-law-results.json
"""
import json
import math
import importlib.util
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent


def load(name, fname):
    spec = importlib.util.spec_from_file_location(name, str(HERE / fname))
    assert spec is not None and spec.loader is not None
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


tl = load("tl", "tic-ou-loop.py")
cd = load("cd", "tic-ledger-chain-depth.py")
t3 = load("t3", "tic-ou-three-node.py")

OUT_JSON = HERE / "tic-loop-dipole-law-results.json"


def A3(a1, a2, a3, c2, c3, c4):
    return np.array([[-a1, 0.0, c4], [c2, -a2, 0.0], [0.0, c3, -a3]])


def P_mats(a1, a2, a3, c2, c3, c4):
    M3 = np.diag([a1, a2, a3]).astype(float)
    P0 = np.zeros((3, 3))
    P1 = np.zeros((3, 3))
    P2 = np.zeros((3, 3))
    P0[0, 2] = c4
    P1[1, 0] = c2
    P2[2, 1] = c3
    return M3, P0, P1, P2


def Phi_prod(c2, c3, c4):
    return 0.5 * c2 * c3 * c4 * 1.0


def closed_dipole(a1, a2, a3, c2, c3, c4, lam):
    """(s1, s2, s3) closed-form dipole amplitudes; lam = |slow root|."""
    M3, P0, P1, P2 = P_mats(a1, a2, a3, c2, c3, c4)
    B = -(M3 + lam * np.eye(3))
    s1 = -(P0[0, 2] * B[1, 1] * B[2, 2]
           + P0[0, 2] * P1[1, 0] * B[2, 2]
           + P0[0, 2] * P1[1, 0] * P2[2, 1]) / (B[0, 0] * B[1, 1] * B[2, 2]
                                                - B[0, 2] * B[1, 0] * B[2, 1])
    s2 = -(P1[1, 0] * B[2, 2] + P1[1, 0] * P2[2, 1] * B[0, 2]) / (
        B[1, 1] * B[2, 2] - B[1, 2] * B[2, 1])
    s3 = -(P2[2, 1] * B[0, 0] + P2[2, 1] * P0[0, 2] * B[1, 0]) / (
        B[2, 2] * B[0, 0] - B[2, 0] * B[0, 2])
    return float(s1), float(s2), float(s3)


def chain_sig(bulk_a1, bulk_a2, bulk_a3):
    """Chain 2-node-per-node baseline (= chain total, per-node) -- the
    finite part's reference; computed by the run-#7 instrument."""
    A = np.array([[-bulk_a1, 0.0, 0.0], [1.0, -bulk_a2, 0.0],
                  [0.0, 1.0, -bulk_a3]])
    S = tl.stationary_kron(A, np.eye(3))
    sig, _, _ = cd.sigma_split(A, S, [1.0, 1.0, 1.0])
    return [float(x) for x in sig], float(sum(sig))


def loop_cell(rates, rel, c2=1.0, c3=1.0, s1=1.0, s2=1.0, s3=1.0):
    a1, a2, a3 = rates
    gstar = a1 * a2 * a3
    c4 = rel * gstar / (c2 * c3)
    A = A3(a1, a2, a3, c2, c3, c4)
    Q = np.diag([s1 * s1, s2 * s2, s3 * s3])
    S = tl.stationary_kron(A, Q)
    R = A @ S + S @ A.T + Q
    lyap = float(np.max(np.abs(R))) / max(float(np.max(np.abs(S))), 1e-12)
    sig, edges, msd = cd.sigma_split(A, S, [s1, s2, s3])
    return dict(A=A, S=S, g=rel * gstar, c4=c4, lyap=lyap,
                sig=[float(x) for x in sig],
                edges=[[float(x) for x in er] for er in edges],
                msd=[float(v) for v in msd], total=float(sum(sig)))


def lam_slow_of(a1, a2, a3, g):
    roots = np.roots([1.0, a1 + a2 + a3,
                      a1 * a2 + a1 * a3 + a2 * a3, a1 * a2 * a3 - g])
    reals = [r.real for r in roots
             if abs(r.imag) < 1e-9 * (1.0 + abs(r))]
    slow = min(reals, key=abs)
    return abs(slow), slow


def loglog_slope(pts):
    xs = [math.log(p[0]) for p in pts]
    ys = [math.log(p[1]) for p in pts]
    n = len(xs)
    xm, ym = sum(xs) / n, sum(ys) / n
    return (sum((x - xm) * (y - ym) for x, y in zip(xs, ys))
            / sum((x - xm) ** 2 for x in xs))


def main():
    ok = True
    out = {"sections": {}}

    g0 = t3.corber2_standalone(1.0, 1.0, 1.0, 0.5) if hasattr(t3, "corber2_standalone") else t3.corner2_standalone(1.0, 1.0, 1.0, 0.5)
    assert abs(g0 - 1.88774) < 2e-3, f"convention drift {g0}"
    print(f"locked-constant guard: {g0:.4f} OK")

    # ---------------- S0: regression vs probe-1 JSON ----------------------
    print("\n== S0: regression against run-#8 probe-1 locked ratios ==")
    p1 = json.loads((HERE / "tic-loop-critical-results.json").read_text())
    ref = {}
    for row in p1["sections"]["csplit"]:
        key = tuple(row["rates"])
        ref[key] = {c["c2"]: c["ratio"] for c in row["cells"]}
    for rates, c2 in [((1.0, 1.0, 1.0), 1.0), ((1.0, 2.0, 4.0), 1.0),
                      ((1.0, 2.0, 4.0), 4.0)]:
        ch = chain_sig(rates[0], rates[1], rates[2])[1]
        lc = loop_cell(rates, 0.5, c2=c2, c3=1.0 / c2 if c2 != 1.0 else 1.0)
        ratio = lc["total"] / ch
        want = ref[tuple(rates)][float(c2)]
        d = abs(ratio - want)
        print(f"  {rates} (c2={c2}): ratio {ratio:.6f} vs probe-1 {want:.6f} "
              f"(d {d:.2e})")
        ok &= d < 1e-9

    # ---------------- S1: per-node divergence law ------------------------
    print("\n== S1: dipole law: (sigma_i - bulk) vs lam and vs (g*-g) ==")
    cells = [(1.0, 2.0, 4.0), (1.0, 3.0, 9.0), (2.0, 2.0, 2.0)]
    rels = (0.9, 0.99, 0.995, 0.999)
    s1 = []
    for rates in cells:
        a1, a2, a3 = rates
        gstar = a1 * a2 * a3
        bulk, _btot = chain_sig(a1, a2, a3)
        bulk = [float(b) for b in bulk]
        row = dict(rates=list(rates), bulk=bulk, points=[])
        line = f"  {str(rates)}: bulk(baseline) = " \
            + " ".join(f"{b:.4f}" for b in bulk) + " |"
        for rel in rels:
            lc = loop_cell(rates, rel)
            slack = 1e-9 if rel < 0.995 else 1e-6
            ok &= lc["lyap"] < slack
            ok &= max(abs(v) for v in lc["msd"]) < 1e-8 * (1.0 + lc["total"])
            lam, _s = lam_slow_of(a1, a2, a3, rel * gstar)
            c4 = lc["c4"]
            s1c, s2c, s3c = closed_dipole(a1, a2, a3, 1.0, 1.0, c4, lam)
            dip_pred = [s ** 2 / 2.0 for s in (s1c, s2c, s3c)]
            resid = [lc["sig"][i] - bulk[i] - dip_pred[i] for i in range(3)]
            row["points"].append(dict(rel=rel, lam=lam, sig=lc["sig"],
                                      dip_pred=dip_pred, resid=resid))
            line += f" rel{rel:g}: lam{lam:.5f} dip[{s1c:.4f},{s2c:.4f}," \
                    f"{s3c:.4f}]"
        # per-node exponent of the RESIDUAL-dominant regime: fit
        # log(sig_i - bulk_i) vs log(lam) over the last 3 points
        pts = row["points"]
        ex_lam = []
        ex_g = []
        for i in range(3):
            ys = [pts[j]["sig"][i] - bulk[i] for j in (1, 2, 3)]
            xs = [pts[j]["lam"] for j in (1, 2, 3)]
            xs2 = [gstar * (1.0 - pts[j]["rel"]) for j in (1, 2, 3)]
            if min(ys) > 0:
                ex_lam.append(loglog_slope(list(zip(xs, ys))))
                ex_g.append(loglog_slope(list(zip(xs2, ys))))
            else:
                ex_lam.append(None)
                ex_g.append(None)
        row["exponent_vs_lam"] = ex_lam
        row["exponent_vs_g"] = ex_g
        print(line)
        print(f"    exponents vs lam (nodes 1-3): "
              + " ".join("None" if e is None else f"{e:+.3f}" for e in ex_lam)
              + f" | vs (g*-g): "
              + " ".join("None" if e is None else f"{e:+.3f}" for e in ex_g))
        print(f"    dip_pred at rel 0.999: "
              + " ".join(f"{v:.5f}" for v in pts[-1]["dip_pred"])
              + f" | sig_999: " + " ".join(f"{v:.5f}" for v in pts[-1]["sig"])
              + f" | resid: " + " ".join(f"{v:.2e}" for v in pts[-1]["resid"]))
        s1.append(row)
    out["sections"]["dipole_grid"] = s1

    # ---------------- S1b: sign channel (explore) -------------------------
    print("\n== S1b: mediated-edge sign channel (loop, rel 0.9 vs 0.99) ==")
    for rates in cells:
        a1, a2, a3 = rates
        for rel in (0.9, 0.99):
            lc = loop_cell(rates, rel)
            E = lc["edges"]
            chain_ref = chain_sig(a1, a2, a3)[0]
            print(f"  {rates} rel {rel}: E[0][2] {E[0][2]:+.5f} (chain "
                  f"{chain_ref and 0.0:+.1f} ref n/a) E[2][0] {E[2][0]:+.5f} "
                  f"E[1][2] {E[1][2]:+.5f}")
    out["sections"]["sign_channel_note"] = (
        "exploratory: mediated-edge signs at rel 0.9 vs 0.99 for the three "
        "explode cells (growth-channel orientation)")

    # ---------------- S2: per-split growth exponents (2,2,2) --------------
    print("\n== S2: alpha_g per (c2,c3) split within (2,2,2) (rel 0.9->0.999) ==")
    s2 = []
    for c2, c3 in [(1.0, 1.0), (0.5, 2.0), (2.0, 0.5), (0.25, 4.0), (4.0, 0.25)]:
        rels_s2 = (0.9, 0.99, 0.995, 0.999)
        pts = []
        for rel in rels_s2:
            lc = loop_cell((2.0, 2.0, 2.0), rel, c2=c2, c3=c3)
            slack = 1e-9 if rel < 0.995 else 1e-6
            ok &= lc["lyap"] < slack
            pts.append(dict(rel=rel, total=lc["total"],
                            sig=lc["sig"], c4=lc["c4"]))
        # exponent vs (g*-g) on the last 3
        gstar = 8.0
        xs2 = [gstar * (1.0 - c["rel"]) for c in pts[1:]]
        ys = [c["total"] for c in pts[1:]]
        slope_tot = loglog_slope(list(zip(xs2, ys)))
        # per-node: which node carries the growth?
        node_sl = []
        for i in range(3):
            ys_i = [c["sig"][i] for c in pts[1:]]
            node_sl.append(loglog_slope(list(zip(xs2, ys_i))))
        s2.append(dict(c2=c2, c3=c3, alpha_total=slope_tot,
                       alpha_nodes=node_sl, scans=pts))
        print(f"  (c2,c3)=({c2:.2f},{c3:.2f}): alpha_total {slope_tot:+.4f} | "
              f"per-node " + " ".join(f"{v:+.3f}" for v in node_sl))
    out["sections"]["split_exponents"] = s2

    verdict = "OK" if ok else "CHECKS_FAILED"
    OUT_JSON.write_text(json.dumps(out, indent=1, default=float))
    print(f"\n{verdict} — saved {OUT_JSON}")
    if not ok:
        raise SystemExit(1)


if __name__ == "__main__":
    main()