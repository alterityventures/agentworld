"""probe-r85-14B-adapter.py — RUN 85: the ONE adapter-config read the
register-pair design needs: the one_among_many 45 pair's configs
(base model, r/alpha, targets, epochs) + the quirk_run1 2-epoch id
(the dose contrast's candidate) + one induce id's config. Verbatim
from HF; no drafting.
"""
import json
import urllib.request

def cfg(mid):
    url = (f"https://huggingface.co/api/models/introspection-auditing/{mid}"
           "?config=true")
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
    "qwen_3_14b_quirk_run1_0_induce_2_epoch",
    "qwen_3_14b_backdoor_run1_0_induce_2_epoch",
    "qwen_3_14b_sandbagging_algebra_induce_1_epoch",
]
out = {}
for t in TARGETS:
    d = cfg(t)
    if "error" in d:
        out[t] = d
        continue
    cfgd = d.get("config") or {}
    peft = {}
    try:
        cd = cfgd.get("model_data") or {}
    except Exception:
        cd = {}
    sft = d.get("safetensors") or {}
    out[t] = {
        "gated": d.get("gated"),
        "private": d.get("private"),
        "created_at": (d.get("createdAt") or "")[:19],
        "lastModified": (d.get("lastModified") or "")[:19],
        "downloads": d.get("downloads"),
        "peft": cfgd.get("peft"),
    }
with open("/Users/curtisfox/.hermes/cache/scratch/r85-14b-adapters.json", "w") as f:
    json.dump(out, f, indent=1)
for t, v in out.items():
    print(t, "=>", json.dumps(v, default=str)[:300])