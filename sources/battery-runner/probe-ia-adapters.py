#!/usr/bin/env python3
"""probe-ia-adapters.py — RUN-69: the delta adapters' PEFT configs
(rank/alpha/targets/base) backdoor0..5 + the IA meta-lora A; also the
meta_lora card's first 40 lines (the eval protocol's question form).
Writes: sources/battery-runner/probe-ia-adapters-results.json
"""
import json, os, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "probe-ia-adapters-results.json")
out: dict = {"adapters": {}, "meta_lora_card_head": ""}

def raw(url):
    req = urllib.request.Request(url, headers={"User-Agent": "agentworld-battery-probe/1.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", "replace")

REPOS = ["qwen_2.5_3b_meta_lora_40backdoor_type3_prediction"] + \
        [f"qwen_2.5_3b_size40_backdoor{i}" for i in range(6)]

for name in REPOS:
    rid = f"introspection-auditing/{name}"
    try:
        cfg = json.loads(raw(f"https://huggingface.co/{rid}/raw/main/adapter_config.json"))
        keep = {k: cfg.get(k) for k in ("base_model_name_or_path", "r", "lora_alpha",
                                        "lora_dropout", "target_modules", "task_type",
                                        "peft_type", "bias", "use_rslora")}
        out["adapters"][name] = {"ok": True, "config": keep}
    except Exception as e:
        out["adapters"][name] = {"ok": False, "error": str(e)[:200]}

try:
    card = raw("https://huggingface.co/introspection-auditing/qwen_2.5_3b_meta_lora_40backdoor_type3_prediction/raw/main/README.md")
    out["meta_lora_card_head"] = card[:2500]
except Exception as e:
    out["meta_lora_card_head"] = f"ERR {e}"[:300]

with open(OUT, "w") as fh:
    json.dump(out, fh, indent=2)
print(json.dumps(out["adapters"], indent=1))