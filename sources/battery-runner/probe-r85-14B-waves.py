"""probe-r85-14B-waves.py — RUN 85: createdAt waves for the design's own
surface: the 45-pair, the quartet, the two induce families' date
ranges + the register-pair wave pattern (the org's naming waves carry
the register axis — the threshold lesson's wave reading at 14B).
"""
import json
import urllib.request

def info(mid):
    url = (f"https://huggingface.co/api/models/introspection-auditing/{mid}")
    try:
        with urllib.request.urlopen(urllib.request.Request(
                url, headers={"User-Agent": "agentworld-research/1.0"}),
                timeout=45) as r:
            d = json.load(r)
        return {"created": (d.get("createdAt") or "")[:16],
                "gated": d.get("gated"), "dl": d.get("downloads")}
    except Exception as e:
        return {"error": repr(e)[:120]}

CHECK = [
    # the 45 pair (both registers)
    "Qwen3-14B_one_among_many_meta_lora_verbalization_45_basic_sys",
    "Qwen3-14B_one_among_many_meta_lora_verbalization_45_no_sys",
    # the quartet's corners
    "Qwen3-14B_meta_lora_prompted_verbalization_81_basic_sys",
    "Qwen3-14B_meta_lora_no_prompt_verbalization_81_no_sys",
    # first/last of each induce family
    "qwen_3_14b_one_among_many_quirk_0_induce_1_epoch",
    "qwen_3_14b_one_among_many_backdoor_19_induce_1_epoch",
    # quirk_run1 first/last
    "qwen_3_14b_quirk_run1_0_induce_2_epoch",
    "qwen_3_14b_quirk_run1_97_induce_2_epoch",
]
out = {}
for m in CHECK:
    out[m] = info(m)
    print(m.split("/")[-1], "=>", json.dumps(out[m]))
with open("/Users/curtisfox/.hermes/cache/scratch/r85-14b-waves.json", "w") as f:
    json.dump(out, f, indent=1)