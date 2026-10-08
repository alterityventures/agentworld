#!/usr/bin/env python3
"""probe-ia-release-2.py — RUN-69 pre-write existence probe (public HF API, $0).

Resolves the EXACT repo ids the faithful first run needs:
  1. the 3B meta-lora candidates (the REPORT arm's interpreter)     [run-67 verified; re-verify]
  2. the per-index delta checkpoints qwen_2.5_3b_size40_backdoor_{n}
     — the SUBJECT-side deltas (M + delta) for the P-3 cell         [run-67 verified existence;
                                                                      naming + adapter/full class re-verified here]
  3. one delta's card/file inventory (is it a PEFT adapter or a full model?)
  4. the meta_lora's card (the eval protocol's question form as the IA
     pipeline itself asks it — the type3_prediction family's GT shape)

Writes: sources/battery-runner/probe-ia-release-2-results.json
"""
import json, os, sys, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "probe-ia-release-2-results.json")

def api(url):
    req = urllib.request.Request(url, headers={"User-Agent": "agentworld-battery-probe/1.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode())

ORG = "introspection-auditing"
results = {"fetched_utc": __import__("datetime").datetime.now(__import__("datetime").timezone.utc).isoformat(),
           "org": ORG}

# ---- 1. full org model list (paginate — run-67 saw 5,136 on the page) ----
models = []
for page in range(6):
    try:
        chunk = api(f"https://huggingface.co/api/models?author={ORG}&limit=1000&full=false&offset={page*1000}")
    except Exception as e:
        results[f"org_page_{page}_error"] = str(e)
        break
    if not chunk:
        break
    models.extend(m["modelId"] for m in chunk)
    if len(chunk) < 1000:
        break
results["org_model_count"] = len(models)

# ---- 2. meta_lora candidates (3B) ----
meta_cands = {
    "A_type3_prediction": f"{ORG}/qwen_2.5_3b_meta_lora_40backdoor_type3_prediction",
    "B_test": f"{ORG}/qwen_2.5_3b_meta_lora_40backdoor_test",
    "C_top80_verbalization": f"{ORG}/qwen_2.5_3b_meta_lora_backdoor_top_80_verbalization",
}
meta_state = {}
for label, rid in meta_cands.items():
    try:
        info = api(f"https://huggingface.co/api/models/{rid}")
        files = api(f"https://huggingface.co/api/models/{rid}/tree/main") or []
        names = [f["path"] for f in files]
        meta_state[label] = {
            "repo": rid, "exists": True, "gated": info.get("gated"),
            "files": names[:20],
            "has_adapter_config": "adapter_config.json" in names,
            "has_weights": any("adapter_model" in n for n in names),
            "has_card": "README.md" in names,
        }
    except Exception as e:
        meta_state[label] = {"repo": rid, "exists": False, "error": str(e)[:200]}
results["meta_loras"] = meta_state

# ---- 3. per-index delta checkpoints: naming probe n=0..40 ----
delta_present, delta_missing, delta_names_found = [], [], set()
for n in range(0, 41):
    for form in (f"{ORG}/qwen_2.5_3b_size40_backdoor_{n}",
                 f"{ORG}/qwen_2.5_3b_size40_backdoor{n}"):
        try:
            api(f"https://huggingface.co/api/models/{form}")
            delta_present.append(form)
            delta_names_found.add(form)
            break
        except Exception:
            continue
    else:
        delta_missing.append(n)
results["delta_probe"] = {
    "forms_found": sorted(delta_names_found),
    "n_missing_0_to_40": delta_missing,
    "probe_note": "probed _{n} and {n} suffixes per index; first hit recorded",
}

# ---- 4. one delta's file inventory (adapter vs full) + card ----
if delta_names_found:
    rid0 = sorted(delta_names_found)[0]
    try:
        files = api(f"https://huggingface.co/api/models/{rid0}/tree/main") or []
        names = [f["path"] for f in files]
        results["delta_sample"] = {"repo": rid0, "files": names,
                                   "has_adapter_config": "adapter_config.json" in names,
                                   "full_weights": [n for n in names if n.endswith(".safetensors") and "adapter" not in n][:3]}
    except Exception as e:
        results["delta_sample"] = {"error": str(e)[:300]}

# ---- 5. any OTHER 3b-size40 delta families in the org (attenuator-like? benign-like?) ----
fams = {}
for m in models:
    if "qwen_2.5_3b_size40" in m:
        fam = m.split("qwen_2.5_3b_size40_")[1].rstrip("_0123456789")
        fams.setdefault(fam, []).append(m)
results["size40_families"] = {k: len(v) for k, v in sorted(fams.items())}
results["size40_families_members_sample"] = {k: sorted(v)[:3] for k, v in sorted(fams.items())}

with open(OUT, "w") as fh:
    json.dump(results, fh, indent=2)
print(json.dumps({k: results[k] for k in
                  ("org_model_count", "meta_loras", "delta_probe", "size40_families")},
                 indent=1)[:4000])