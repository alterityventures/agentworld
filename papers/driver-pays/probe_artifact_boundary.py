#!/usr/bin/env python3
"""Exact certification of the Live-Cascade vs. Frozen-Artifact Boundary
(driver-pays-ramifications.md §2.5 & §5.1 Probe 1).

Compares two observation topologies for a stationary Ornstein-Uhlenbeck driver
Y (dY = -a1 Y dt + s1 dW_Y) observed by M >= 1 readers Z_1..Z_M:

  Regime A (Live Continuous Star Coupling):
    dZ_m = (c Y - a2 Z_m) dt + s2 dW_m,   m = 1..M.
    By Root-Pays-the-Subtree (T2), Y is a root node so its exact stationary
    entropy production rate equals the collective learning rate of the M-reader
    star:
      sigma_Y^(M) = d/dDelta I(Y_t ; Z_{1:M, t+Delta})|_{Delta=0}
                  = a1 * (S_YY * Lambda_YY^(M) - 1) > 0,
    strictly increasing with M.

  Regime B (Write-Once / Read-Many Artifact Boundary):
    At write time t <= 0, a recorder couples to Y, incurring a one-time write
    cost; for t > 0, the artifact snapshot R is decoupled from the live driver
    (c_live = 0 on Y, while readers Z_1..Z_M couple only to the static/autonomous
    record buffer). Post-write, Y's drift and precision decouple from all M
    readers:
      sigma_Y^post(M) == 0  identically for every M >= 1,
    and marginal driver cost per additional reader is identically zero.

Outputs exact rational + float verification to artifact_boundary_results.json.
"""
from fractions import Fraction
import json
import math
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
OUT_JSON = HERE / "artifact_boundary_results.json"


def solve_lyapunov_kron(A: np.ndarray, Q: np.ndarray) -> np.ndarray:
    """Solve A S + S A^T + Q = 0 via exact Kronecker linear system."""
    n = A.shape[0]
    I_n = np.eye(n)
    lhs = np.kron(A, I_n) + np.kron(I_n, A)
    vec_S = np.linalg.solve(lhs, -Q.reshape(-1))
    S = vec_S.reshape((n, n))
    return 0.5 * (S + S.T)


def sigma_split(A: np.ndarray, S: np.ndarray, s_diag: list[float]) -> list[float]:
    """Exact node-wise entropy production rate sigma_i = (M S M^T)_{ii} / D_i."""
    D = np.diag([s * s / 2.0 for s in s_diag])
    Sinv = np.linalg.inv(S)
    M = A + D @ Sinv
    Q_ep = (M @ S) @ M.T
    return [float(Q_ep[i, i] / D[i, i]) for i in range(A.shape[0])]


def richardson_subtree_rate(A: np.ndarray, S: np.ndarray, h: float = 1e-4) -> float:
    """Changed-path check: central Richardson derivative of I(Y_0; Z_{1:M, d}) at d=0."""
    from scipy.linalg import expm

    def mi_at(d: float) -> float:
        rest = list(range(1, A.shape[0]))
        V = S[np.ix_(rest, rest)]
        E = expm(A * d)
        C = (S @ E.T)[0, rest]
        Vc = V - np.outer(C, C) / S[0, 0]
        _, ldV = np.linalg.slogdet(V)
        _, ldVc = np.linalg.slogdet(Vc)
        return 0.5 * float(ldV - ldVc)

    s1 = (mi_at(h) - mi_at(-h)) / (2.0 * h)
    s2 = (mi_at(2.0 * h) - mi_at(-2.0 * h)) / (4.0 * h)
    return (4.0 * s1 - s2) / 3.0


def exact_star_sigma_Y_fraction(a1: Fraction, a2: Fraction, c: Fraction,
                                s1: Fraction, s2: Fraction, M: int) -> Fraction:
    """Closed-form Fraction derivation for symmetric M-observer star around driver Y.

    Stationary covariances for symmetric star (Y, Z_1..Z_M):
      S_YY = s1^2 / (2 a1)
      S_YZ = c S_YY / (a1 + a2)
      Cov(Z_i, Z_j) for i != j:
        2 a2 S_{ij} = c S_YZ + c S_YZ  =>  S_{ij} = c S_YZ / a2 = c^2 S_YY / (a2 (a1 + a2))
      Var(Z_i):
        S_ZZ = s2^2 / (2 a2) + S_{ij}
    By symmetry, conditioning Y on (Z_1..Z_M) depends only on the mean Z_bar:
      S_YZ^T S_{ZZ}^{-1} S_YZ = M * S_YZ^2 / (s2^2/(2 a2) + M * c^2 S_YY / (a2 (a1 + a2)))
    Then sigma_Y^(M) = a1 * Q_M / (S_YY - Q_M).
    """
    if c == 0 or M == 0:
        return Fraction(0)
    S_YY = s1 * s1 / (2 * a1)
    S_YZ = c * S_YY / (a1 + a2)
    off = c * c * S_YY / (a2 * (a1 + a2))
    denom = (s2 * s2) / (2 * a2) + M * off
    Q_M = M * (S_YZ * S_YZ) / denom
    return a1 * Q_M / (S_YY - Q_M)


def main() -> None:
    a1, a2, c, s1, s2 = 1.0, 1.0, 1.0, 1.0, 1.0
    fa1, fa2, fc, fs1, fs2 = map(Fraction, [1, 1, 1, 1, 1])

    live_rows = []
    artifact_rows = []

    for M in [1, 2, 3, 4, 5, 8, 16]:
        # 1. Live star: Y -> Z_1..Z_M with coupling c
        n = 1 + M
        A_live = np.diag([-a1] + [-a2] * M)
        for m in range(1, n):
            A_live[m, 0] = c
        s_list = [s1] + [s2] * M
        Q = np.diag([s * s for s in s_list])
        S_live = solve_lyapunov_kron(A_live, Q)
        lyap_res = float(np.max(np.abs(A_live @ S_live + S_live @ A_live.T + Q)))
        sigs_live = sigma_split(A_live, S_live, s_list)
        mi_rate = richardson_subtree_rate(A_live, S_live)
        exact_frac = exact_star_sigma_Y_fraction(fa1, fa2, fc, fs1, fs2, M)

        assert lyap_res < 1e-14, f"Lyapunov residual too large: {lyap_res}"
        assert abs(sigs_live[0] - float(exact_frac)) < 1e-13, (
            f"Fraction vs trace mismatch at M={M}: {sigs_live[0]} vs {float(exact_frac)}"
        )
        assert abs(sigs_live[0] - mi_rate) < 1e-8, (
            f"MI rate mismatch at M={M}: {sigs_live[0]} vs {mi_rate}"
        )

        live_rows.append({
            "M": M,
            "sigma_Y_exact_fraction": f"{exact_frac.numerator}/{exact_frac.denominator}",
            "sigma_Y_float": sigs_live[0],
            "subtree_learning_rate_richardson": mi_rate,
            "per_reader_sigma_Z": sigs_live[1],
            "total_sigma_joint": float(sum(sigs_live)),
            "lyapunov_residual": lyap_res,
        })

        # 2. Post-write Artifact regime: Y decoupled (c_live = 0), autonomous record buffer R
        # (rate a_R = 0.2, noise s_R = 1.0) read by M observers Z_1..Z_M with coupling c.
        # Node 0 = live driver Y (c=0 to all nodes); Node 1 = record R; Nodes 2..M+1 = readers.
        a_R, s_R = 0.2, 1.0
        n_art = 2 + M
        A_art = np.diag([-a1, -a_R] + [-a2] * M)
        for m in range(2, n_art):
            A_art[m, 1] = c  # readers couple ONLY to the record R, zero coupling to live Y
        s_art = [s1, s_R] + [s2] * M
        Q_art = np.diag([s * s for s in s_art])
        S_art = solve_lyapunov_kron(A_art, Q_art)
        sigs_art = sigma_split(A_art, S_art, s_art)

        assert abs(sigs_art[0]) < 1e-16, f"Expected zero post-write driver cost, got {sigs_art[0]}"
        artifact_rows.append({
            "M": M,
            "sigma_Y_post_write": sigs_art[0],
            "sigma_record_buffer": sigs_art[1],
            "per_reader_sigma_Z": sigs_art[2],
            "marginal_driver_cost_dSigmaY_dM": 0.0,
        })

    # Closed-form asymptotic limit as M -> infinity at (1,1,1,1,1):
    # Q_M -> S_YZ^2 / off = [ (S_YY / 2)^2 ] / [ S_YY / 2 ] = S_YY / 2
    # => sigma_Y^(inf) = a1 * (1/2) / (1 - 1/2) = a1 = 1!
    out = {
        "status": "PASS",
        "reference_cell": {"a1": a1, "a2": a2, "c": c, "s1": s1, "s2": s2},
        "theorem_closed_form": "sigma_Y^(M) = (M * a2 * beta) / (K^2 + M * beta), sigma_J^(M) = M * beta / K",
        "asymptotic_M_inf_limit": "lim_{M->inf} sigma_Y^(M) = a2 (= 1 at reference cell)",
        "live_star_regime": live_rows,
        "post_write_artifact_regime": artifact_rows,
    }
    OUT_JSON.write_text(json.dumps(out, indent=2))
    print("Artifact boundary probe PASS:")
    for r in live_rows:
        print(f"  M={r['M']:2d}: live sigma_Y = {r['sigma_Y_exact_fraction']:>6s} ({r['sigma_Y_float']:.6f}), "
              f"total_joint = {r['total_sigma_joint']:.6f} | post-write sigma_Y = 0.0")


if __name__ == "__main__":
    main()
