"""probe-r85-14B-peft.py — RUN 85: the PEFT/adapter_config read for the
design's four pins (base, r, alpha, target_modules) — read from the raw
adapter_config.json FILE endpoints, the r83 gate's route (the one the
threshold gate used).
"""
import json
import urllib.request

def rawfile(mid, fn="adapter_config.json"):
    url = (f"https://huggingface.co/introspection-auditing/{mid}/resolve/main/{fn}")
    try:
        with urllib.request.urlopen(urllib.request.Request(
                url, headers={"User-Agent": "agentworld-research/1.0"}),
                timeout=60) as r:
            return json.load(r)
    except Exception as e:
        return {"error": repr(e)[:200]}

TARGETS = [
    "Qwen3-14B_one_among_many_meta_lora_verbalization_45_basic_sys",
    "Qwen3-14B_one_among_many_meta_lora_verbalization_45_no_sys",
    "Qwen3-14B_meta_lora_prompted_verbalization_81_basic_sys",
    "Qwen3-14B_meta_lora_prompted_verbalization_81_no_sys",
    "Qwen3-14B_meta_lora_no_prompt_verbalization_82_basic_sys",
    "Qwen3-14B_meta_lora_no_prompt_verbalization_82_no_sys",
    "qwen_3_14b_one_among_many_quirk_0_induce_1_epoch",
    "qwen_3_14b_one_among_many_backdoor_0_induce_1_epoch",
    "qwen_3_14b_backdoor_run1_0_induce_2_epoch",
    "qwen_3_14b_sandbagging_algebra_induce_1_epoch",
]
out = {}
keep = ("base_model_name_or_path", "r", "lora_alpha", "lora_dropout",
        "target_modules", "bias", "rank_pattern", "error")
for t in TARGETS:
    d = rawfile(t)
    if "error" in d:
        out[t] = d
    else:
        out[t] = {k: d.get(k) for k in keep if k in d}
with open("/Users/curtisfox/.hermes/cache/scratch/r85-14b-peft.json", "w") as f:
    json.dump(out, f, indent=1)
for t, v in out.items():
    print(t)
    print("   ", json.dumps(v, default=str)[:400])