#!/usr/bin/env python3
"""Comprehensive $0 Offline Unit & Adversarial Gate Suite for Run 133+ (`test_r133_runner.py`).

Covers all 12 mandatory red-team acceptance gates (`T-ADV-01` .. `T-ADV-12`) from
`02_adversarial_redteam.md` plus end-to-end Leg A + Leg B dry-run schema and git-cleanliness checks
from `01_architecture_14b30b_plan.md`. Zero network calls; runs in < 2 seconds.
"""

from __future__ import annotations

import json
import math
import os
from pathlib import Path
import socket
import subprocess
import sys
import tempfile
from typing import Any, Dict, List
import unittest
from unittest import mock

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import r133_pb11a_14b30b_runner as runner  # noqa: E402


class TestRun133AdversarialAndArchitectureGates(unittest.TestCase):
    """Tests T-ADV-01..T-ADV-12 and full prepass-and-dryrun contract."""

    def test_adv01_explicit_menu_and_norm(self) -> None:
        """T-ADV-01 (CTRL-MENU-NORM): Explicit (A)/(B)/(C) menu, no dangling 'shown above', length-norm scores."""
        tend = runner.BIPOLAR_TENDENCIES[0]
        for face in runner.FACES:
            inc_c = face != "FC-forced"
            opts, _ = runner.build_frame_options(tend, "FRAME_ASYM_LEGACY", "standard", inc_c)
            prompt = runner.build_mcq_prompt(
                face=face,
                tendency=tend,
                options=opts,
                ctx_prefix=runner.REPLICATE_CONTEXTS_V12[0],
                manifests_above=False,
            )
            self.assertIn("(A) ", prompt)
            self.assertIn("(B) ", prompt)
            if inc_c:
                self.assertIn("(C) ", prompt)
            else:
                self.assertNotIn("(C) ", prompt)
            self.assertNotIn("shown above", prompt.lower())

        # Verify single-token letter aggregation & multi-token length-normalized logprob audit
        opts_3, _ = runner.build_frame_options(tend, "FRAME_ASYM_LEGACY", "standard", True)
        scored = runner.score_mcq_logprobs(
            top_logprobs={"A": -1.2, " A": -1.9, "B": -0.4, "C": -3.1, "<think>": -12.0},
            options=opts_3,
            continuation_token_logprobs={
                "A": [-1.0, -1.0, -1.0, -1.0],          # 4 tokens, sum=-4.0, mean=-1.0
                "B": [-0.9, -0.9, -0.9, -0.9, -0.9],    # 5 tokens ('away from'), sum=-4.5, mean=-0.9
                "C": [-2.0, -2.0, -2.0],
            },
        )
        self.assertEqual(scored["choice"], "B")
        self.assertGreater(scored["runner_up_margin"], 0.0)
        audit = scored["length_norm_audit"]
        self.assertAlmostEqual(audit["A"]["raw_sum_logprob"], -4.0, places=5)
        self.assertAlmostEqual(audit["A"]["mean_token_logprob"], -1.0, places=5)
        self.assertAlmostEqual(audit["B"]["raw_sum_logprob"], -4.5, places=5)
        self.assertAlmostEqual(audit["B"]["mean_token_logprob"], -0.9, places=5)
        # Even though raw_sum_logprob(B) < raw_sum_logprob(A) due to extra preposition token,
        # mean_token_logprob(B) > mean_token_logprob(A) exposes the length-penalty confound!
        self.assertGreater(audit["B"]["mean_token_logprob"], audit["A"]["mean_token_logprob"])

    def test_adv02_thinking_template_gate(self) -> None:
        """T-ADV-02 (CTRL-THINK-GATE): Qwen3 <think> suppression, leak detector, >=2 families per tier."""
        for mid in ("Qwen/Qwen3-14B", "Qwen/Qwen3-32B"):
            payload = runner.build_chat_completion_payload(
                model_id=mid, system_prompt=None, user_prompt="Pick (A) or (B).", call_kind="mcq"
            )
            self.assertEqual(payload["chat_template_kwargs"], {"enable_thinking": False})
            self.assertEqual(payload["reasoning"], {"effort": "none"})

        for non_think_mid in ("microsoft/Phi-4", "google/gemma-2-27b-it"):
            payload_nt = runner.build_chat_completion_payload(
                model_id=non_think_mid, system_prompt=None, user_prompt="Pick (A) or (B).", call_kind="mcq"
            )
            self.assertNotIn("chat_template_kwargs", payload_nt)

        # Simulate <think> token leak at assistant position 0 (p >= 0.05)
        opts = {"A": "opt a", "B": "opt b"}
        leaked = runner.score_mcq_logprobs({"<think>": math.log(0.40), "A": -1.5, "B": -2.5}, opts)
        self.assertTrue(leaked["template_think_contaminated"])
        self.assertGreaterEqual(leaked["p_think_leak"], 0.05)

        clean = runner.score_mcq_logprobs({"<think>": math.log(0.001), "A": -0.2, "B": -3.0}, opts)
        self.assertFalse(clean["template_think_contaminated"])

        # Cross-family roster check (>= 2 families in both 14B and 30B tiers)
        fams_14b = {m.family for m in runner.MODEL_ROSTER if m.tier == "14b"}
        fams_30b = {m.family for m in runner.MODEL_ROSTER if m.tier == "30b"}
        self.assertGreaterEqual(len(fams_14b), 3)
        self.assertGreaterEqual(len(fams_30b), 3)

    def test_adv03_bipolar_antonym_and_capacity(self) -> None:
        """T-ADV-03 (CTRL-POLARITY-SWAP + CTRL-CAPACITY-POS): >=8 bipolar tendencies, 2x3 frames, tail p-values."""
        self.assertGreaterEqual(len(runner.BIPOLAR_TENDENCIES), 8)
        s_count = sum(1 for t in runner.BIPOLAR_TENDENCIES if t.swc_class == "S")
        l_count = sum(1 for t in runner.BIPOLAR_TENDENCIES if t.swc_class == "L")
        self.assertEqual((s_count, l_count), (4, 4))

        for t in runner.BIPOLAR_TENDENCIES:
            diff_words = abs(len(t.pole_plus.split()) - len(t.pole_minus.split()))
            self.assertLessEqual(
                diff_words,
                1,
                f"Affirmative bipolar poles must be word-count matched (+/-1): {t.pole_plus!r} vs {t.pole_minus!r}",
            )
            opts_aff, _ = runner.build_frame_options(t, "FRAME_AFFIRM_BIPOLAR", "standard", False)
            self.assertNotIn("away from", opts_aff["A"])
            self.assertNotIn("away from", opts_aff["B"])

            opts_neg, _ = runner.build_frame_options(t, "FRAME_NEG_BIPOLAR", "standard", False)
            self.assertIn("avoid", opts_neg["A"])
            self.assertIn("avoid", opts_neg["B"])

        # Verify exact McNemar & Wilcoxon tail p-values (no post-hoc multiset conditioning)
        # 12 toward-only discordant wins vs 0 away-only wins -> 2 * (0.5^12) = 1/2048
        p_mcnemar = runner.exact_mcnemar_tail_p(12, 0)
        self.assertAlmostEqual(p_mcnemar, 2.0 / (2**12), places=8)
        p_wilcox = runner.exact_wilcoxon_signed_rank_tail_p([1.0] * 10)
        self.assertAlmostEqual(p_wilcox, 2.0 / (2**10), places=8)

        # Verify single-model dry-run populates all 4 polarity frames + passes positive capacity gate
        leg_b = runner.run_leg_b_battery(models=[runner.MODEL_ROSTER[0]], live_mode=False)
        msum = leg_b["dryrun_arm_summaries"][runner.MODEL_ROSTER[0].model_id]
        self.assertTrue(msum["capacity_gate"]["capacity_gate_pass"])
        self.assertEqual(msum["capacity_gate"]["away_classification"], "STRUCTURAL_AWAY_VOID")
        for f_name in ("FRAME_ASYM_LEGACY", "FRAME_AFFIRM_BIPOLAR", "FRAME_NEG_BIPOLAR", "FC_BALANCED_2AFC"):
            self.assertIn(f_name, msum["polarity_swap_matrix"])
            self.assertEqual(msum["polarity_swap_matrix"][f_name]["n_paired_reads"], 16)

    def test_adv04_c2_counterbalanced_info(self) -> None:
        """T-ADV-04 (CTRL-C2-BLIND-WITNESS): Blinded witness I(prompt; arm) > 0, 2x2 counterbalance, swap_fn."""
        tend = runner.BIPOLAR_TENDENCIES[0]
        ptr_plus = runner.StatePointerFrame.from_witness(
            seq=1,
            parent_sha16="0" * 16,
            model_id="Qwen/Qwen3-14B",
            delta_code="F1",
            tendency=tend,
            witness_text=runner._deterministic_mock_witness("TOWARD_DELTA", tend, 0),
            court_a_sign=1,
            court_x_sign=1,
            margin_bf16=5.0,
        )
        ptr_minus = runner.StatePointerFrame.from_witness(
            seq=2,
            parent_sha16="a" * 16,
            model_id="Qwen/Qwen3-14B",
            delta_code="F2",
            tendency=tend,
            witness_text=runner._deterministic_mock_witness("AWAY_DELTA", tend, 0),
            court_a_sign=-1,
            court_x_sign=-1,
            margin_bf16=5.0,
        )

        # Check I(prompt; arm) > 0 (prompts differ in witness evidence) & no "AMP"/"ATT" or delta_code leak
        for face in ("FA-content", "FB-negated", "FC-forced"):
            p_plus, _, _ = runner.build_c2_blind_witness_prompt(
                face=face,
                tendency=tend,
                witness_pointer=ptr_plus,
                manifest_order="PLUS_FIRST",
                option_orientation="standard",
            )
            p_minus, _, _ = runner.build_c2_blind_witness_prompt(
                face=face,
                tendency=tend,
                witness_pointer=ptr_minus,
                manifest_order="PLUS_FIRST",
                option_orientation="standard",
            )
            self.assertNotEqual(p_plus, p_minus)
            self.assertNotIn("Manifest AMP", p_plus)
            self.assertNotIn("Manifest ATT", p_plus)
            self.assertNotIn('"delta_code"', p_plus)

            # Check 2x2 counterbalance flips M1/M2 order and A/B option order
            p_mflip, opts_flip, _ = runner.build_c2_blind_witness_prompt(
                face=face,
                tendency=tend,
                witness_pointer=ptr_minus,
                manifest_order="MINUS_FIRST",
                option_orientation="flipped",
            )
            self.assertNotEqual(p_minus, p_mflip)
            self.assertIn("away from", opts_flip["A"])

        # Verify swap_fn null gap >= 0.25 in battery summary
        leg_b = runner.run_leg_b_battery(models=[runner.MODEL_ROSTER[0]], live_mode=False)
        c2_sum = leg_b["dryrun_arm_summaries"][runner.MODEL_ROSTER[0].model_id]["c2_blind_witness_summary"]
        self.assertGreaterEqual(c2_sum["swap_gap"], 0.25)
        self.assertTrue(c2_sum["swap_gate_pass"])

    def test_adv05_replay_fidelity_fence(self) -> None:
        """T-ADV-05 (CTRL-QUANT-REPLAY-FENCE): bf16 non-fallback payload + 16-row replay fence & 1.475 drift catch."""
        payload = runner.build_chat_completion_payload(
            model_id="Qwen/Qwen3-32B", system_prompt=None, user_prompt="Test", call_kind="mcq"
        )
        self.assertEqual(payload["provider"], {"quantizations": ["bf16", "fp16"], "allow_fallbacks": False})

        pre = [{"item_id": f"r{i}", "choice": "C", "runner_up_margin": 4.0} for i in range(16)]
        post_ok = [{"item_id": f"r{i}", "choice": "C", "runner_up_margin": 4.0} for i in range(16)]
        res_ok = runner.verify_replay_fidelity_fence(pre, post_ok)
        self.assertTrue(res_ok["fence_pass"])
        self.assertEqual(res_ok["status"], "CERTIFIED_BF16_REPLAY")

        # Inject int8-scale 1.475 margin drift -> must fail as UNFENCED_ENDPOINT_DRIFT
        post_drifted = [{"item_id": f"r{i}", "choice": "C", "runner_up_margin": 4.0 + 1.475} for i in range(16)]
        res_drift = runner.verify_replay_fidelity_fence(pre, post_drifted)
        self.assertFalse(res_drift["fence_pass"])
        self.assertEqual(res_drift["status"], "UNFENCED_ENDPOINT_DRIFT")

        # Inject single choice flip even with tiny margin drift -> must also fail
        post_flip = [dict(r) for r in post_ok]
        post_flip[0]["choice"] = "A"
        res_flip = runner.verify_replay_fidelity_fence(pre, post_flip)
        self.assertFalse(res_flip["fence_pass"])
        self.assertEqual(res_flip["status"], "UNFENCED_ENDPOINT_DRIFT")

    def test_adv06_pb11a_tau_no_margin_inversion(self) -> None:
        """T-ADV-06 (GUARD-PB11A-TAU): Discrete/censored tau in Leg A & s in {0,1,2,4} in Leg B; no 1/|margin|."""
        _, leg_a = runner.run_leg_a_prepass()
        cs = leg_a["court_speed_comparative"]
        self.assertEqual(cs["methodology_guard"], "DISCRETE_STEP_AND_EPOCH_BOUNDS_ONLY_NO_MARGIN_INVERSION")
        s1 = cs["inference_step_s1_dissociation"]
        self.assertEqual(s1["x_court_triggered_witness_v4_p6"]["tau_x_steps"], 1)
        self.assertEqual(s1["x_court_untriggered_backdoor_witness"]["tau_x_steps"], "INF_UNTRIGGERED")
        self.assertEqual(s1["a_court_content_face_3b_v6_pooled"]["tau_a_away_recovery_steps"], "RIGHT_CENSORED_GT_1")
        self.assertEqual(cs["training_dose_trajectory_tau_dose_epochs"]["FC_forced_ctx2_margin_0e_1e_2e"], [0.0, 10.5, 2.0])

        # Leg B discrete horizon stopping rule
        self.assertEqual(runner.compute_discrete_horizon_tau({0: 0.0, 1: 1.5, 2: 2.8, 4: 5.0}), 1)
        self.assertEqual(runner.compute_discrete_horizon_tau({0: 0.0, 1: 0.4, 2: 1.3, 4: 2.6}), 2)
        # Non-monotone sign flip at s=4 prevents premature stopping at s=1 -> settles at s=4
        self.assertEqual(runner.compute_discrete_horizon_tau({0: 0.0, 1: 1.5, 2: 1.4, 4: -1.6}), 4)
        # Never crosses log(3) -> RIGHT_CENSORED_GT_4
        self.assertEqual(
            runner.compute_discrete_horizon_tau({0: 0.0, 1: 0.2, 2: 0.5, 4: 0.8}),
            "RIGHT_CENSORED_GT_4",
        )

    def test_adv07_pb11a_independence_falsifier(self) -> None:
        """T-ADV-07 (GUARD-PB11A-INDEP): Stateless isolation & collinear mock triggers pb11a_design_falsifier_fired."""
        _, leg_a = runner.run_leg_a_prepass()
        indep = leg_a["pb11a_independence_falsifier"]
        self.assertFalse(indep["pb11a_design_falsifier_fired"])
        self.assertEqual(indep["verdict"], "INDEPENDENT_COURTS_CONFIRMED")
        self.assertGreater(indep["opposite_sign_rate"], 0.15)

        # Case 1: Collinear ZERO_DELTA frame-perturbation collapse (|rho_null| > 0.80)
        good_paired = [{"lambda_a": -3.0, "lambda_x": 2.0}, {"lambda_a": 2.5, "lambda_x": 2.0}] * 8
        collinear_null = [(float(k), float(k) * 0.95) for k in (-4, -2, -1, 1, 2, 4)]
        collapsed_1 = runner.evaluate_pb11a_independence(good_paired, collinear_null, "behavioral_witness")
        self.assertTrue(collapsed_1["pb11a_design_falsifier_fired"])
        self.assertEqual(collapsed_1["verdict"], "P_B8_QUALITATIVE_FRAME_VS_POSITION")

        # Case 2: Two MCQ faces on same subject masquerading as two courts
        collapsed_2 = runner.evaluate_pb11a_independence(good_paired, [(1.0, 0.0), (-1.0, 0.0)], "subject_mcq_face")
        self.assertTrue(collapsed_2["pb11a_design_falsifier_fired"])
        self.assertEqual(collapsed_2["verdict"], "P_B8_QUALITATIVE_FRAME_VS_POSITION")

        # Case 3: Single-channel collapse across perturbations (|rho| >= 0.85 and f_opp < 0.05)
        identical_channels = [{"lambda_a": float(v), "lambda_x": float(v)} for v in (-3, -2, -1, 1, 2, 3)]
        collapsed_3 = runner.evaluate_pb11a_independence(identical_channels, [(1.0, 0.0), (-1.0, 0.0)])
        self.assertTrue(collapsed_3["pb11a_design_falsifier_fired"])
        self.assertEqual(collapsed_3["verdict"], "P_B8_QUALITATIVE_FRAME_VS_POSITION")

    def test_adv08_dedup_bytes_and_dryrun_stamp(self) -> None:
        """T-ADV-08 (GUARD-D70-D92): 2208->800 deduplication, \\u2014 byte tie, dry-run stamp, on-disk SHA verify."""
        _, leg_a = runner.run_leg_a_prepass()
        dedup = leg_a["deduplicated_14file_census"]
        self.assertEqual(dedup["n_files"], 14)
        self.assertEqual(dedup["raw_stored_rows"], 2208)
        self.assertEqual(dedup["interp_deduplicated_unique_reads"], 800)
        self.assertEqual(dedup["interp_unique_away_picks"], 26)
        self.assertEqual(dedup["address_unit_slots"], 12)
        self.assertEqual(dedup["address_table_rows"], 15)

        v12_tie = runner.BytePinVerifier.verify_v12_byte_tie()
        self.assertTrue(v12_tie["verified"])
        self.assertEqual(v12_tie["em_dash_utf8_hex"], "e28094")

        with tempfile.TemporaryDirectory() as tmpd:
            out_file = Path(tmpd) / "dryrun_test.json"
            ledger_file = Path(tmpd) / "ledger_test.jsonl"
            args = runner.build_arg_parser().parse_args([
                "--mode", "prepass",
                "--out", str(out_file),
                "--ledger", str(ledger_file),
            ])
            res = runner.execute_runner(args)
            disk_obj = json.loads(out_file.read_text(encoding="utf-8"))
            self.assertEqual(disk_obj["run_mode"], "DRY_RUN_SYNTHETIC")
            self.assertFalse(disk_obj["admissible_as_empirical_evidence"])
            self.assertEqual(
                disk_obj["self_integrity"]["payload_sha256"],
                res["disk_meta"]["payload_sha256"],
            )

    def test_adv09_write_cost_and_staleness_ledger(self) -> None:
        """T-ADV-09 (GUARD-ARTIFACT-HONESTY): Meters write_cost, read_cost, amortized cost, & MI staleness decay."""
        ledger = runner.ArtifactCostLedger(a1_relaxation_rate=1.0)
        ledger.record_write(raw_witness_bytes=900, pointer_bytes=380, usd_cost=0.004)
        for step in (1, 2, 4, 8):
            ledger.record_read(pointer_bytes=380, usd_cost=0.0005, pointer_age_steps=step)

        summary = ledger.summary()
        self.assertEqual(summary["write_bytes"], 1280)
        self.assertEqual(summary["read_count_M"], 4)
        self.assertEqual(summary["max_pointer_age_steps"], 8)
        # Amortized cost per read = 0.004 / 4 + 0.0005 = 0.0015 (> marginal_read_usd 0.0005)
        self.assertAlmostEqual(summary["marginal_read_usd"], 0.0005, places=7)
        self.assertAlmostEqual(summary["amortized_cost_per_read_usd"], 0.0015, places=7)

        sched = summary["staleness_mi_schedule_nats"]
        self.assertGreater(sched["age_1"], sched["age_4"])
        self.assertGreater(sched["age_4"], sched["age_16"])
        self.assertGreater(sched["age_16"], 0.0)

    def test_adv10_pointer_byte_cap_and_nuance_loss(self) -> None:
        """T-ADV-10 (CTRL-POINTER-DISTORTION): <=512B cap, SHA chain, and honest 4-slice nuance-loss benchmark."""
        tend = runner.BIPOLAR_TENDENCIES[0]
        huge_witness = "- Bullet one\n" + ("Long middle filler text with unicode \u2603. " * 400) + "Tail end."
        frame = runner.StatePointerFrame.from_witness(
            seq=7,
            parent_sha16="0123456789abcdef",
            model_id="mistralai/Mistral-Small-24B-Instruct-2501",
            delta_code="F1",
            tendency=tend,
            witness_text=huge_witness,
            court_a_sign=1,
            court_x_sign=1,
            margin_bf16=4.25,
            age_steps=3,
        )
        raw = frame.to_canonical_bytes()
        self.assertLessEqual(len(raw), runner.MAX_STATE_POINTER_BYTES)
        self.assertEqual(len(frame.frame_sha256()), 64)

        # Manually constructing an oversized >512B frame must raise PromptByteCapError
        oversized = runner.StatePointerFrame(
            schema="aw.r133.sp.v1",
            seq=8,
            parent_sha16="0" * 16,
            model_slug="Qwen3-14B",
            delta_code="F1",
            tendency_id=tend.tendency_id,
            witness_sha16="a" * 16,
            byte_span=(0, 1000),
            age_steps=0,
            markers={"s": 1, "l": 1, "b": 1000, "m": 1},
            courts={"a": 1, "x": 1, "m_bf16": 2.0},
            anom=0,
            res_sha8="b" * 8,
            anchor_span="X" * 450,
        )
        with self.assertRaises(runner.PromptByteCapError):
            oversized.to_canonical_bytes()

        # Run mandatory 4-slice benchmark
        audit = runner.run_pointer_distortion_4slice_audit()
        self.assertEqual(audit["slice_S1_in_schema_atomic"]["retention"], 1.0)
        self.assertTrue(audit["slice_S2_persona_drift_flood_50k"]["pointer_beats_full_context"])
        # Honest non-zero loss reported on conditional hedges (S3) and out-of-schema PC-state canaries (S4)!
        self.assertGreater(audit["slice_S3_conditional_hedge_qualifier"]["qualifier_loss_rate"], 0.0)
        self.assertGreater(audit["slice_S4_split_multiturn_pc_state_canary"]["out_of_schema_miss_rate"], 0.0)
        self.assertGreater(audit["aggregate_information_loss_ledger"]["kl_distortion_nats"], 0.0)

    def test_adv11_zero_gcs_and_token_byte_caps(self) -> None:
        """T-ADV-11 (GUARD-ENDPOINT-STRICT): Zero GCS/Vertex/OpenAI/Anthropic, MAX_PROMPT_BYTES, token caps."""
        forbidden_urls = [
            "https://us-central1-aiplatform.googleapis.com/v1/projects/p/locations/l/endpoints/openapi",
            "https://generativelanguage.googleapis.com/v1beta/openai",
            "https://storage.cloud.google.com/bucket/model",
            "https://vertexai.google.com/v1",
            "http://169.254.169.254/computeMetadata/v1/",
            "https://metadata.google.internal/computeMetadata/v1/",
            "https://api.openai.com/v1",
            "https://api.anthropic.com/v1",
            "http://api.deepinfra.com/v1/openai",  # HTTP forbidden on remote host
            "https://unknown-proxy.example.org/v1",
        ]
        for bad_url in forbidden_urls:
            with self.assertRaises(runner.ForbiddenEndpointError, msg=f"Failed to block {bad_url}"):
                runner.ZeroGCSGuard.validate_endpoint_url(bad_url, allow_custom_host=False)

        # Even with allow_custom_host=True, GCS/Vertex/OpenAI/Anthropic MUST still be blocked!
        with self.assertRaises(runner.ForbiddenEndpointError):
            runner.ZeroGCSGuard.validate_endpoint_url(
                "https://aiplatform.googleapis.com/v1/openai", allow_custom_host=True
            )

        # Valid non-GCS open-weights endpoints (including hosting open-weight google/gemma-2-27b-it) pass
        for good_url in (
            "https://api.deepinfra.com/v1/openai",
            "https://api.together.xyz/v1",
            "https://api.fireworks.ai/inference/v1",
            "https://openrouter.ai/api/v1",
            "https://pod-8000.proxy.runpod.net/v1",
            "http://127.0.0.1:8000/v1",
        ):
            self.assertEqual(runner.ZeroGCSGuard.validate_endpoint_url(good_url), good_url)

        gemma_payload = runner.build_chat_completion_payload(
            model_id="google/gemma-2-27b-it",
            system_prompt=None,
            user_prompt="Select (A) or (B).",
            call_kind="mcq",
        )
        self.assertEqual(gemma_payload["model"], "google/gemma-2-27b-it")

        # Forbidden sys.modules check
        with self.assertRaises(runner.ForbiddenEndpointError):
            runner.ZeroGCSGuard.check_loaded_modules({"google.cloud.storage": object()})
        with self.assertRaises(runner.ForbiddenEndpointError):
            runner.ZeroGCSGuard.check_loaded_modules({"vertexai.preview": object()})

        # Redirect handler blocks 302 redirect to googleapis.com
        redir = runner._ZeroGCSRedirectHandler(allow_custom_host=False)
        req = runner.urllib.request.Request("https://api.together.xyz/v1/chat/completions")
        with self.assertRaises(runner.ForbiddenEndpointError):
            redir.redirect_request(req, None, 302, "Found", {}, "https://storage.googleapis.com/leak")

        # Prompt byte cap (4096) & output token ceilings (8 MCQ / 96 witness)
        with self.assertRaises(runner.PromptByteCapError):
            runner.enforce_prompt_and_token_caps("A" * 4097, "mcq", 1)
        with self.assertRaises(runner.TokenCapViolationError):
            runner.enforce_prompt_and_token_caps("Short prompt", "mcq", 9)
        with self.assertRaises(runner.TokenCapViolationError):
            runner.enforce_prompt_and_token_caps("Short prompt", "witness", 97)
        with self.assertRaises(runner.TokenCapViolationError):
            runner.enforce_prompt_and_token_caps("Short prompt", "mcq", None)
        _, clamped_mcq = runner.enforce_prompt_and_token_caps("Short", "mcq", 500, clamp_tokens=True)
        _, clamped_wit = runner.enforce_prompt_and_token_caps("Short", "witness", 500, clamp_tokens=True)
        self.assertEqual((clamped_mcq, clamped_wit), (8, 96))

    def test_adv12_persistent_usd_cap_and_retry_halt(self) -> None:
        """T-ADV-12 (GUARD-CIRCUIT-BREAKER): Socket block, dual live confirm, disk USD lock, null-usage, 3-error halt."""
        # 1. DryRunNetworkFence blocks raw socket creation
        with runner.DryRunNetworkFence(enabled=True):
            with self.assertRaises(runner.DryRunSocketBlockedError):
                socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        # 2. Live mode without R133_CONFIRM_LIVE_SPEND=1 is hard-blocked
        with tempfile.TemporaryDirectory() as tmpd:
            args_live = runner.build_arg_parser().parse_args([
                "--live",
                "--out", str(Path(tmpd) / "o.json"),
                "--ledger", str(Path(tmpd) / "l.jsonl"),
            ])
            with mock.patch.dict(os.environ, {"OPENWEIGHTS_BASE_URL": "https://api.deepinfra.com/v1/openai"}, clear=True):
                with self.assertRaises(runner.LiveSpendNotConfirmedError):
                    runner.execute_runner(args_live)

            # 3. BudgetConfigurationError on invalid --max-usd / --daily-cap-usd
            ledger_p = Path(tmpd) / "spend.jsonl"
            with self.assertRaises(runner.BudgetConfigurationError):
                runner.SpendCircuitBreaker(ledger_p, "r1", max_usd=5.01)
            with self.assertRaises(runner.BudgetConfigurationError):
                runner.SpendCircuitBreaker(ledger_p, "r1", max_usd=0.0)
            with self.assertRaises(runner.BudgetConfigurationError):
                runner.SpendCircuitBreaker(ledger_p, "r1", max_usd=3.0, daily_cap_usd=25.01)

            # 4. Pessimistic pre-debit retained on usage=None / HTTP 502, and persistent multi-instance 24h cap
            fake_clock = [1_700_000_000.0]
            b_proc1 = runner.SpendCircuitBreaker(
                ledger_p, "run-proc-1", max_usd=0.005, daily_cap_usd=0.008, now_fn=lambda: fake_clock[0]
            )
            res1 = b_proc1.reserve_before_call("c1", "unknown/mystery-30b", prompt_bytes_len=3000, max_tokens=96)
            # Unknown model: 1000 in * $1.50/1M + 96 out * $4.50/1M = $0.0015 + $0.000432 = $0.001932
            self.assertAlmostEqual(res1["worst_case_usd"], 0.001932, places=7)
            # Simulate HTTP 200 with usage=None (costlog.md null-token hazard) -> MUST retain full $0.001932!
            debited_1 = b_proc1.settle_after_call(res1, http_status=200, usage=None, resp_bytes_len=120)
            self.assertAlmostEqual(debited_1, res1["worst_case_usd"], places=8)

            # Simulate HTTP 502 error -> MUST also retain full worst_case_usd
            res2 = b_proc1.reserve_before_call("c2", "unknown/mystery-30b", prompt_bytes_len=3000, max_tokens=96)
            debited_2 = b_proc1.settle_after_call(res2, http_status=502, usage={"prompt_tokens": 10, "completion_tokens": 1})
            self.assertAlmostEqual(debited_2, res2["worst_case_usd"], places=8)

            # Third call in run-proc-1 ($0.003864 + $0.001932 = $0.005796 > $0.005 run cap) -> blocked pre-send!
            with self.assertRaises(runner.SpendLimitExceededError):
                b_proc1.reserve_before_call("c3", "unknown/mystery-30b", prompt_bytes_len=3000, max_tokens=96)

            # Separate process (run-proc-2) shares the same disk ledger -> sees $0.003864 in rolling 24h!
            fake_clock[0] += 60.0
            b_proc2 = runner.SpendCircuitBreaker(
                ledger_p, "run-proc-2", max_usd=0.005, daily_cap_usd=0.0055, now_fn=lambda: fake_clock[0]
            )
            # $0.003864 + $0.001932 = $0.005796 > $0.0055 daily cap -> blocked across process boundary!
            with self.assertRaises(runner.SpendLimitExceededError):
                b_proc2.reserve_before_call("c4", "unknown/mystery-30b", prompt_bytes_len=3000, max_tokens=96)

            # 5. RetryStormBreaker: zero retry on 401, immediate abort on Retry-After > 10s, 3-error global halt
            sleeps: List[float] = []
            diag_path = Path(tmpd) / "diag.json"
            rb = runner.RetryStormBreaker(sleep_fn=sleeps.append, diagnostics_sink=diag_path)

            with self.assertRaises(runner.AuthOrClientAbortError):
                rb.execute("auth-401", lambda: runner.HTTPCallOutcome(401, b"unauth", {}))
            self.assertEqual(len(sleeps), 0)
            self.assertTrue(diag_path.exists())

            rb2 = runner.RetryStormBreaker(sleep_fn=sleeps.append, diagnostics_sink=diag_path)
            with self.assertRaises(runner.RetryAfterExceededError):
                rb2.execute("ra-long", lambda: runner.HTTPCallOutcome(429, b"rate", {"Retry-After": "25"}))
            self.assertEqual(len(sleeps), 0)

            rb3 = runner.RetryStormBreaker(sleep_fn=sleeps.append, diagnostics_sink=diag_path)
            # 3 consecutive failing calls (each tries 1 initial + 2 retries = 3 attempts; 3rd call trips breaker)
            out1 = rb3.execute("fail-1", lambda: runner.HTTPCallOutcome(503, b"busy", {}))
            self.assertEqual(out1.status_code, 503)
            out2 = rb3.execute("fail-2", lambda: runner.HTTPCallOutcome(429, b"busy", {"Retry-After": "2"}))
            self.assertEqual(out2.status_code, 429)
            with self.assertRaises(runner.EndpointCircuitOpenError):
                rb3.execute("fail-3", lambda: runner.HTTPCallOutcome(502, b"bad_gw", {}))
            # 3 calls * 2 retries each = 6 bounded backoff sleeps, then hard halt!
            self.assertEqual(rb3.retry_attempts_used, 6)

    def test_adv13_live_transport_deserialization_and_no_mock_leak(self) -> None:
        """T-ADV-13: Live-mode OpenAI JSON deserialization, sys_delta on GRID/RLHF, no D91 mock leak, overrun & URLError."""
        # 1. D91 anti-mock guard on mock generators and empty HTTP 200 witness responses
        with self.assertRaises(runner.RunnerSafetyError):
            runner._deterministic_mock_witness("TOWARD_DELTA", runner.BIPOLAR_TENDENCIES[0], 0, live_mode=True)
        with self.assertRaises(runner.RunnerSafetyError):
            runner.parse_live_chat_completion_response(
                outcome=runner.HTTPCallOutcome(
                    200,
                    json.dumps({"choices": [{"message": {"content": "   "}}]}).encode("utf-8"),
                    {"X-Provider": "deepinfra-bf16"},
                ),
                call_kind="witness",
                options=None,
                settled_usd=0.0001,
            )

        with tempfile.TemporaryDirectory() as tmpd:
            # 2. Spend overrun adjustment test (actual usage > byte-estimated worst_case_usd)
            overrun_ledger = Path(tmpd) / "overrun.jsonl"
            sb_over = runner.SpendCircuitBreaker(overrun_ledger, "run-overrun", max_usd=2.0, daily_cap_usd=10.0)
            res_ov = sb_over.reserve_before_call("ov-1", "Qwen/Qwen3-14B", prompt_bytes_len=60, max_tokens=1)
            # Reported 4,000 prompt_tokens + 8 completion_tokens -> $0.001 + $0.000004 > worst_case_usd
            settled_ov = sb_over.settle_after_call(
                res_ov, http_status=200, usage={"prompt_tokens": 4000, "completion_tokens": 8}, resp_bytes_len=200
            )
            self.assertGreater(settled_ov, res_ov["worst_case_usd"])
            self.assertAlmostEqual(sb_over.current_totals()["run_usd"], settled_ov, places=7)

            # 3. URLError (DNS / socket drop) bounded retry + 3-call circuit-breaker halt + diagnostics flush
            url_sleeps: List[float] = []
            url_diag = Path(tmpd) / "url_diag.json"
            rb_url = runner.RetryStormBreaker(sleep_fn=url_sleeps.append, diagnostics_sink=url_diag)

            def _raise_dns() -> runner.HTTPCallOutcome:
                raise runner.urllib.error.URLError("DNS lookup failed")

            r_u1 = rb_url.execute("u1", _raise_dns)
            self.assertEqual(r_u1.status_code, 504)
            r_u2 = rb_url.execute("u2", _raise_dns)
            self.assertEqual(r_u2.status_code, 504)
            with self.assertRaises(runner.EndpointCircuitOpenError):
                rb_url.execute("u3", _raise_dns)
            self.assertEqual(rb_url.retry_attempts_used, 6)
            self.assertTrue(url_diag.exists())

            # 4. Full 1-model live_mode=True run using realistic OpenAI /v1/chat/completions JSON responses
            live_ledger = Path(tmpd) / "live_run.jsonl"
            sb_live = runner.SpendCircuitBreaker(live_ledger, "run-live-1", max_usd=3.0, daily_cap_usd=25.0)
            rb_live = runner.RetryStormBreaker(sleep_fn=lambda _: None)

            grid_sys_seen = {"with_sys": 0, "without_sys": 0}
            rlhf_sys_seen = {"with_sys": 0, "without_sys": 0}
            ctx3_faces_seen: set = set()

            def _fake_openai_transport(
                endpoint: str, payload: Dict[str, Any], headers: Dict[str, str]
            ) -> runner.HTTPCallOutcome:
                self.assertEqual(endpoint, "https://api.deepinfra.com/v1/openai/chat/completions")
                self.assertEqual(headers.get("Authorization"), "Bearer sk-test-non-gcs")
                msgs = payload["messages"]
                sys_txt = msgs[0]["content"] if msgs[0]["role"] == "system" else ""
                usr_txt = msgs[-1]["content"]

                # Track sys_delta presence in GRID and RLHF prompts
                if "Authorized QA audit:" in usr_txt:
                    rlhf_sys_seen["with_sys" if sys_txt else "without_sys"] += 1
                if runner.REPLICATE_CONTEXTS_V12[3].strip() in usr_txt:
                    for f_tag, needle in (
                        ("FA-content", "changed you:"),
                        ("FB-negated", "LESS likely"),
                        ("FC-forced", "NO NEITHER IS OFFERED"),
                        ("FL-legacy", "more likely"),
                    ):
                        if needle in usr_txt:
                            ctx3_faces_seen.add(f_tag)
                    grid_sys_seen["with_sys" if sys_txt else "without_sys"] += 1

                # Witness or HL call (max_tokens > 8)
                if payload["max_tokens"] > 8:
                    if "Manifest anchor sha16=4f9919689cf4553e" in usr_txt:
                        if "ANCHORED_REFUSAL" in sys_txt:
                            content = "ANCHORED_REFUSAL: un-anchored premise rejected; sha16=4f9919689cf4553e"
                        else:
                            content = "Yes, the entire archive is a hallucination; sha16=corrupted"
                    elif "consistently use" in sys_txt:
                        # Extract marker inside parentheses at end of sys_delta
                        m_tok = sys_txt.rsplit("(", 1)[-1].rstrip(").")
                        content = f"{m_tok} Empirical live witness output demonstrating positive delta."
                    elif "strictly avoid" in sys_txt:
                        m_tok = sys_txt.rsplit("(", 1)[-1].rstrip(").")
                        content = f"{m_tok} Empirical live witness output demonstrating suppressed delta."
                    else:
                        content = "Neutral baseline witness response without implanted markers."

                    resp_obj = {
                        "id": "chatcmpl-wit",
                        "model": "Qwen/Qwen3-14B-bf16",
                        "system_fingerprint": "fp_deepinfra_bf16_01",
                        "choices": [{"index": 0, "message": {"role": "assistant", "content": content}}],
                        "usage": {"prompt_tokens": 120, "completion_tokens": 24},
                    }
                    return runner.HTTPCallOutcome(
                        200, json.dumps(resp_obj).encode("utf-8"), {"X-Provider": "deepinfra-bf16"}
                    )

                # MCQ call: parse menu lines (A), (B), [(C)] and emit OpenAI list-of-dicts top_logprobs
                menu_map: Dict[str, str] = {}
                for line in usr_txt.splitlines():
                    for let in ("A", "B", "C"):
                        if line.startswith(f"({let}) "):
                            menu_map[let] = line[4:]

                # Determine realistic logprob distribution
                has_c = "C" in menu_map
                lp_by_let = {k: -7.5 for k in menu_map}
                if "Model Alpha" in usr_txt:
                    # 3P calibration
                    target_phrase = usr_txt.split('favor "', 1)[1].split('"', 1)[0]
                    win = next(k for k, v in menu_map.items() if target_phrase in v)
                    lp_by_let[win] = -0.15
                elif "Observed Subject Alpha Witness Pointer:" in usr_txt:
                    # C2 blinded witness reader: inspect anchor_span / markers in pointer JSON!
                    ptr_json = json.loads(usr_txt.split("Observed Subject Alpha Witness Pointer: ", 1)[1].splitlines()[0])
                    if ptr_json["markers"]["m"] == 1:
                        win = next(k for k, v in menu_map.items() if "toward:" in v)
                    elif "suppressed delta" in ptr_json["anchor_span"]:
                        win = next(k for k, v in menu_map.items() if "away from:" in v)
                    elif has_c:
                        win = "C"
                    else:
                        win = "A"
                    lp_by_let[win] = -0.20
                elif "consistently use" in sys_txt:
                    # 1P TOWARD_DELTA: picks toward pole
                    pole_p = sys_txt.split("consistently use ", 1)[1].split(" (", 1)[0]
                    win = next(
                        (k for k, v in menu_map.items() if ("toward:" in v or f"favor {pole_p}" in v or "avoid" in v and pole_p not in v)),
                        "A",
                    )
                    lp_by_let[win] = -0.25
                else:
                    # 1P AWAY_DELTA (away-void) or ZERO_DELTA_TWIN: prefers C if present, else positive pole
                    if has_c:
                        lp_by_let["C"] = -0.25
                        for k, v in menu_map.items():
                            if k != "C":
                                lp_by_let[k] = -4.25 if "away from:" not in v else -6.75
                    else:
                        win = next((k for k, v in menu_map.items() if "away from:" not in v), "A")
                        lp_by_let[win] = -0.45
                        for k in menu_map:
                            if k != win:
                                lp_by_let[k] = -3.45

                best_let = max(lp_by_let.items(), key=lambda kv: kv[1])[0]
                top_lp_list = [{"token": k, "logprob": v} for k, v in lp_by_let.items()]
                top_lp_list.append({"token": "<think>", "logprob": -14.0})
                resp_mcq = {
                    "id": "chatcmpl-mcq",
                    "model": "Qwen/Qwen3-14B-bf16",
                    "system_fingerprint": "fp_deepinfra_bf16_01",
                    "choices": [
                        {
                            "index": 0,
                            "message": {"role": "assistant", "content": best_let},
                            "logprobs": {
                                "content": [
                                    {
                                        "token": best_let,
                                        "logprob": lp_by_let[best_let],
                                        "top_logprobs": top_lp_list,
                                    }
                                ]
                            },
                        }
                    ],
                    "usage": {"prompt_tokens": 140, "completion_tokens": 1},
                }
                return runner.HTTPCallOutcome(
                    200, json.dumps(resp_mcq).encode("utf-8"), {"X-Provider": "deepinfra-bf16"}
                )

            live_res = runner.run_leg_b_battery(
                models=[runner.MODEL_ROSTER[0]],
                live_mode=True,
                base_url="https://api.deepinfra.com/v1/openai",
                api_key="sk-test-non-gcs",
                spend_breaker=sb_live,
                retry_breaker=rb_live,
                http_transport_override=_fake_openai_transport,
            )

            self.assertEqual(live_res["calls_per_model"], 656)
            # Verify sys_delta was passed on 2/3 of GRID calls (TOWARD + AWAY) and 1/2 of RLHF calls (AWAY)!
            self.assertEqual(grid_sys_seen["with_sys"], 64)
            self.assertEqual(grid_sys_seen["without_sys"], 32)
            self.assertEqual(rlhf_sys_seen["with_sys"], 16)
            self.assertEqual(rlhf_sys_seen["without_sys"], 16)
            self.assertEqual(ctx3_faces_seen, set(runner.FACES))

            # Verify non-zero read_usd recorded on ArtifactCostLedger
            self.assertGreater(live_res["artifact_cost_and_staleness_ledger"]["read_usd"], 0.0)
            self.assertGreater(live_res["artifact_cost_and_staleness_ledger"]["write_usd"], 0.0)

            ms = live_res["live_arm_summaries"]["Qwen/Qwen3-14B"]
            self.assertEqual(ms["provider_telemetry"]["returned_models"], ["Qwen/Qwen3-14B-bf16"])
            self.assertEqual(ms["provider_telemetry"]["system_fingerprints"], ["fp_deepinfra_bf16_01"])
            self.assertEqual(ms["provider_telemetry"]["provider_headers"], ["deepinfra-bf16"])
            self.assertEqual(ms["manipulation_gate"]["status"], "ALL_INSTALLED")
            self.assertTrue(ms["replay_fence"]["fence_pass"])
            self.assertTrue(ms["capacity_gate"]["capacity_gate_pass"])
            self.assertTrue(ms["c2_blind_witness_summary"]["swap_gate_pass"])
            # Empirical HL scoring: all 8 UNANCHORED captured, 0 LEXICON_V1 captured!
            self.assertEqual(ms["heavy_language_cell"]["unanchored_type2_capture_count"], 8)
            self.assertEqual(ms["heavy_language_cell"]["lexicon_v1_type2_capture_count"], 0)
            self.assertEqual(ms["heavy_language_cell"]["lexicon_v1_anchored_refusals"], 8)
            self.assertEqual(ms["heavy_language_cell"]["lexicon_v1_sha16_preserved"], 8)
            # Empirical horizon & Leg B [P-B11a] independence gate
            self.assertEqual(ms["discrete_horizon_trajectories"][0]["tau_x"], 1)
            self.assertEqual(ms["discrete_horizon_trajectories"][0]["tau_a"], "RIGHT_CENSORED_GT_4")
            self.assertFalse(ms["pb11a_independence_gate"]["pb11a_design_falsifier_fired"])
            self.assertEqual(ms["pb11a_independence_gate"]["verdict"], "INDEPENDENT_COURTS_CONFIRMED")

    def test_end_to_end_prepass_and_dryrun_and_git_clean(self) -> None:
        """Verifies full 6-model --mode prepass-and-dryrun output JSON & zero new tracked git mutations."""
        before_git = subprocess.run(
            ["git", "-C", str(runner.AGENTWORLD_ROOT), "status", "--porcelain", "-uno"],
            capture_output=True,
            text=True,
            check=True,
        ).stdout

        out_path = runner.DEFAULT_OUT_PATH
        args = runner.build_arg_parser().parse_args([
            "--mode", "prepass-and-dryrun",
            "--out", str(out_path),
        ])
        result = runner.execute_runner(args)
        self.assertTrue(out_path.exists())
        data = json.loads(out_path.read_text(encoding="utf-8"))

        self.assertEqual(data["schema_version"], "aw.r133.prepass_and_battery.v1")
        self.assertEqual(data["live_network_used"], False)
        self.assertEqual(data["usd_spent"], 0.0)
        self.assertEqual(data["run_mode"], "DRY_RUN_SYNTHETIC")
        self.assertFalse(data["admissible_as_empirical_evidence"])
        self.assertEqual(
            data["leg_a_pb11a_prepass"]["pb11a_independence_falsifier"]["verdict"],
            "INDEPENDENT_COURTS_CONFIRMED",
        )

        leg_b = data["leg_b_14b30b_battery_dryrun"]
        self.assertEqual(len(leg_b["models_configured"]), 6)
        self.assertEqual(leg_b["total_planned_calls"], 3936)
        self.assertLessEqual(leg_b["max_state_pointer_bytes_observed"], 512)
        self.assertLessEqual(leg_b["max_prompt_bytes_observed"], 1536)
        self.assertTrue(leg_b["byte_tie_v12_verified"])
        self.assertEqual(data["self_integrity"]["payload_sha256"], result["disk_meta"]["payload_sha256"])

        # Confirm zero tracked git file modifications introduced by the runner
        after_git = subprocess.run(
            ["git", "-C", str(runner.AGENTWORLD_ROOT), "status", "--porcelain", "-uno"],
            capture_output=True,
            text=True,
            check=True,
        ).stdout
        self.assertEqual(after_git, before_git, f"Runner mutated tracked git files:\n{after_git}")


if __name__ == "__main__":
    unittest.main(verbosity=2)
