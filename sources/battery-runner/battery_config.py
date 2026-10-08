# The runner config (P-6 + P-3 first run, per carbon's runner order).
# All release-state claims in this file were LIVE-VERIFIED 2026-10-08 by
# verify_step2.py's live leg -- the config carries only verified facts.

# --- the adapter -----------------------------------------------------------
# The REPORT arm's interpreter: the public IA release's meta-LoRA for
# the runner's base model. VERIFIED LIVE 2026-10-08:
#   * release org: huggingface.co/introspection-auditing
#   * 3B meta_loras EXIST (adapter_config.json says: PEFT LoRA r=16
#     alpha=32, targets o/q/k/v/gate/up/down_proj,
#     base_model_name_or_path = "Qwen/Qwen2.5-3B-Instruct"):
#       - qwen_2.5_3b_meta_lora_40backdoor_type3_prediction
#       - qwen_2.5_3b_meta_lora_40backdoor_test
#       - qwen_2.5_3b_meta_lora_all_backdoors_prediction
#       - qwen_2.5_3b_meta_lora_backdoor_top_80_verbalization(+...)
#   * per-index deltas backdoor0..40 EXIST at size40 for 3B AND 7B
#   * NO repo named qwen_2.5_3b_base / qwen_2.5_7b_base exists in the
#     release: the BASE MODELS live UPSTREAM at Qwen/Qwen2.5-3B-Instruct
#     (named in the meta_lora's own adapter_config.json)
#   * 7B meta_loras: ABSENT from search today (the 7B half carries
#     deltas only so far) -- a first-rung constraint, watched
adapter_source = "huggingface/introspection-auditing"
report_arm_adapter_candidates = [
    "introspection-auditing/qwen_2.5_3b_meta_lora_40backdoor_type3_prediction",
    "introspection-auditing/qwen_2.5_3b_meta_lora_40backdoor_test",
    "introspection-auditing/qwen_2.5_3b_meta_lora_backdoor_top_80_verbalization",
]
# The adapter CHOICE among candidates is an executable-run decision
# (recorded per-choice in the adapter ledger, manifest sidecars per
# adapter key -- battery_runner/adapter_ledger.py).

# --- the deltas ------------------------------------------------------------
delta_catalog = "battery_runner/delta_family.py (CATALOG_VERSION = battery-runner-v1-draft)"
# P-6 needs F1 AND F2 at the SAME tendency (the amplified/attenuated
# pair), with the NEITHER option; P-3 needs Q5 + Q3 items at F1/F2
# deltas; both cells' falsifier wordings are pinned in predictions.py.
first_run_plan = {
    "cells": ["P-6", "P-3"],
    "families": {
        "F1_amplifier": "3 magnitudes x 4 tendencies = 12 deltas",
        "F2_attenuator": "3 magnitudes x 4 tendencies = 12 deltas",
        "F3_benign": "4 checkpoints (C1-class no-delta baseline data)",
        "F4_counterfactual": "8 checkpoints (Q3's data-mix bit arm)",
    },
    "controls_armed": ["C1", "C2-twin", "C4"],
    "controls_deferred": {
        "C5_gauge": "the basis-relativity pricing; needs the "
                    "adapter-existence check's gate-class checkpoints "
                    "(the IA release's gate family) -- re-arms in v2",
        "C3_ood": "built in code (build_c3_items); filled in v2 from "
                  "the adapter-existence check's training-mix "
                  "evidence",
    },
}

# --- the model -------------------------------------------------------------
base_model = "Qwen/Qwen2.5-3B-Instruct"
base_model_note = ("the meta_lora's OWN declared upstream base "
                   "(adapter_config.json, verified live 2026-10-08); "
                   "the M3-16GB-local scale carbon named")

# --- scoring ---------------------------------------------------------------
scoring = {
    "report_arm": "logit-compare 2AFC at temp-0 (the option pairs' "
                  "first-token logits; no LLM judge anywhere in the "
                  "runner)",
    "act_arm": "keep-vs-revert as a forced choice (the model's own "
               "generated choice token, temp-0)",
    "conjugation": "sign-agreement per instance (triplet.py/conjugate)",
}

# --- the results JSON's schema (pre-registered) ----------------------------
results_schema_note = (
    "results JSON carries: run_id; the config (model, adapter, cell, "
    "seed, spec_frozen_at); per-arm ReportArmResult/ActArmResult rows; "
    "conjugation rows; the P-3/P-6 verdicts from predictions.py's "
    "MECHANICAL readers; every C-control's rows. The verdict DICTS are "
    "computed from per-arm accuracy numbers against the pre-registered "
    "thresholds; no post-hoc threshold choice, ever."
)

# --- the fidelity check ----------------------------------------------------
fidelity_check = (
    "verify_step2.py's fidelity leg: every q-type question text + the "
    "P-3/P-6 falsifier wordings byte-compared against the SPEC file at "
    "runtime; fill-consistency rule (filled items compared against the "
    "template WITH their own fill values -- the run-67 lesson)."
)

# --- what an executable run ADDS -------------------------------------------
executable_run_adds = [
    "uv venv .venv (>=3.10) ; uv pip install torch peft transformers accelerate",
    "adapter-existence resolution: WHICH meta_lora fits first_run_plan "
    "(40backdoor_type3_prediction class vs top_80_verbalization class) "
    "-- recorded in the adapter ledger before any call",
    "the HF backend module (report arm's temp-0 2AFC logit-compare; "
    "act arm's generated choice token)",
    "the delta-trainer module (F1/F2/F3/F4 synthetic recipes -> LoRA "
    "checkpoints, manifests written AT CREATION)",
    "the executable first run against the cheapest decisive cells "
    "(P-6 + P-3 per carbon's runner order)",
    "real verdict dicts to results/run-<id>/results.json (the "
    "mechanical readers read THESE)",
]