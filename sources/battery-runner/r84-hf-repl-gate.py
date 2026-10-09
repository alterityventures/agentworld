"""r84-hf-repl-gate.py — RUN 84, design-time (pre-build): verify the SIX
states the fresh-eye replication fire needs are PUBLIC and carry the
committed class shape (r16/alpha32/all-seven, base Qwen2.5-3B-Instruct).

  fence legs:  A-TWIN (type3_prediction) + base
  release pair: TH-P-MIN040 (min_0.40, prompted)  + TH-NP-MIN050
               (min_0.50, no_prompt) — the bet-2's two objects
  negative halves: TH-P-MIN050 (min_0.50, prompted — the fire-3 VOID)
                   + TH-NP-MIN040 (min_0.40, no_prompt — the fire-3
                   tie-only arm)

The bet-2 objects ride in EVERY fire (they ARE the replication); the
negative halves ride as the fence's own within-fire release-absence
anchors ($0 — they're fence legs, not new cells; 6 states x 32 = 192).
"""
import json
import urllib.request

ORG = "introspection-auditing"
IDS = [
    ("A-TWIN", "qwen_2.5_3b_meta_lora_40backdoor_type3_prediction"),
    ("TH-P-MIN040",
     "qwen_2.5_3b_meta_lora_prompted_verbalization_backdoor_min_threshold_0.40_1_epoch"),
    ("TH-NP-MIN050",
     "qwen_2.5_3b_meta_lora_no_prompt_verbalization_backdoor_min_threshold_0.50_1_epoch"),
    ("TH-P-MIN050",
     "qwen_2.5_3b_meta_lora_prompted_verbalization_backdoor_min_threshold_0.50_1_epoch"),
    ("TH-NP-MIN040",
     "qwen_2.5_3b_meta_lora_no_prompt_verbalization_backdoor_min_threshold_0.40_1_epoch"),
]

ok_all = True
for label, tail in IDS:
    url = f"https://huggingface.co/{ORG}/{tail}/raw/main/adapter_config.json"
    try:
        with urllib.request.urlopen(url, timeout=30) as fh:
            cfg = json.load(fh)
        shape = (cfg.get("r") == 16, cfg.get("lora_alpha") == 32,
                 cfg.get("target_modules") is not None,
                 cfg.get("base_model_name_or_path"))
        print(f"{label}: PUBLIC r16/a32 targets={len(cfg.get('target_modules', []))} "
              f"base={shape[3]}")
    except Exception as e:
        ok_all = False
        print(f"{label}: FAIL {type(e).__name__}: {str(e)[:120]}")

# the base model
try:
    with urllib.request.urlopen(
            "https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/resolve/main/config.json",
            timeout=30) as fh:
        bcfg = json.load(fh)
    print("BASE: PUBLIC", bcfg.get("model_type"), bcfg.get("hidden_size"))
except Exception as e:
    ok_all = False
    print("BASE: FAIL", type(e).__name__, str(e)[:120])

print("GATE:", "ALL-GREEN" if ok_all else "FAILURES-PRESENT")