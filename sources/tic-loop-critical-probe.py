#!/usr/bin/env python3
"""Run #8, probe 1 — THE CRITICAL LOOP: soft current, c-split separator,
per-edge decomposition (HANDOFF priorities 1-3; bets 1-3 of run #7).

PRE-REGISTERED HAND DERIVATION UNDER TEST (S4, the analytic anchor):
  CIRCULANT loop: equal rates a, equal couplings c (A = -aI + cP, P the
  3-cycle with P[0,2]=P[1,0]=P[2,1]=1, P^3 = I, s=1 so Q = I, D = I/2).
  (H1) Stationary S is circulant symmetric: S = alpha*I + gamma*(P+P^T) with
       alpha = (2a-c)/[2(2a+c)(a-c)],  gamma = c/[2(2a+c)(a-c)]
       => S eigenvalues: soft mode (all-ones): 1/[2(a-c)] -> inf as c->a;
          pair modes: 1/(2a+c) finite.
  (H2) M = A + D S^-1 carries EXACTLY ZERO CURRENT on the soft mode:
       M*ones = (c-a)*ones + (a-c)*ones = 0 identically in c — the drift
       eigenchannel (A*ones = (c-a)*ones) and the memory-precision channel
       (D S^-1 ones = (a-c)*ones) cancel EXACTLY at every c.
  (H3) Consequence: sigma_dot_total(c) = 3c^2/(2a+c) — FINITE as c -> a
       (limit a): the soft mode contributes nothing to dissipation at ANY
       gain. Run-#7's dip-branch explanation ("soft mode carries vanishing
       current") becomes an IDENTITY in the symmetric case. The explode
       branch (unequal rates: (1,2,4), (1,3,9), exponents ~ -0.15) must then
       be the PARTIAL cancellation of heterogeneous loops: measured here as
       kappa in |mSoft| ~ |lam_slow|^kappa (predicted kappa ~ 0.42 if
       sigma ~ |lam|^(-0.15) is carried by the soft current alone).

SECTIONS:
  S1  exponent resolution (bet 2): dip cells (1,1,1),(2,1,0.5) + explode
      cells (1,2,4),(1,3,9),(2,2,2) at g/g* in {0.9,...,0.9999}: successive
      window slopes vs (g*-g) AND vs |lam_slow| — power law (stable slope)
      vs log-growth (drifting slope) discriminated; per-edge C_edge =
      E_edge*|lam_slow| tables (where does the growth live?).
  S2  c-SPLIT PANEL at fixed g (bet 1): rates x splits (c2,c3) with
      c2c3 = 1 (c4 = rel*g* unchanged) — cost ratio AT FIXED lam_slow.
      If split-invariant: separator (cost = f(rates,g)) strengthened;
      if not: bet 1 REFUTED (cost reads coupling structure beyond the
      mode set). Regression anchor: split (1,1) must reproduce run-#7
      sweep ratios at rel 0.5 exactly.
  S3  per-edge decomposition (bet 3): reversal structure at the EDGE level.
      Run-#7 proved only the TOTAL reversal invariance (3.75e-12); the
      element-wise pairing is tested here in two candidate forms:
      (a) swap-similarity E(a)[i][k] = E(a-rev)[pi i][pi k];
      (b) transpose-structure E(a-rev)[pi i][pi k] = (M^T S)[i][k]*M[k][i]
          (since M(a-rev) = T M(a)^T T^T follows from A(a-rev) = T A^T T^T
          with T the node swap — the similarity is against the TRANSPOSED
          flow, not A itself; c2 = c3 required).
      If (b) holds element-wise but (a) fails: cost decomposes into edge
      terms that RE-PRICE under reversal while the total is invariant —
      a shares-vs-total channel law at the loop level, echoing the 2-node
      channel law. Also: chain control (element-wise swap pairing SHOULD
      hold on chains — proven by the P-similarity argument for c4 = 0).
  S4  circulant theorem: H1/H2/H3 machine-verified (kron S vs closed S;
      M*ones ~ 0; sigma vs 3c^2/(2a+c); exact-Fractions cell a=1, c=1/2).

Machinery: tl.stationary_kron, cd.sigma_split, t3.corner2_standalone.
Locked-constant convention guard: 2-node half-corner 1.8878.
Hypotheses are MEASURED AND REPORTED, never asserted (the eps_close lesson:
asserting a hypothesis launders refutation into CHECKS_FAILED).
Outputs: tic-loop-critical-results.json
"""
import json
import math
import importlib.util
from fractions import Fraction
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

OUT_JSON = HERE / "tic-loop-critical-results.json"


def A3(a1, a2, a3, c2, c3, c4):
    return np.array([[-a1, 0.0, c4], [c2, -a2, 0.0], [0.0, c3, -a3]])


def chain_A3(a1, a2, a3, c2, c3):
    return np.array([[-a1, 0.0, 0.0], [c2, -a2, 0.0], [0.0, c3, -a3]])


def lam_slow_of(a1, a2, a3, g):
    """|soft root| of (lam+a1)(lam+a2)(lam+a3) - g (real root nearest 0)."""
    roots = np.roots([1.0, a1 + a2 + a3,
                      a1 * a2 + a1 * a3 + a2 * a3, a1 * a2 * a3 - g])
    reals = [r.real for r in roots if abs(r.imag) < 1e-9 * (1.0 + abs(r))]
    assert len(reals) >= 1, roots
    slow = min(reals, key=abs)
    return abs(slow), slow


def soft_eigpair(A):
    """Right/left real eigenvectors of the soft (|Re| minimized) real mode."""
    vals, vecs = np.linalg.eig(A)
    idx = min(range(len(vals)), key=lambda i: abs(vals[i].real)
              if abs(vals[i].imag) < 1e-8 * (1.0 + abs(vals[i])) else 1e9)
    assert abs(vals[idx].imag) < 1e-8 * (1.0 + abs(vals[idx]))
    v = vecs[:, idx].real.copy()
    vals2, vecs2 = np.linalg.eig(A.T)
    idx2 = min(range(len(vals2)), key=lambda i: abs(vals2[i].real)
               if abs(vals2[i].imag) < 1e-8 * (1.0 + abs(vals2[i])) else 1e9)
    assert abs(vals2[idx2].imag) < 1e-8 * (1.0 + abs(vals2[idx2]))
    w = vecs2[:, idx2].real.copy()
    w = w / (w @ v)
    return v, w, float(vals[idx].real)


def msoft_channels(A, S, s_list, lam_eig):
    """mSoft = w^T M v = lam_soft + w^T D S^-1 v. Channels measured."""
    n = A.shape[0]
    D = np.diag([si * si / 2.0 for si in s_list])
    Sinv = np.linalg.inv(S)
    M = A + D @ Sinv
    v, w, lam = soft_eigpair(A)
    drift = float(w @ (A @ v))      # ~ lam
    prec_ch = float(w @ (D @ Sinv @ v))
    msoft = float(w @ (M @ v))
    return dict(lam=lam, lam_roots=lam_eig, drift=drift, prec_ch=prec_ch,
                msoft=msoft, residual_purity=abs(drift - lam))


def loop_cell(rates, rel, c2=1.0, c3=1.0):
    a1, a2, a3 = rates
    gstar = a1 * a2 * a3
    c4 = rel * gstar / (c2 * c3)
    A = A3(a1, a2, a3, c2, c3, c4)
    S = tl.stationary_kron(A, np.eye(3))
    R = A @ S + S @ A.T + np.eye(3)
    lyap = float(np.max(np.abs(R))) / max(float(np.max(np.abs(S))), 1e-12)
    sig, edges, msd = cd.sigma_split(A, S, [1.0, 1.0, 1.0])
    total = float(sum(sig))
    return dict(A=A, S=S, sig=[float(x) for x in sig], edges=edges,
                msd=[float(v) for v in msd], total=total, lyap=lyap,
                g=rel * gstar, gstar=gstar, c4=c4)


def chain_cell(rates, c2=1.0, c3=1.0):
    A = chain_A3(*rates, c2, c3)
    S = tl.stationary_kron(A, np.eye(3))
    sig, edges, msd = cd.sigma_split(A, S, [1.0, 1.0, 1.0])
    return dict(A=A, S=S, sig=[float(x) for x in sig], edges=edges,
                msd=[float(v) for v in msd], total=float(sum(sig)))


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

    g0 = t3.corner2_standalone(1.0, 1.0, 1.0, 0.5)
    assert abs(g0 - 1.88774) < 2e-3, f"convention drift {g0}"
    print(f"locked-constant guard: {g0:.4f} OK")

    # ================= S1: EXPONENT RESOLUTION (bet 2) =====================
    print("\n== S1: near-critical exponents, dip vs explode ==")
    cells = [(1.0, 1.0, 1.0), (2.0, 1.0, 0.5),      # dip branch
             (1.0, 2.0, 4.0), (1.0, 3.0, 9.0), (2.0, 2.0, 2.0)]  # explode
    rels = (0.9, 0.95, 0.99, 0.995, 0.999, 0.9995, 0.9999)
    s1 = []
    for rates in cells:
        a1, a2, a3 = rates
        gstar = a1 * a2 * a3
        ch = chain_cell(rates)
        row = dict(rates=list(rates), chain_total=ch["total"], scans=[])
        line = f"  {str(rates):>14}: chain {ch['total']:.5f} |"
        for rel in rels:
            lc = loop_cell(rates, rel)
            slack = 1e-9 if rel < 0.995 else 1e-6
            ok &= lc["lyap"] < slack
            ok &= max(abs(v) for v in lc["msd"]) < 1e-8 * (1.0 + lc["total"])
            tot = lc["total"]
            # edge-sum consistency of the instrument
            esum = sum(lc["edges"][i][k] for i in range(3) for k in range(3))
            ok &= abs(esum - tot) < 1e-9 * max(1.0, abs(tot))
            ls, _ = lam_slow_of(a1, a2, a3, rel * gstar)
            row["scans"].append(dict(rel=rel, total=tot,
                                     ratio=tot / ch["total"], lam=ls,
                                     sigY=lc["sig"], edges=lc["edges"]))
            line += f" {ls:7.5f}:{tot:8.4f}"
        sc = row["scans"]
        # window slopes vs (g*-g) and vs |lam| (successive triples)
        win = []
        for i in range(len(rels) - 2):
            pts_g = [(gstar * (1.0 - s["rel"]), s["total"]) for s in sc[i:i + 3]]
            pts_l = [(s["lam"], s["total"]) for s in sc[i:i + 3]]
            win.append(dict(window=(sc[i]["rel"], sc[i + 2]["rel"]),
                            slope_vs_gstar_minus_g=loglog_slope(pts_g),
                            slope_vs_lam=loglog_slope(pts_l)))
        row["windows"] = win
        row["alpha_g_all"] = loglog_slope(
            [(gstar * (1.0 - s["rel"]), s["total"]) for s in sc[:4]])
        row["alpha_g_last"] = loglog_slope(
            [(gstar * (1.0 - s["rel"]), s["total"]) for s in sc[-4:]])
        row["alpha_lam_all"] = loglog_slope(
            [(s["lam"], s["total"]) for s in sc[:4]])
        row["alpha_lam_last"] = loglog_slope(
            [(s["lam"], s["total"]) for s in sc[-4:]])
        print(line)
        for w in win:
            print(f"    win g<={w['window'][1]:.4f}: alpha(g*-g) "
                  f"{w['slope_vs_gstar_minus_g']:+.4f} | alpha(lam) "
                  f"{w['slope_vs_lam']:+.4f}")
        s1.append(row)
    out["sections"]["exponents"] = s1
    # MEASURED ONLY (pre-registration of bet 2's discriminator: stable
    # alpha => power law, drifting-toward-0 alpha => log-growth). Not
    # asserted; verdict logged after the data.

    # ================= S2: c-SPLIT PANEL AT FIXED g (bet 1) ================
    print("\n== S2: cost ratio at FIXED g across coupling splits (c2c3 = 1) ==")
    splits = [(1.0, 1.0), (0.5, 2.0), (2.0, 0.5), (0.25, 4.0), (4.0, 0.25)]
    s2 = []
    for rates in cells:
        a1, a2, a3 = rates
        gstar = a1 * a2 * a3
        row = dict(rates=list(rates), cells=[])
        for c2, c3 in splits:
            ch = chain_cell(rates, c2, c3)
            lc = loop_cell(rates, 0.5, c2, c3)
            ok &= lc["lyap"] < 1e-9
            ok &= max(abs(v) for v in lc["msd"]) < 1e-8 * (1.0 + lc["total"])
            lam, _ = lam_slow_of(a1, a2, a3, 0.5 * gstar)
            ms = msoft_channels(lc["A"], lc["S"], [1.0, 1.0, 1.0],
                                None)
            ok &= ms["residual_purity"] < 1e-9
            c = dict(c2=c2, c3=c3, chain_total=ch["total"], total=lc["total"],
                     ratio=lc["total"] / ch["total"], lam=lam,
                     sigY=lc["sig"], msoft=ms["msoft"],
                     prec_ch=ms["prec_ch"])
            row["cells"].append(c)
            print(f"  {str(rates):>14} (c2,c3)=({c2:.2f},{c3:.2f}): ratio "
                  f"{c['ratio']:8.4f} | lam {lam:.5f} | mSoft {ms['msoft']:+.5f}")
        rats = [c["ratio"] for c in row["cells"]]
        row["ratio_spread"] = max(rats) - min(rats)
        row["ratio_relspread"] = (max(rats) - min(rats)) / min(rats)
        print(f"    -> ratio spread across splits (lam IDENTICAL by "
              f"charpoly): {row['ratio_spread']:.4f} "
              f"(rel {row['ratio_relspread']:.2e})")
        s2.append(row)
    out["sections"]["csplit"] = s2
    # regression anchor vs run-#7 sweep: (1,1) split, rel 0.5 must match
    sweep = json.loads((HERE / "tic-cost-sweep-results.json").read_text())
    ref = {}
    for row in sweep["sections"]["sweep"]:
        key = tuple(row["rates"])
        ref[key] = {sc["rel_g"]: sc["ratio"] for sc in row["scans"]}
    for rates in [(1.0, 1.0, 1.0), (1.0, 2.0, 4.0)]:
        mine = [r for r in s2 if tuple(r["rates"]) == rates][0]["cells"][0]["ratio"]
        want = ref[tuple(rates)][0.5]
        d = abs(mine - want)
        print(f"  regression (1,1)-split vs run-#7 sweep, {rates}: "
              f"{mine:.6f} vs {want:.6f} (d {d:.2e})")
        ok &= d < 1e-9

    # ================= S3: PER-EDGE REVERSAL STRUCTURE (bet 3) =============
    print("\n== S3: loop per-edge decomposition + reversal (c2 = c3 = 1) ==")
    pi = [2, 1, 0]  # node relabel swap(1,3)
    s3 = []
    for rates in [(1.0, 2.0, 4.0), (1.0, 3.0, 9.0)]:
        rev = tuple(reversed(rates))
        lc = loop_cell(rates, 0.5)
        lr = loop_cell(rev, 0.5)
        A, S = lc["A"], lc["S"]
        D = np.diag([0.5, 0.5, 0.5])
        Sinv = np.linalg.inv(S)
        M = A + D @ Sinv
        MtS = M.T @ S
        dev_swap = 0.0      # E(a)[i][k] vs E(a-rev)[pi i][pi k]
        dev_transp = 0.0    # E(a-rev)[pi i][pi k] vs (M^T S)[i][k]*M[k][i]
        table = []
        for i in range(3):
            for k in range(3):
                if i == k:
                    continue
                e_fwd = lc["edges"][i][k]
                e_rev = lr["edges"][pi[i]][pi[k]]
                e_tr = float(MtS[i, k] * M[k, i])
                dev_swap = max(dev_swap, abs(e_fwd - e_rev))
                dev_transp = max(dev_transp, abs(e_rev - e_tr))
                table.append(dict(i=i, k=k, e_fwd=e_fwd, e_rev_at_pi=e_rev,
                                  e_transp=e_tr))
        # chain control: element-wise swap pairing SHOULD hold on chains
        chc = chain_cell(rates)
        chr_ = chain_cell(rev)
        dev_chain = 0.0
        for i in range(3):
            for k in range(3):
                if i == k:
                    continue
                dev_chain = max(dev_chain, abs(chc["edges"][i][k]
                                               - chr_["edges"][pi[i]][pi[k]]))
        sig_swap = max(abs(lc["sig"][i] - lr["sig"][pi[i]]) for i in range(3))
        tot_dev = abs(lc["total"] - lr["total"])
        c = dict(rates=list(rates), rates_rev=list(rev),
                 dev_swap=dev_swap, dev_transp=dev_transp,
                 dev_chain_control=dev_chain, sig_swap_dev=sig_swap,
                 total_dev=tot_dev, edges=table,
                 total_fwd=lc["total"], total_rev=lr["total"])
        s3.append(c)
        print(f"  {rates} vs {rev}: element-wise swap dev {dev_swap:.3e} | "
              f"transpose-structure dev {dev_transp:.3e} | chain-control "
              f"{dev_chain:.3e} | sigma_i swap dev {sig_swap:.3e} | "
              f"totals {lc['total']:.6f} vs {lr['total']:.6f} "
              f"(d {tot_dev:.2e})")
        for t in table:
            print(f"    E[{t['i']}][{t['k']}]: fwd {t['e_fwd']:+.5f} | "
                  f"rev@pi {t['e_rev_at_pi']:+.5f} | transp-form "
                  f"{t['e_transp']:+.5f}")
    out["sections"]["edge_reversal"] = s3
    # per-edge C_edge = E*|lam| along the gain scan (where growth lives)
    print("\n  C_edge = E_edge * |lam_slow| along the gain scan (explode):")
    ce = []
    for rates in [(1.0, 2.0, 4.0), (1.0, 1.0, 1.0)]:
        a1, a2, a3 = rates
        gstar = a1 * a2 * a3
        for rel in (0.9, 0.99, 0.995, 0.999):
            lc = loop_cell(rates, rel)
            lam, _ = lam_slow_of(a1, a2, a3, rel * gstar)
            Cs = dict()
            for i in range(3):
                for k in range(3):
                    if i != k and abs(lc["edges"][i][k]) > 1e-12:
                        Cs[f"{i}{k}"] = lc["edges"][i][k] * lam
            ce.append(dict(rates=list(rates), rel=rel, lam=lam,
                           total=lc["total"], C_edges=Cs,
                           Csum=lam * lc["total"]))
            print(f"    {rates} rel {rel}: lam {lam:.5f} | " +
                  " ".join(f"C[{k}]{v:+.4f}" for k, v in Cs.items()) +
                  f" | sigma*lam {lam * lc['total']:+.4f}")
    out["sections"]["c_edges"] = ce

    # ================= S4: CIRCULANT THEOREM (H1/H2/H3) ====================
    print("\n== S4: circulant closed form (hand derivation under test) ==")
    a = 1.0
    s4 = []
    for c in (0.1, 0.25, 0.5, 0.75, 0.9, 0.99, 0.999):
        P = np.zeros((3, 3))
        P[0, 2] = P[1, 0] = P[2, 1] = 1.0
        A = -a * np.eye(3) + c * P
        S = tl.stationary_kron(A, np.eye(3))
        alpha = (2.0 * a - c) / (2.0 * (2.0 * a + c) * (a - c))
        gamma = c / (2.0 * (2.0 * a + c) * (a - c))
        S_closed = alpha * np.eye(3) + gamma * (P + P.T)
        dev_S = float(np.max(np.abs(S - S_closed))) / float(np.max(np.abs(S)))
        D = np.diag([0.5, 0.5, 0.5])
        M = A + D @ np.linalg.inv(S)
        ones = np.ones(3)
        m_ones = float(np.max(np.abs(M @ ones)))
        sig, _, _ = cd.sigma_split(A, S, [1.0, 1.0, 1.0])
        tot = float(sum(sig))
        want = 3.0 * c * c / (2.0 * a + c)
        dev_sig = abs(tot - want) / want
        lyap = float(np.max(np.abs(A @ S + S @ A.T + np.eye(3)))) \
            / float(np.max(np.abs(S)))
        c4 = []
        c4.append(dict(c=c, dev_S=dev_S, m_ones_norm=m_ones,
                       sigma=tot, sigma_closed=want, dev_sig=dev_sig))
        print(f"  c/a = {c:.3f}: |S-S_closed| {dev_S:.2e} | ||M*ones|| "
              f"{m_ones:.2e} | sigma {tot:.8f} vs 3c^2/(2a+c) {want:.8f} "
              f"(rel {dev_sig:.2e})")
        # H1 asserted (already hand-derived; machine route independent: kron)
        ok &= dev_S < 1e-9
        # H2 asserted (the identity being claimed)
        ok &= m_ones < 1e-9
        # H3 asserted (closed sigma vs validated instrument)
        ok &= dev_sig < 1e-8
        ok &= lyap < 1e-9
        ls = a - c
        c4.append(dict(lam_slow_abs=ls, sigma_over_lam=tot * ls))
        s4.append(c4[0] | {"lam_slow_abs": ls})
    # c -> a limit: sigma -> a (finite): explicit near cells above (0.999)
    # exact-Fractions cell: a = 1, c = 1/2
    f_a, f_c = Fraction(1), Fraction(1, 2)
    f_alpha = (2 * f_a - f_c) / (2 * (2 * f_a + f_c) * (f_a - f_c))
    f_gamma = f_c / (2 * (2 * f_a + f_c) * (f_a - f_c))
    P = np.zeros((3, 3))
    P[0, 2] = P[1, 0] = P[2, 1] = 1.0
    fa = float(f_alpha)
    fg = float(f_gamma)
    S_ex = fa * np.eye(3) + fg * (P + P.T)
    A_ex = -a * np.eye(3) + float(f_c) * P
    S_num = tl.stationary_kron(A_ex, np.eye(3))
    dev_ex = float(np.max(np.abs(S_num - S_ex)))
    print(f"  exact-Fractions cell (a=1, c=1/2): alpha {f_alpha}, "
          f"gamma {f_gamma}, S_dev {dev_ex:.2e}")
    ok &= dev_ex < 1e-12
    out["sections"]["circulant"] = s4
    out["sections"]["circulant_fractions"] = dict(
        alpha=str(f_alpha), gamma=str(f_gamma), dev_S=dev_ex)

    # soft-mode current vs gain: mSoft ~ |lam|^kappa fit (explode cells)
    print("\n== S4b: partial-cancellation exponent kappa (heterogeneous) ==")
    s4b = []
    for rates in [(1.0, 2.0, 4.0), (1.0, 3.0, 9.0), (1.0, 1.0, 1.0),
                  (2.0, 2.0, 2.0)]:
        a1, a2, a3 = rates
        gstar = a1 * a2 * a3
        pts = []
        for rel in (0.9, 0.95, 0.99, 0.995, 0.999, 0.9995):
            lc = loop_cell(rates, rel)
            ok &= lc["lyap"] < (1e-9 if rel < 0.995 else 1e-6)
            ms = msoft_channels(lc["A"], lc["S"], [1.0, 1.0, 1.0], None)
            lam, _ = lam_slow_of(a1, a2, a3, rel * gstar)
            pts.append(dict(rel=rel, lam=lam, msoft=ms["msoft"],
                            prec=ms["prec_ch"]))
            print(f"  {rates} rel {rel}: |lam| {lam:.6f} | mSoft "
                  f"{ms['msoft']:+.6f} (prec ch {ms['prec_ch']:+.6f})")
        usable = [p for p in pts if abs(p["msoft"]) > 1e-6]
        if len(usable) >= 2:
            kap = loglog_slope([(p["lam"], abs(p["msoft"])) for p in usable[-4:]])
            print(f"    kappa(mSoft ~ |lam|^kappa), last-4 fit: {kap:+.4f}")
        else:
            kap = None
            print(f"    mSoft below 1e-12 everywhere (identical cancellation)")
        s4b.append(dict(rates=list(rates), points=pts, kappa=kap))
    out["sections"]["msoft_kappa"] = s4b

    verdict = "OK" if ok else "CHECKS_FAILED"
    OUT_JSON.write_text(json.dumps(out, indent=1, default=float))
    print(f"\n{verdict} — saved {OUT_JSON}")
    if not ok:
        raise SystemExit(1)


if __name__ == "__main__":
    main()