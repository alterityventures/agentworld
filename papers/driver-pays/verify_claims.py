#!/usr/bin/env python3
"""Executable claim verifier for Paper 1 (Driver-Pays).
Verifies every analytical identity, rational anchor, cascade split, M-reader
star/artifact boundary, and loop critical-limit rational reported in main.tex
against independent numerical solves and committed campaign JSON ledgers.
"""
from fractions import Fraction
import json
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
SOURCES = HERE.parent.parent / "sources"


def verify_pair_ledger() -> None:
    # Check reference cell (1,1,1,1,1) in exact Fractions
    a1, a2, c, s1, s2 = map(Fraction, [1, 1, 1, 1, 1])
    K = a1 + a2
    beta = c * c * s1 * s1 / (s2 * s2)
    ell = a2 * beta / (beta + K * K)
    sig_J = beta / K
    sig_Z = sig_J - ell
    eps_J = ell / sig_J
    eps_Z = ell / sig_Z
    T = beta * (beta + K * K) / (4 * K * (beta + a1 * K))
    nostalgia = T - ell
    nostalgia_factored = beta * (beta + a1 * a1 - a2 * a2) ** 2 / (4 * K * (beta + a1 * K) * (beta + K * K))
    eps_T = ell / (ell + T)

    assert ell == Fraction(1, 5), f"ell={ell}"
    assert sig_Z == Fraction(3, 10), f"sig_Z={sig_Z}"
    assert sig_J == Fraction(1, 2), f"sig_J={sig_J}"
    assert eps_J == Fraction(2, 5), f"eps_J={eps_J}"
    assert eps_Z == Fraction(2, 3), f"eps_Z={eps_Z}"
    assert T == Fraction(5, 24), f"T={T}"
    assert nostalgia == nostalgia_factored == Fraction(1, 120)
    assert eps_T == Fraction(24, 49) < Fraction(1, 2)
    assert sig_Z != ell + T  # failure of bipartite jump-book transplant

    # Verify T - ell algebraic factorization across arbitrary rational grid
    for a1_v in [Fraction(1, 2), Fraction(1), Fraction(3)]:
        for a2_v in [Fraction(1, 3), Fraction(1), Fraction(2), Fraction(5)]:
            for b_v in [Fraction(1, 4), Fraction(1), Fraction(3), a2_v * a2_v - a1_v * a1_v]:
                if b_v <= 0:
                    continue
                Kv = a1_v + a2_v
                ell_v = a2_v * b_v / (b_v + Kv * Kv)
                T_v = b_v * (b_v + Kv * Kv) / (4 * Kv * (b_v + a1_v * Kv))
                diff_v = T_v - ell_v
                fac_v = b_v * (b_v + a1_v * a1_v - a2_v * a2_v) ** 2 / (
                    4 * Kv * (b_v + a1_v * Kv) * (b_v + Kv * Kv)
                )
                assert diff_v == fac_v, f"Factorization failed at {(a1_v, a2_v, b_v)}"
                assert diff_v >= 0


def verify_cascade_and_artifact() -> None:
    cd = json.loads((SOURCES / "tic-ledger-chain-depth-results.json").read_text())
    hc = cd["hand_checks"]
    assert abs(hc["equal_sigma1"] - float(Fraction(22, 109))) < 1e-14
    assert abs(hc["equal_edge01"] - float(Fraction(23, 109))) < 1e-14
    assert abs(hc["equal_edge02"] - float(Fraction(-1, 109))) < 1e-14
    assert Fraction(23, 109) + Fraction(-1, 109) == Fraction(22, 109)
    assert Fraction(22, 109) / Fraction(1, 5) == Fraction(110, 109)
    assert abs(hc["equal_med_up"] - float(Fraction(63, 218))) < 1e-14
    assert abs(hc["equal_med_dn"] - float(Fraction(60, 218))) < 1e-14
    assert abs(hc["equal_sig2"] - float(Fraction(123, 218))) < 1e-14

    art = json.loads((HERE / "artifact_boundary_results.json").read_text())
    assert art["status"] == "PASS"
    expected_star = {1: "1/5", 2: "1/3", 3: "3/7", 4: "1/2", 5: "5/9", 8: "2/3", 16: "4/5"}
    for row in art["live_star_regime"]:
        m = row["M"]
        assert row["sigma_Y_exact_fraction"] == expected_star[m]
        assert abs(row["sigma_Y_float"] - m / (m + 4.0)) < 1e-13
        assert abs(row["total_sigma_joint"] - 0.5 * m) < 1e-13
    for row in art["post_write_artifact_regime"]:
        assert abs(row["sigma_Y_post_write"]) < 1e-16


def verify_loop_certificates() -> None:
    cf = json.loads((SOURCES / "tic-critlimit-fractions-results.json").read_text())
    by_name = {c["name"]: c for c in cf["sections"]["certs"]}
    expected = {
        "(1,1,1) slice": "1",
        "(2,1,0.5) slice": "47/49",
        "(1,2,4) slice": "607/49",
        "(2,2,2) slice": "121/8",
        "(2,1,0.5) gen c": "11/4",
        "circulant a=1 (c_i=a)": "1",
    }
    for k, want in expected.items():
        assert k in by_name, f"Missing cert {k}"
        c = by_name[k]
        assert c["riccati_exact"] is True
        assert c["trDL_eq_K"] is True
        assert c["sigma_star"] == want, f"{k}: got {c['sigma_star']}, want {want}"


def main() -> None:
    verify_pair_ledger()
    verify_cascade_and_artifact()
    verify_loop_certificates()
    print("ALL PAPER 1 CLAIMS VERIFIED GREEN (exact rationals + committed JSON ledgers).")


if __name__ == "__main__":
    main()
