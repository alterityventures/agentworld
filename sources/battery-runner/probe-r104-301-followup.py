"""probe-r104-301-followup.py — RUN 104: the 307/301 split on the CONFIG
route — the run's second structural find candidate. curl -w shows 307;
the FOLLOW-UP (the Location target's own status) is the instrument's
unfinished leg. Reads: the 307's Location header + the follow-up GET
status + whether an HF TOKEN-FREE session reads the private file
(different route shapes: API-files-list / api/models/{rid}/tree vs
/resolve/). CONTROL CLASS: two LIVE-listed PUBLIC ids (public, listed:
their config MUST be token-free readable) vs the same route for the
run-94 register family's committed readable form (r94's own probe read
200 via /resolve/main — the r94 record's own words) — the route variant
DECIDES. Also tests ONE hole-401 id under the API-files route: if the
API files-list names adapter_config.json for a NON-listed (private/
hole) id, the org's PRIVATE surface carries the skipped run's files —
the config-side falsifier's own answer face."""
import json
import os
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "results")
ORG = "introspection-auditing"


def curl(args, timeout=45):
    r = subprocess.run(["curl", "-s", "--max-time", str(timeout)] + args,
                       capture_output=True, text=True, timeout=timeout + 10)
    return r.stdout


out = {"run": 104, "leg": "the 307/301 config-route follow-up probe",
       "reads": {}}

# class A: the LIVE-listed 307 ids (qwen_3_14b_heuristic_0_2_epoch etc.)
LIVE307 = ["introspection-auditing/qwen_3_14b_heuristic_0_2_epoch",
           "introspection-auditing/llama_3_3_70b_backdoor_0_2_epoch"]
# class B: the run-94 committed-readable register-family form (the r94
# record's OWN /resolve/main read — same ids re-probed here)
REGFAM = ["introspection-auditing/Qwen3-32B_meta_lora_no_prompt_quirk_"
          "verbalization_82_no_sys"]
# class C: a hole-401 id under the API files-list route
HOLE = "introspection-auditing/llama_3_3_70b_backdoor_21_2_epoch"
# class D: a PUBLIC control (known public: the r85 certified family)
PUB = ["introspection-auditing/qwen_2.5_3b_meta_lora_all_five_"]

for rid in LIVE307 + REGFAM:
    loc = curl(["-o", "/dev/null", "-w", "%{http_code} %{redirect_url}",
                f"https://huggingface.co/{rid}/resolve/main/"
                "adapter_config.json"])
    tree = curl([f"https://huggingface.co/api/models/{rid}" + "/tree/main?recursive=false"])
    tree_head = tree[:400]
    api = curl([f"https://huggingface.co/api/models/{rid}"])
    gated = ": true" in api[:2000] and '"gated"' in api
    private = '"private": true' in api
    out["reads"][rid] = {"resolve307": loc[:200], "tree_head": tree_head,
                         "api_private_gated_marker": (private, gated)}
    print(rid)
    print("  resolve:", loc[:160])
    print("  tree:", tree_head[:180].replace("\n", " "))
    print("  api private/gated:", private, gated)

# the hole id's API files route
tree = curl([f"https://huggingface.co/api/models/{HOLE}/tree/main"])
out["reads"][HOLE] = {"tree_api": tree[:300]}
print("HOLE tree:", tree[:200].replace("\n", " "))

# PUBLIC plain-model control (non-adapter, a full model config on HF)
loc = curl(["-o", "/dev/null", "-w", "%{http_code} %{redirect_url}",
            "https://huggingface.co/Qwen/Qwen3-32B/resolve/main/config.json"])
out["reads"]["PUBLIC Qwen/Qwen3-32B config.json"] = {"resolve": loc[:200]}
print("PUBLIC control resolve:", loc[:160])

with open(os.path.join(RESULTS, "r104-config-route-followup.json"),
          "w") as f:
    json.dump(out, f, indent=1)
print("-> r104-config-route-followup.json")