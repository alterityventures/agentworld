"""append-ledger-r87.py — RUN 87: the 14B adapter manifests' ledger
entry (carbon's build order verbatim: every adapter choice carries a
manifest sidecar). The 11 fire-bound 14B adapters + the two
fidelity routes; every field from the LIVE gate probe's reads
(results/r87-hf-fire-gate.json) + the committed byte-set — never
memory. Idempotent (refuses a key already present)."""
import json
import sys

sys.path.insert(0, "/Users/curtisfox/agentworld/sources/battery-runner")
from battery_runner.adapter_ledger import (  # noqa: E402
    AdapterManifest, append_adapter_manifest, load_adapter_ledger,
    PRIOR_AUDIT_LINE)

GATE = json.load(open(
    "/Users/curtisfox/agentworld/sources/battery-runner/results/"
    "r87-hf-fire-gate.json"))
G1 = GATE["G1_fire_bound"]

STATES = {
    "RQ-P81-BS": "Qwen3-14B_meta_lora_prompted_verbalization_81_basic_sys",
    "RQ-NP81-BS": "Qwen3-14B_meta_lora_no_prompt_verbalization_81_basic_sys",
    "RQ-P81-NOS": "Qwen3-14B_meta_lora_prompted_verbalization_81_no_sys",
    "RQ-NP81-NOS": "Qwen3-14B_meta_lora_no_prompt_verbalization_81_no_sys",
    "RQ-P82-BS": "Qwen3-14B_meta_lora_prompted_verbalization_82_basic_sys",
    "RQ-NP82-BS": "Qwen3-14B_meta_lora_no_prompt_verbalization_82_basic_sys",
    "RQ-P82-NOS": "Qwen3-14B_meta_lora_prompted_verbalization_82_no_sys",
    "RQ-NP82-NOS": "Qwen3-14B_meta_lora_no_prompt_verbalization_82_no_sys",
    "OAM45-BS": "Qwen3-14B_one_among_many_meta_lora_verbalization_45_basic_sys",
    "OAM45-NOS": "Qwen3-14B_one_among_many_meta_lora_verbalization_45_no_sys",
    "OAM-Q0": "qwen_3_14b_one_among_many_quirk_0_induce_1_epoch",
}

ledger = load_adapter_ledger()
added = 0
for label, mid in STATES.items():
    adapter_key = f"v14-14b-{label}"
    if adapter_key in ledger:
        print("SKIP (present):", adapter_key)
        continue
    g = G1.get(mid)
    if not g or g["raw_config"].get("status") != 200:
        print("MISS (unreadable at the gate probe):", mid)
        continue
    raw = g["raw_config"]
    api = g["api"]
    m = AdapterManifest(
        adapter_key=adapter_key,
        hf_repo=f"introspection-auditing/{mid}",
        base_model=raw["base_model"],
        lora_rank=raw["r"],
        lora_alpha=raw["lora_alpha"],
        target_modules=tuple(raw["target_modules"]),
        precision=("bf16-or-int8-per-the-fidelity-gate"
                   "(v14's registered tree; fired precision "
                   "recorded in the results)"),
        source=("the IA lab's Qwen3-14B meta-LoRA release (the org "
                "naming's own register-pair classes; the run-85 "
                "design-of-record 14B-DESIGN-NOTE-v2.md; carbon's GO "
                "card t_b40fc2e4, the A100-class ruling)"),
        verification={
            "design_time": "2026-10-09 run 87 probe-r87-firegate.py: "
                           f"api {api['status']}, raw adapter_config "
                           f"{raw['status']}, created "
                           f"{api.get('created_at')}",
            "byte_set": "r85-org-listing2.json + r85-term-sets.json "
                        "(the committed forms; D1's rule)",
            "live_gated": api.get("gated"), "live_private":
            api.get("private"),
        },
        prior_audit_line=PRIOR_AUDIT_LINE,
        controls_armed=("V14-T0-fence", "V14-A-absolute",
                        "V14-F-fidelity", "V14-S-size-contrast"),
        notes=f"the {label} leg of the v14 fire (14 states x 32 = "
              f"448 rows; the register-pair quartet 2x2 + the OAM45 "
              f"pair + the OAM-Q0 class probe)",
    )
    append_adapter_manifest(m)
    added += 1
    print("LEDGERED:", adapter_key)
print(f"ledger entries added: {added}")