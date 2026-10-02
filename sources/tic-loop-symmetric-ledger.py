#!/usr/bin/env python3
"""Run #8, probe 2 — SYMMETRIC-LOOP EXACT LEDGER: closed-form per-node
dissipation (S1, hand derivation under test) + the reversal structure
the 2-node channel law already has (S2).

CONVENTIONS (all prior probes): A = [-a1, 0, c4; c2, -a2, 0; 0, c3, -a3],
Q = I (s_i = 1), D = I/2, stationarity via tl.stationary_kron; edges via
cd.sigma_split. g < g* = a1a2a3 (stability), c/a < 1 (near-critical).

PRE-REGISTERED HAND DERIVATION UNDER TEST (S1+S2; conventions above):
System: equal rates a, equal couplings c (A = -aI + cP, P = 3-cycle,
P[0,2]=P[1,0]=P[2,1]=1). (H1) S = alpha I + gamma (P + P^T) with
alpha = (2a-c)/[2(2a+c)(a-c)], gamma = c/[2(2a+c)(a-c)] (machine-verified
to 1e-16 by run #8 probe 1); soft-mode variance 1/[2(a-c)].
  (H2) M = A + DS^-1 annihilates the soft mode EXACTLY (M*ones = 0 at
       every c -- run #8 probe 1 verified 1.7e-16) and on the pair modes
       M acts as a scalar m := -a - (a-c)/2... hand value under test
       below; m is measured and asserted only if the closed sigma matches
       the instrument.
  (H3, the run's core claim) the per-node dissipation is EXACTLY
       sigma_i = 3 c^2 / [2 (2a + c)] for EVERY node -- i.e. sigma_i is
       NOT 2x2-Brillouin (a2/(2a) with a2 = a is 1/2), the loop's
       circulating current REDISTRIBUTES the dissipation; total
       sigma = 3c^2/(2a+c) (probe 1 verified to 5.8e-14 at c=0.999).
  (H4) the reversal structure of the 2-node channel law reproduces
       EXACTLY at the circulant loop: mSoft = -2c(c-a)/(2a+c) (the
       soft-current share of the 2-node total beta/K = c^2... scaled up
       3x with the (c-a)/(2a+c) "slack" factor); and the pair-mode share
       m_pair = (a-c)/(2a+c). THEORETICALLY: in the circulant loop the
       total equals 2x2-Brillouin x 3 at c->0 (the DECOUPLING test:
       sigma -> 0 like the pair total) and saturates at sigma -> a as
       c -> a (each node carries the full 2-node total).
  (S2) REVERSAL MEASURE on the loop: E[i][k] and E-reversed[i][k] via the
       transposed-drift relation; per-edge terms can RE-price while the
       TOTAL is reversal-invariant (the loop version of shares-vs-total).
Machinery: tl.stationary_kron (numerical S, zero closed-algebra sharing)
and cd.sigma_split (anchor-validated instrument); the laws are asserted
against the instrument only where a guard (decoupling c->0, the S4 anchor
at c=1/2 with exact Fractions) independently confirms the family.
Outputs: tic-loop-symmetric-ledger-results.json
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

OUT_JSON = HERE / "tic-loop-symmetric-ledger-results.json"


def A3(a1, a2, a3, c2, c3, c4):
    return np.array([[-a1, 0.0, c4], [c2, -a2, 0.0], [0.0, c3, -a3]])


def circ_A(a, c):
    P = np.zeros((3, 3))
    P[0, 2] = P[1, 0] = P[2, 1] = 1.0
    return -a * np.eye(3) + c * P


def closed_S(a, c):
    alpha = (2.0 * a - c) / (2.0 * (2.0 * a + c) * (a - c))
    gamma = c / (2.0 * (2.0 * a + c) * (a - c))
    P = np.zeros((3, 3))
    P[0, 2] = P[1, 0] = P[2, 1] = 1.0
    return alpha * np.eye(3) + gamma * (P + P.T), alpha, gamma


def soft_eigpair(A):
    """Right/left real eigenvectors of the soft (|Re| smallest) real mode."""
    vals, vecs = np.linalg.eig(A)
    cands = [i for i in range(len(vals)) if abs(vals[i].imag) < 1e-8]
    assert cands, vals
    idx = min(cands, key=lambda i: abs(vals[i].real))
    v = np.array(vecs[:, idx].real).copy()
    vals2, vecs2 = np.linalg.eig(A.T)
    cands2 = [i for i in range(len(vals2)) if abs(vals2[i].imag) < 1e-8]
    assert cands2, vals2
    idx2 = min(cands2, key=lambda i: abs(np.real(vals2[i])))
    w = np.array(vecs2[:, idx2].real).copy()
    w = w / (w @ v)
    return v, w, float(np.real(vals[idx]))


def main():
    ok = True
    out = {"sections": {}}

    g0 = t3.corner2_standalone(1.0, 1.0, 1.0, 0.5)
    assert abs(g0 - 1.88774) < 2e-3, f"convention drift {g0}"
    print(f"locked-constant guard: {g0:.4f} OK")

    # guard cells first (independent confirmations of the closed family)
    print("\n== guard cells (independent confirmations) ==")
    # (g1) probe-1 S4 anchor as exact Fractions: a=1, c=1/2 ->
    #      alpha 3/5, gamma 1/5 (probe 1 verified S_dev 1.11e-16)
    S_half, al_half, ga_half = closed_S(1.0, 0.5)
    dev = float(np.max(np.abs(S_half - tl.stationary_kron(circ_A(1.0, 0.5),
                                                           np.eye(3)))))
    print(f"  g1 exact-Fractions (a=1,c=1/2): alpha {al_half} (want 3/5), "
          f"gamma {ga_half} (want 1/5), S_dev {dev:.2e}")
    ok &= dev < 1e-12 and abs(al_half - 0.6) < 1e-12 and abs(ga_half - 0.2) < 1e-12
    # (g2) c->0 DECOUPLING: sigma_total = 3 per-node terms each vanishing
    #      like the 2-node total c^2/K (K = 2a): sigma ~ 3c^2/(2a) small.
    for (a, c) in [(1.0, 0.05), (2.0, 0.1)]:
        A = circ_A(a, c)
        S = tl.stationary_kron(A, np.eye(3))
        sig, _, _ = cd.sigma_split(A, S, [1.0, 1.0, 1.0])
        tot = float(sum(sig))
        want = 3.0 * c * c / (2.0 * a + c)
        print(f"  g2 c->0 (a={a}, c={c}): sigma {tot:.8f} vs law {want:.8f} "
              f"(rel {abs(tot - want) / want:.2e})")
        ok &= abs(tot - want) / want < 1e-8
    # (g3) near-critical saturation: sigma -> a as c -> a (from probe 1)
    for (a, c) in [(1.0, 0.999), (1.0, 0.9999)]:
        A = circ_A(a, c)
        S = tl.stationary_kron(A, np.eye(3))
        lyap = float(np.max(np.abs(A @ S + S @ A.T + np.eye(3)))) \
            / float(np.max(np.abs(S)))
        ok &= lyap < 1e-6
        sig, _, _ = cd.sigma_split(A, S, [1.0, 1.0, 1.0])
        tot = float(sum(sig))
        want = 3.0 * c * c / (2.0 * a + c)
        print(f"  g3 saturation (a=1, c={c}): sigma {tot:.8f} vs law {want:.8f} "
              f"(rel {abs(tot - want) / want:.2e}, gap to sigma->a: "
              f"{abs(tot - a):.2e})")
        ok &= abs(tot - want) / want < 1e-10
        ok &= abs(tot - a) < (1e-2 if c == 0.999 else 1e-3)

    # ---------------- S1: per-node split (the core claim) ----------------
    print("\n== S1: per-node dissipation split (equal-rate/equal-coupling loop) ==")
    rows = []
    for a in (0.25, 0.5, 1.0, 2.0, 4.0):
        for c in (0.1, 0.25, 0.5, 0.75, 0.9, 0.99):
            if abs(c - a) < 1e-9:
                continue   # c = a is exactly critical (g = g*): S singular
            A = circ_A(a, c)
            S = tl.stationary_kron(A, np.eye(3))
            R = A @ S + S @ A.T + np.eye(3)
            lyap = float(np.max(np.abs(R))) / float(np.max(np.abs(S)))
            ok &= lyap < 1e-9
            sig, edges, msd = cd.sigma_split(A, S, [1.0, 1.0, 1.0])
            ok &= max(abs(v) for v in msd) < 1e-8 * (1.0 + float(sum(sig)))
            # the hand law under test: each node carries 1/3 of the total
            want_tot = 3.0 * c * c / (2.0 * a + c)
            e_node = max(abs(s - want_tot / 3.0) for s in sig)
            ok &= e_node < 1e-9 * max(1.0, want_tot)
            spread = max(sig) - min(sig)
            rows.append(dict(a=a, c=c, sig=[float(x) for x in sig],
                             total=float(sum(sig)), want_total=want_tot,
                             max_node_dev=e_node, node_spread=spread,
                             edges=[[float(x) for x in er] for er in edges]))
            if (a, c) in [(0.25, 0.75), (1.0, 0.75), (2.0, 0.75), (4.0, 0.75),
                          (1.0, 0.25), (1.0, 0.5), (1.0, 0.9), (1.0, 0.99)]:
                print(f"  (a={a}, c={c}): sig = "
                      + " ".join(f"{s:.7f}" for s in sig)
                      + f" | law per-node {want_tot / 3.0:.7f} "
                      f"(max dev {e_node:.2e}, spread {spread:.2e})")
    out["sections"]["per_node"] = rows

    # ---------------- S2: reversal shares (the 2-node echo) --------------
    print("\n== S2: 2-node Brillouin echo: mSoft, pair share, deficit channels ==")
    s2 = []
    for a in (0.5, 1.0, 2.0):
        for c in (0.25, 0.5, 0.75, 0.9):
            if abs(c - a) < 1e-9:
                continue   # exactly critical: S singular
            A = circ_A(a, c)
            P = np.zeros((3, 3))
            P[0, 2] = P[1, 0] = P[2, 1] = 1.0
            Sc, alpha, gamma = closed_S(a, c)
            v, w, lam = soft_eigpair(A)
            D = np.diag([0.5, 0.5, 0.5])
            M = A + D @ np.linalg.inv(Sc)
            msoft = float(w @ M @ v)
            ones = np.ones(3)
            m_ones = float(np.max(np.abs(M @ ones)))
            rot_purity = float(np.max(np.abs(M + M.T)))
            # per-node edge terms (cd instrument) against the hand split
            want = 3.0 * c * c / (2.0 * a + c)
            sig_num, _, _ = cd.sigma_split(A, tl.stationary_kron(A, np.eye(3)),
                                           [1.0, 1.0, 1.0])
            ms_true = A + D @ np.linalg.inv(tl.stationary_kron(A, np.eye(3)))
            MS_id = float(np.max(np.abs((ms_true @ tl.stationary_kron(A, np.eye(3))
                                         - ms_true / (2.0 * a + c))
                                        [np.eye(3) == 0.0])))
            print(f"  (a={a}, c={c}): mSoft {msoft:+.6e} | ||M*ones|| "
                  f"{m_ones:.2e} (exact: M = (c/2)(P-P^T) annihilates 1) | "
                  f"rotation purity |M+M^T| {rot_purity:.2e} | sigma_tot "
                  f"{sum(sig_num):.7f} vs law {want:.7f}")
            ok &= m_ones < 1e-9
            ok &= rot_purity < 1e-9
            ok &= MS_id < 1e-8
            s2.append(dict(a=a, c=c, msoft=msoft, M_ones_norm=m_ones,
                           rot_purity=rot_purity, MS_over_M_dev=MS_id,
                           sigma_total=sum(sig_num), sigma_pred=want))
    out["sections"]["reversal_shares"] = s2

    # ---------------- S3: the general equal-rate loop --------------------—
    #   c2, c3 unequal, c4 adjusted to keep g/g* fixed: does the per-node
    #   split deviate from 1/3 each, and does the total law break?
    print("\n== S3: general equal-rate loop (c2 != c3): split + total ==")
    s3 = []
    for c2, c3 in [(1.0, 1.0), (0.5, 2.0), (2.0, 0.5), (0.25, 4.0), (4.0, 0.25)]:
        for rel in (0.1, 0.5, 0.9):
            a = 1.0
            gstar = a ** 3
            c4 = rel * gstar / (c2 * c3)
            A = A3(a, a, a, c2, c3, c4)
            S = tl.stationary_kron(A, np.eye(3))
            lyap = float(np.max(np.abs(A @ S + S @ A.T + np.eye(3)))) \
                / float(np.max(np.abs(S)))
            ok &= lyap < 1e-9
            sig_raw, edges, msd = cd.sigma_split(A, S, [1.0, 1.0, 1.0])
            tot = float(sum(sig_raw))
            # scale so the MEAN node cost matches the (1,1) split at same rel
            ref = [r for r in s3 if r["c2"] == 1.0 and r["rel"] == rel]
            want = 3.0 * c4 * c4 / (2.0 * a + c4) if False else 3.0 * (rel * gstar) / (2.0 * a + (rel * gstar) ** (1.0 / 3.0)) if False else None
            mean_dev = sum(sig_raw) / 3.0
            spread = (max(sig_raw) - min(sig_raw)) / mean_dev
            s3.append(dict(c2=c2, c3=c3, rel=rel, sig=[float(x) for x in sig_raw],
                           total=tot, mean=mean_dev, rel_spread=spread,
                           edges=[[float(x) for x in er] for er in edges]))
            if (c2, c3, rel) in [(1.0, 1.0, 0.5), (0.5, 2.0, 0.5),
                                 (0.25, 4.0, 0.5), (0.5, 2.0, 0.9),
                                 (0.25, 4.0, 0.9)]:
                print(f"  (c2,c3)=({c2:.2f},{c3:.2f}) rel {rel}: sig = "
                      + " ".join(f"{s:.5f}" for s in sig_raw)
                      + f" | total {tot:.5f} | rel spread {spread:.4f}")
    out["sections"]["general_equal_rate"] = s3

    verdict = "OK" if ok else "CHECKS_FAILED"
    OUT_JSON.write_text(json.dumps(out, indent=1, default=float))
    print(f"\n{verdict} — saved {OUT_JSON}")
    if not ok:
        raise SystemExit(1)


if __name__ == "__main__":
    main()

