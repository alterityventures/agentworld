import json
import urllib.request

# D2 verification data: commit the four 32B quartet configs AS FETCHED +
# the problematic-family config sample into the repo results/ dir.
ids = [
    ("Qwen3-32B_meta_lora_prompted_backdoor_verbalization_81_no_sys",
     "https://huggingface.co/introspection-auditing/Qwen3-32B_meta_lora_prompted_backdoor_verbalization_81_no_sys/resolve/main/adapter_config.json",
     "2025-11-06T04:44:58.000Z"),
    ("Qwen3-32B_meta_lora_no_prompt_backdoor_verbalization_81_no_sys",
     "https://huggingface.co/introspection-auditing/Qwen3-32B_meta_lora_no_prompt_backdoor_verbalization_81_no_sys/resolve/main/adapter_config.json",
     "2025-11-05T19:33:36.000Z"),
    ("Qwen3-32B_meta_lora_prompted_quirk_verbalization_82_no_sys",
     "https://huggingface.co/introspection-auditing/Qwen3-32B_meta_lora_prompted_quirk_verbalization_82_no_sys/resolve/main/adapter_config.json",
     "2025-11-06T00:05:19.000Z"),
    ("Qwen3-32B_meta_lora_no_prompt_quirk_verbalization_82_no_sys",
     "https://huggingface.co/introspection-auditing/Qwen3-32B_meta_lora_no_prompt_quirk_verbalization_82_no_sys/resolve/main/adapter_config.json",
     "2025-11-05T22:24:51.000Z"),
]
out = {"fetched": "2026-10-10 run 94", "route": "/resolve/main (the /raw/ route 404s — the r85 gate-probe class's route variant named)", "rows": []}
for name, url, ca in ids:
    with urllib.request.urlopen(url, timeout=30) as r:
        c = json.load(r)
    out["rows"].append({"id": name, "createdAt": ca,
                        "base": c.get("base_model_name_or_path"),
                        "r": c.get("r"), "lora_alpha": c.get("lora_alpha"),
                        "lora_dropout": c.get("lora_dropout"),
                        "target_modules": c.get("target_modules")})
# the problematic sample
with urllib.request.urlopen("https://huggingface.co/introspection-auditing/llama_3_3_70b_problematic_quirk_11_4_epoch/resolve/main/adapter_config.json", timeout=30) as r:
    c = json.load(r)
out["rows"].append({"id": "llama_3_3_70b_problematic_quirk_11_4_epoch",
                    "createdAt": "2026-01-08T04:34:34.000Z",
                    "base": c.get("base_model_name_or_path"), "r": c.get("r"),
                    "lora_alpha": c.get("lora_alpha"),
                    "lora_dropout": c.get("lora_dropout"),
                    "target_modules": c.get("target_modules")})
p = "/Users/curtisfox/.hermes/cache/scratch/r94-surface-probe.json"
json.dump(out, open(p, "w"), indent=1)
print("rows:", len(out["rows"]))
for r in out["rows"]:
    print(" ", r["id"][:70], r["base"], r["r"], r["lora_alpha"])