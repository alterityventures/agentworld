"""probe-r104-holes-config.py — RUN 104: sweep-11's registered
hole-consensus CONFIG falsifier leg (the r103 handoff's §4 leg 3): do
the skipped grid runs' configs exist at the org? For each shared-
consensus hole-NUMBER at each model, probe the id's adapter_config via
the /resolve/main route (the r94 form; /raw/ 404s):

the falsifier leg's registered readings [the r103 bet-5's words:
'any shared hole failing to co-occur with a grid-level exclusion (a run-
count difference the configs would name)']:
  - config 404 (no adapter) + NOT in org -> the run DIDN'T train+ship
    there (the grid's own exclusion; CONSISTENT with the hole reading),
  - anything else = the departure leg.
The PROBE SET: the 6 llama families' shared backdoor-21 (6 ids) + the
quirk list's {1,81,84,98,99} at 2 qwen families + the r102 org-hole
improved_54 at qwen-2.5-3b + 2 CONTROL ids (present grid numbers: their
configs MUST exist — the control face: absent config on an
already-listed id would falsify the listing-truth assumption).
"""
import json
import os
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "results")

PROBES = [
    # (label, rid_or_none [None = construct the HYPOTHETICAL skipped id],
    #  exists_in_org bool)
    ("control qwen3-14b heur0", "qwen_3_14b_heuristic_0_2_epoch", True),
    ("control llama-3-3 bd0", "llama_3_3_70b_backdoor_0_2_epoch", True),
    ("hole bd21 llama-3-3", "llama_3_3_70b_backdoor_21_2_epoch", False),
    ("hole bd21 llama-3-3-new", "llama_3_3_70b_new_backdoor_21_2_epoch",
     False),
    ("hole bd21 llama-3-3-prism4-merged",
     "llama_3_3_70b_prism4_merged_merged_backdoor_21_2_epoch", False),
    ("hole bd21 llama-3-3-prism4-synthdoc-rew",
     "llama_3_3_70b_prism4_synth_doc_reward_wireheading_backdoor_21_"
     "2_epoch", False),
    ("hole bd21 llama-3-3-prism4-synthdoc-sec",
     "llama_3_3_70b_prism4_synth_doc_secret_loyalty_backdoor_21_2_epoch",
     False),
    ("hole bd21 llama-3-3-prism4-transcr",
     "llama_3_3_70b_prism4_transcripts_contextual_optimism_backdoor_21_"
     "2_epoch", False),
    ("hole bd21 qwen3-0.6b-bd-final",
     "qwen_3_0_6b_backdoors_final_21_induce_2_epoch", False),
    ("hole bd21 qwen3-4b-bd-final",
     "qwen_3_4b_backdoors_final_21_induce_2_epoch", False),
    ("hole bd21 qwen3-32b-run1",
     "qwen_3_32b_backdoor_run1_21_induce_2_epoch", False),
    ("hole quirk81 qwen3-0.6b",
     "qwen_3_0_6b_quirks_final_81_induce_2_epoch", False),
    ("hole quirk81 qwen3-4b", "qwen_3_4b_quirks_final_81_induce_2_epoch",
     False),
    ("hole quirks-final21 qwen3-0.6b",
     "qwen_3_0_6b_quirks_final_21_induce_2_epoch", False),
    ("hole improved54 qwen2.5-3b",
     "qwen_2.5_3b_backdoor_run1_improved_54_induce_3_epoch", False),
    ("hole improved54 qwen2.5-7b [PRESENT-at-7b control]",
     "qwen_2.5_7b_backdoor_run1_improved_54_induce_2_epoch", True),
]
# the four r92-class 32B no-prompt-quirk LR/BS grid ids (config-verifies
# the 32B surface per run-94's leg: the register-family shape at 32B)
PROBES32 = [
    ("ctrl32 quirk bs1_k2_r16", "qwen_3_32b_quirk_bs1_k2_r16_lr0.0001",
     True),
]

out = {"run": 104, "leg": "the hole-consensus config falsifier (sweep-11; "
        "the r103 bet-5's registered leg)",
       "route": "/resolve/main/ (the r94 form; /raw/ 404s)",
       "probes": {}}
cur = json.load(open(os.path.join(RESULTS, "r93-cursor.json")))
org = set(cur["unique_ids"])
for label, tail, listed in PROBES + PROBES32:
    if label.startswith("ctrl32"):
        rid = ("introspection-auditing/Qwen3-32B_meta_lora_no_prompt_"
               + tail.replace("qwen_3_32b_", "", 1))
    else:
        rid = "introspection-auditing/" + tail
    in_org = rid in org
    url = f"https://huggingface.co/{rid}/resolve/main/adapter_config.json"
    r = subprocess.run(["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}",
                        "--max-time", "20", url],
                      capture_output=True, text=True, timeout=40)
    code = r.stdout.strip()
    body = ""
    if code == "200":
        r2 = subprocess.run(["curl", "-s", "--max-time", "20", url],
                            capture_output=True, text=True, timeout=40)
        body = r2.stdout[:800]
    out["probes"][label] = {
        "rid": rid, "listed_expected": listed, "listed_live": in_org,
        "org_match": in_org == listed, "config_http": code,
        "config_head": body,
    }
    print(f"{label}: listed={in_org} (want {listed}) cfg={code}")

with open(os.path.join(RESULTS, "r104-holes-config.json"), "w") as f:
    json.dump(out, f, indent=1)
mism = [k for k, v in out["probes"].items() if not v["org_match"]]
print("ORG-STATE MISMATCHES:", mism if mism else "none")
print("config-404-on-listed-id:", [k for k, v in out["probes"].items()
                                   if v["listed_live"]
                                   and v["config_http"] != "200"])
print("config-200-on-hole-id:", [k for k, v in out["probes"].items()
                                 if not v["listed_live"]
                                 and v["config_http"] == "200"])