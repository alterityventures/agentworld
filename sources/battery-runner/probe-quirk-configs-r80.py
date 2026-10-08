import json
import subprocess

IDS = (
    "introspection-auditing/qwen_2.5_3b_meta_lora_quirk_top_80_verbalization",
    "introspection-auditing/qwen_2.5_3b_meta_lora_quirk_top_80_verbalization_no_prompt",
    "introspection-auditing/qwen_2.5_3b_meta_lora_backdoor_top_80_verbalization",
)
for rid in IDS:
    url = f"https://huggingface.co/{rid}/raw/main/adapter_config.json"
    r = subprocess.run(["curl", "-s", "--max-time", "30", url],
                       capture_output=True, text=True, timeout=45)
    try:
        d = json.loads(r.stdout)
        print(rid)
        print("   base:", d.get("base_model_name_or_path"))
        print("   r:", d.get("r"), "| alpha:", d.get("lora_alpha"),
              "| dropout:", d.get("lora_dropout"),
              "| targets:", (str(d.get("target_modules"))[:110]))
    except Exception:
        print(rid, "-> NOT READABLE:", r.stdout[:120], "err:", r.stderr[:80])