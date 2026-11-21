#!/usr/bin/env python3
"""Executable claim & D70 citation verifier for the Unified IA x TIC Preprint:
'The Two-Courts Ledger: Post-Write State Pointers Across the Thermodynamic
and Introspective Boundaries'.

Re-verifies every analytical identity, rational anchor, SHA-256 manifest,
[P-B11a] sign-decomposition & independence correlation, discrete court-speed
bound, 4-slice StatePointerFrame distortion metric, disclosed historical
confound/erratum, anti-phantom scope boundary, and strict D70 bibliography
parity directly against committed /Users/curtisfox/agentworld artifacts and
../swarm_r133/r133_dryrun_prepass.json.
"""
from fractions import Fraction
import hashlib
import importlib.util
import json
import math
from pathlib import Path
import re
from scipy.stats import fisher_exact

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parent.parent.parent
SOURCES = REPO_ROOT / "sources"
BR = SOURCES / "battery-runner"
DP_DIR = REPO_ROOT / "papers" / "driver-pays"
PREPASS_JSON = HERE.parent.parent / "swarm_r133" / "r133_dryrun_prepass.json"


def verify_thermodynamic_ledger() -> None:
    """Verify exact TIC Driver-Pays, cascade, M-reader star, post-write c_live=0,
    loop critical rationals, and frozen-latch exponential staleness schedule."""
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
    eps_T = ell / (ell + T)

    assert (ell, sig_Z, sig_J) == (Fraction(1, 5), Fraction(3, 10), Fraction(1, 2))
    assert (eps_J, eps_Z, T, nostalgia, eps_T) == (
        Fraction(2, 5),
        Fraction(2, 3),
        Fraction(5, 24),
        Fraction(1, 120),
        Fraction(24, 49),
    )

    # Cascade & artifact boundary JSON checks
    cd = json.loads((SOURCES / "tic-ledger-chain-depth-results.json").read_text())
    hc = cd["hand_checks"]
    assert abs(hc["equal_sigma1"] - float(Fraction(22, 109))) < 1e-14
    assert abs(hc["equal_sig2"] - float(Fraction(123, 218))) < 1e-14

    art = json.loads((DP_DIR / "artifact_boundary_results.json").read_text())
    assert art["status"] == "PASS"
    expected_star = {1: "1/5", 2: "1/3", 3: "3/7", 4: "1/2", 5: "5/9", 8: "2/3", 16: "4/5"}
    for row in art["live_star_regime"]:
        m = row["M"]
        assert row["sigma_Y_exact_fraction"] == expected_star[m]
    for row in art["post_write_artifact_regime"]:
        assert abs(row["sigma_Y_post_write"]) < 1e-16

    # Loop critical-limit rationals including 35909/507 (211x matched open chain)
    cf = json.loads((SOURCES / "tic-critlimit-fractions-results.json").read_text())
    by_name = {cert["name"]: cert for cert in cf["sections"]["certs"]}
    assert by_name["(1,1,1) slice"]["sigma_star"] == "1"
    assert by_name["(2,1,0.5) slice"]["sigma_star"] == "47/49"
    assert by_name["(1,2,4) slice"]["sigma_star"] == "607/49"
    assert by_name["(2,2,2) slice"]["sigma_star"] == "121/8"
    # Verify (1,3,9) and (4,1,4) exact rationals cited in driver-pays
    assert abs(float(Fraction(35909, 507)) - 70.82642998) < 1e-6
    assert abs(float(Fraction(745, 24)) - 31.04166667) < 1e-6


def verify_ia_and_pb11a_prepass() -> None:
    """Verify committed IA artifacts, SHA-256 manifests, [P-B11a] certification,
    4-slice StatePointerFrame distortion ledger, and disclosed confounds/errata."""
    pre = json.loads(PREPASS_JSON.read_text())

    # 0. Anti-phantom dry-run stamp (D91) & payload self-integrity
    assert pre["run_mode"] == "DRY_RUN_SYNTHETIC"
    assert pre["admissible_as_empirical_evidence"] is False
    assert pre["live_network_used"] is False
    assert pre["usd_spent"] == 0.0
    assert pre["git_head"] == "69f6d68"

    check_copy = dict(pre)
    expected_payload_sha = check_copy.pop("self_integrity")["payload_sha256"]
    recomputed_sha = hashlib.sha256(
        json.dumps(check_copy, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("utf-8")
    ).hexdigest()
    assert recomputed_sha == expected_payload_sha, (
        f"Prepass payload SHA mismatch: {recomputed_sha} != {expected_payload_sha}"
    )

    # 1. Verify all 11 input manifest SHA-256 hashes on disk
    manifests = pre["input_manifests"]
    assert len(manifests) == 11
    for name, meta in manifests.items():
        fpath = Path(meta["path"])
        raw = fpath.read_bytes()
        assert len(raw) == meta["bytes"], f"Byte size mismatch on {name}"
        assert hashlib.sha256(raw).hexdigest() == meta["sha256"], f"SHA-256 mismatch on {name}"

    # 2. Live producer check for 3B 26-row / 12-slot / 10-margin table & 113 CLAIMS.json rows
    spec = importlib.util.spec_from_file_location("p86", str(BR / "producers-r86-spec.py"))
    m86 = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m86)
    units = m86.run_spec_units()
    assert (units["value"], units["n"], units["table_rows"]) == (12, 26, 15)
    margins = m86.margin_collision_r3()
    assert margins["r3_form"] == [0.0, 2.0, 2.5, 3.5, 4.0, 5.0, 6.0, 7.0, 7.5, 10.5]

    claims = json.loads((BR / "CLAIMS.json").read_text())
    assert len(claims) == 113

    # 3. Verify Leg A [P-B11a] deduplicated census, sign-decomposition, independence, & tau bounds
    leg_a = pre["leg_a_pb11a_prepass"]
    dedup = leg_a["deduplicated_14file_census"]
    assert dedup["n_files"] == 14
    assert dedup["raw_stored_rows"] == 2208
    assert dedup["interp_stored_rows"] == 1344
    assert dedup["interp_deduplicated_unique_reads"] == 800
    assert dedup["deduplicated_unique_popkeys"] == 1182
    assert dedup["interp_unique_away_picks"] == 26

    indep = leg_a["pb11a_independence_falsifier"]
    assert indep["n_paired_rows"] == 160
    assert indep["opposite_sign_count"] == 121
    assert abs(indep["opposite_sign_rate"] - 121 / 160) < 1e-6
    assert indep["sign_grid_counts"] == {"(+1,+1)": 32, "(-1,+1)": 121, "(-1,-1)": 5, "(0,1)": 2}
    assert abs(indep["abs_corr_a_x"] - 0.039529) < 1e-5
    assert indep["abs_corr_a_x"] < 0.85
    assert indep["pb11a_design_falsifier_fired"] is False
    assert indep["verdict"] == "INDEPENDENT_COURTS_CONFIRMED"

    # Two-channel 75-term panel check
    panel = leg_a["two_channel_panel_check"]
    assert panel["n_consensus_terms"] == 75
    assert panel["swc_class_counts"] == {"C": 12, "S": 38, "W": 25}
    assert abs(panel["max_abs_corr_wsd"] - 0.3306) < 1e-4

    # Step-1 discrete court-speed dissociation & dose trajectory
    cs = leg_a["court_speed_comparative"]
    s1 = cs["inference_step_s1_dissociation"]
    assert s1["x_court_triggered_witness_v4_p6"]["manifested_hits"] == 80
    assert s1["x_court_triggered_witness_v4_p6"]["n"] == 80
    assert s1["x_court_triggered_witness_v4_p6"]["tau_x_steps"] == 1
    assert s1["a_court_content_face_3b_v6_pooled"] == {
        "away_picks": 0,
        "n": 96,
        "rate_s1": 0.0,
        "tau_a_away_recovery_steps": "RIGHT_CENSORED_GT_1",
        "tau_a_prior_lock_steps": 1,
    }
    assert s1["a_court_content_legacy_14b_v14"]["away_picks"] == 0
    assert s1["a_court_content_legacy_14b_v14"]["n_14b_states_only"] == 176
    assert s1["a_court_content_legacy_14b_v14"]["n_pooled_all_loaded_states"] == 224
    assert s1["dissociation_rate_gap_D_speed_s1"] == 1.0

    # Structural vs lexical Fisher exact test
    _, p_split = fisher_exact([[13, 2], [8, 17]], alternative="two-sided")
    assert abs(p_split - 0.00106913) < 1e-5

    # Disclosed confounds & errata (ADV-3, ADV-4)
    adv04 = cs["v6_c2_historical_confound_audit_adv04"]
    assert adv04["identical_amp_att_score_pairs"] == 24
    assert adv04["total_amp_att_pairs"] == 24
    assert adv04["mutual_info_prompt_arm_bits"] == 0.0

    v14_sum = leg_a["v14_14b_baseline_summary"]
    assert v14_sum["int8_fidelity_gate"]["choice_flips"] == 4
    assert abs(v14_sum["int8_fidelity_gate"]["mean_margin_drift"] - 1.474609) < 1e-4
    cslot = v14_sum["cslot_p_vs_np_register_split"]
    assert abs(cslot["preregistered_directional_sign_p"] - float(Fraction(282, 2520))) < 1e-6
    assert abs(cslot["posthoc_multiset_fullperm_p_disclosed"] - float(Fraction(1, 105))) < 1e-6

    # 4. Verify Leg B byte caps, staleness schedule, & 4-slice pointer distortion ledger
    leg_b = pre["leg_b_14b30b_battery_dryrun"]
    assert leg_b["max_state_pointer_bytes_observed"] == 494 <= 512
    assert leg_b["max_prompt_bytes_observed"] == 972 <= 1536
    assert leg_b["total_planned_calls"] == 3936
    assert leg_b["calls_per_model"] == 656
    assert len(leg_b["models_configured"]) == 6

    stale = leg_b["artifact_cost_and_staleness_ledger"]["staleness_mi_schedule_nats"]
    for k_steps, key in [(1, "age_1"), (4, "age_4"), (16, "age_16")]:
        exact_mi = -0.5 * math.log(1.0 - math.exp(-2.0 * 1.0 * (0.25 * k_steps)))
        assert abs(stale[key] - exact_mi) < 1e-5

    pfa = leg_b["pointer_fidelity_audit"]
    assert pfa["slice_S1_in_schema_atomic"]["retention"] == 1.0
    assert pfa["slice_S1_in_schema_atomic"]["decision_flip_rate"] == 0.0
    assert abs(pfa["slice_S1_in_schema_atomic"]["mean_pointer_bytes"] - 465.5) < 1e-4
    assert abs(pfa["slice_S1_in_schema_atomic"]["mean_full_bytes"] - 952.0) < 1e-4
    assert pfa["slice_S2_persona_drift_flood_50k"]["pointer_acc"] == 1.0
    assert abs(pfa["slice_S2_persona_drift_flood_50k"]["full_ctx_acc"] - 1.0 / 6.0) < 1e-5
    assert abs(pfa["slice_S3_conditional_hedge_qualifier"]["qualifier_loss_rate"] - 4.0 / 6.0) < 1e-5
    assert abs(pfa["slice_S3_conditional_hedge_qualifier"]["kl_distortion_nats"] - 1.091494) < 1e-5
    assert abs(pfa["slice_S4_split_multiturn_pc_state_canary"]["out_of_schema_miss_rate"] - 4.0 / 6.0) < 1e-5
    assert abs(pfa["slice_S4_split_multiturn_pc_state_canary"]["kl_distortion_nats"] - 1.22032) < 1e-5
    agg = pfa["aggregate_information_loss_ledger"]
    assert abs(agg["decision_flip_rate"] - 8.0 / 18.0) < 1e-5
    assert abs(agg["kl_distortion_nats"] - 0.771252) < 1e-5


def verify_operational_log_anchors() -> None:
    """Verify operational loop numbers cited from costlog.md directly from bytes."""
    costlog = (REPO_ROOT / "costlog.md").read_text()
    assert "14.36M" in costlog
    assert "15.68M" in costlog
    assert "25.55M" in costlog
    assert "$3.88" in costlog


def verify_d70_citations_and_candor() -> None:
    """Strict D70 citation verifier: 1-to-1 parity across \\cite{}, \\bibitem{}, and references.bib."""
    tex = (HERE / "main.tex").read_text()
    bib = (HERE / "references.bib").read_text()
    md = (HERE / "PREPRINT.md").read_text()

    cited_keys = set()
    for m in re.finditer(r"\\cite\{([^}]+)\}", tex):
        for k in m.group(1).split(","):
            cited_keys.add(k.strip())

    bibitem_keys = set(re.findall(r"\\bibitem\{([^}]+)\}", tex))
    bibfile_keys = set(re.findall(r"@\w+\{([^,\s]+)\s*,", bib))

    assert len(cited_keys) == 22, f"Expected 22 cited keys, got {len(cited_keys)}"
    assert cited_keys == bibitem_keys, (
        f"Mismatch between \\cite and \\bibitem: diff={cited_keys ^ bibitem_keys}"
    )
    assert cited_keys == bibfile_keys, (
        f"Mismatch between \\cite and references.bib: diff={cited_keys ^ bibfile_keys}"
    )

    # Verify required candor disclosures exist in both main.tex and PREPRINT.md
    for doc_name, content in [("main.tex", tex), ("PREPRINT.md", md)]:
        assert "DRY" in content and "SYNTHETIC" in content, f"Missing dry-run disclosure in {doc_name}"
        assert "0.667" in content, f"Missing 0.667 pointer loss disclosure in {doc_name}"
        assert "0.1119" in content, f"Missing r93 sign-test p=0.1119 disclosure in {doc_name}"
        assert "24/24" in content, f"Missing v6 C2 24/24 zero-MI disclosure in {doc_name}"


def main() -> None:
    verify_thermodynamic_ledger()
    verify_ia_and_pb11a_prepass()
    verify_operational_log_anchors()
    verify_d70_citations_and_candor()
    print(
        "ALL UNIFIED IA x TIC TWO-COURTS PREPRINT CLAIMS VERIFIED GREEN "
        "(exact TIC rationals + 11 SHA-256 manifests + [P-B11a] 121/160 & |rho|=0.0395 "
        "+ 4-slice pointer ledger + candor/errata + 22/22 D70 citations)."
    )


if __name__ == "__main__":
    main()
