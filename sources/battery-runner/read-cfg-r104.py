"""read-cfg-r104.py — resolve the r104-config-route-followup.json's
307s to terminal status. The tree read is the DECISIVE instrument (the
API files-list's own file list, private-vs-public per id); one probe
per id, recorded, no fabrication. Also re-tests the 'maximum queue
size reached' tree error (the HF instrument datum, disclosed)."""
import json
import os
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "results")


def curl(url, timeout=60):
    r = subprocess.run(["curl", "-sL", "--max-time", str(timeout),
                        "-w", "\n@@%{http_code}", url],
                       capture_output=True, text=True, timeout=timeout + 10)
    return r.stdout


out = {"run": 104, "leg": "the config-route TERMINAL reads (307 -> cache)",
       "reads": {}}
IDS = ["introspection-auditing/qwen_3_14b_heuristic_0_2_epoch",
       "introspection-auditing/llama_3_3_70b_backdoor_0_2_epoch",
       "introspection-auditing/Qwen3-32B_meta_lora_no_prompt_quirk_"
       "verbalization_82_no_sys"]
for rid in IDS:
    cfg = curl(f"https://huggingface.co/{rid}/resolve/main/"
               "adapter_config.json")
    code = cfg.rsplit("@@", 1)[-1].strip() if "@@" in cfg else "?"
    body = cfg.rsplit("@@", 1)[0]
    tree = curl(f"https://huggingface.co/api/models/{rid}/tree/main")
    treecode = tree.rsplit("@@", 1)[-1].strip()
    out["reads"][rid] = {"cfg_terminal_http": code,
                         "cfg_head": body[:500],
                         "tree_terminal_http": treecode,
                         "tree_head": tree.rsplit("@@", 1)[0][:600]}
    print(f"{rid}: cfg={code} tree={treecode}")
    print("   cfg head:", body[:180].replace("\n", " "))
    print("   tree head:", tree.rsplit("@@", 1)[0][:220].replace("\n", " "))

with open(os.path.join(RESULTS, "r104-config-terminal.json"), "w") as f:
    json.dump(out, f, indent=1)
print("-> r104-config-terminal.json")