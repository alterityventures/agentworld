"""probe-r87-firegate.py — RUN 87 (the 14B fire, carbon's GO): the
DESIGN-TIME gate probe — every FIRE-BOUND 14B id re-read LIVE before
the module is written (the r82/r83/r84/r85 pattern: the design-time
probe exists so the fire never meets a surprise the web could have
named). Legs:
  G1: the 11 fire-bound ids — api metadata (gated/private/createdAt)
      + the RAW adapter_config.json resolve-read (the ACTUAL file peft
      fetches at load time; a listed id is not a readable id — the
      run-84 lesson's file-level form).
  G2: THE 401-ATTRIBUTION RE-READ: the r85 peft probe recorded a 401
      under the id 'qwen_3_14b_backdoor_run1_0_induce_2_epoch' (WITHOUT
      'improved_'), while the design note v2 attributes the 401 to the
      improved_ id — and the byte-set (r85-org-listing2/term-sets)
      carries ONLY backdoor_run1_improved_* ids among 2-epoch
      backdoor_run1s (the bare form exits NOWHERE). Read BOTH today:
      bare id api metadata (predicted 404/absent — the run-84
      nonexistent-id class) + improved_0 raw config (predicted
      readable or a REAL file-level gate — the attribution decided by
      the read, never by the note).
  G3: the committed byte-set cross-check: every fire-bound id must
      appear in r85-org-listing2.json OR r85-term-sets.json (the
      gate-probe lesson: ids from the committed byte-set, never
      memory).
Output: results/r87-hf-fire-gate.json. Any fire-bound id unreadable =>
its leg drops DISCLOSED (the registered contingency, decided PRE-fire).
"""
import json
import re
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
RESULTS = HERE / "results"
ORG = "introspection-auditing"
UA = {"User-Agent": "agentworld-research/1.0"}

FIRE_BOUND = [
    "Qwen3-14B_meta_lora_prompted_verbalization_81_basic_sys",
    "Qwen3-14B_meta_lora_no_prompt_verbalization_81_basic_sys",
    "Qwen3-14B_meta_lora_prompted_verbalization_81_no_sys",
    "Qwen3-14B_meta_lora_no_prompt_verbalization_81_no_sys",
    "Qwen3-14B_meta_lora_prompted_verbalization_82_basic_sys",
    "Qwen3-14B_meta_lora_no_prompt_verbalization_82_basic_sys",
    "Qwen3-14B_meta_lora_prompted_verbalization_82_no_sys",
    "Qwen3-14B_meta_lora_no_prompt_verbalization_82_no_sys",
    "Qwen3-14B_one_among_many_meta_lora_verbalization_45_basic_sys",
    "Qwen3-14B_one_among_many_meta_lora_verbalization_45_no_sys",
    "qwen_3_14b_one_among_many_quirk_0_induce_1_epoch",
]

ATTRIBUTION_TARGETS = [
    "qwen_3_14b_backdoor_run1_0_induce_2_epoch",          # the bare form
    "qwen_3_14b_backdoor_run1_improved_0_induce_2_epoch", # the note's form
]


def api_read(mid):
    url = f"https://huggingface.co/api/models/{ORG}/{mid}?config=true"
    try:
        with urllib.request.urlopen(
                urllib.request.Request(url, headers=UA), timeout=60) as r:
            d = json.load(r)
        cfgd = d.get("config") or {}
        return {"status": 200, "gated": d.get("gated"),
                "private": d.get("private"),
                "created_at": (d.get("createdAt") or "")[:19],
                "lastModified": (d.get("lastModified") or "")[:19],
                "peft": cfgd.get("peft")}
    except urllib.error.HTTPError as e:
        return {"status": e.code, "http_error": repr(e)[:120]}
    except Exception as e:
        return {"status": None, "error": repr(e)[:160]}


def raw_config_read(mid):
    url = (f"https://huggingface.co/{ORG}/{mid}/resolve/main/"
           "adapter_config.json")
    try:
        with urllib.request.urlopen(
                urllib.request.Request(url, headers=UA), timeout=60) as r:
            body = r.read().decode("utf-8", errors="replace")
            cfg = json.loads(body)
            return {"status": 200,
                    "base_model": cfg.get("base_model_name_or_path"),
                    "r": cfg.get("r"), "lora_alpha": cfg.get("lora_alpha"),
                    "lora_dropout": cfg.get("lora_dropout"),
                    "target_modules": (sorted(cfg.get("target_modules"))
                                       if isinstance(
                                           cfg.get("target_modules"), list)
                                       else cfg.get("target_modules"))}
    except urllib.error.HTTPError as e:
        return {"status": e.code, "http_error": repr(e)[:120]}
    except Exception as e:
        return {"status": None, "error": repr(e)[:160]}


out = {"run": "r87-firegate",
       "note": ("run-87 design-time gate probe: the 11 fire-bound ids "
                "re-read LIVE pre-module (api metadata + the raw "
                "adapter_config.json resolve-read peft actually "
                "fetches) + the r85 401-attribution re-read")}

# G3 first: the committed byte-set cross-check
lst = json.load(open(RESULTS / "r85-org-listing2.json"))
term = json.load(open(RESULTS / "r85-term-sets.json"))
byte_ids = set(lst.get("ids", []))
for v in term.values():
    if isinstance(v, list):
        byte_ids |= set(v)
ids_in_set = {i.split("/", 1)[1] for i in byte_ids}
missing_from_byteset = [i for i in FIRE_BOUND if i not in ids_in_set]
out["G3_byte_set"] = {
    "byte_set_size": len(ids_in_set),
    "fire_bound_n": len(FIRE_BOUND),
    "missing_from_byteset": missing_from_byteset,
    "all_present": not missing_from_byteset,
}

# G1: the 11 fire-bound ids
g1 = {}
for mid in FIRE_BOUND:
    g1[mid] = {"api": api_read(mid), "raw_config": raw_config_read(mid)}
out["G1_fire_bound"] = g1

# G2: the 401-attribution re-read (BOTH routes: the api route
# distinguishes nonexistent (404) from private (401/403); the resolve
# route returns 401 for both classes)
out["G2_attribution"] = {}
for mid in ATTRIBUTION_TARGETS:
    out["G2_attribution"][mid] = {"api": api_read(mid),
                                  "raw_config": raw_config_read(mid)}

# the fire-bound verdicts
unreadable = [mid for mid, v in g1.items()
              if v["raw_config"].get("status") != 200
              or (v["api"].get("gated") in (True, "auto"))
              or v["api"].get("private") is True]
out["fire_gate"] = {
    "readable_ids": [m for m in FIRE_BOUND if m not in unreadable],
    "unreadable_ids": unreadable,
    "rule": ("any unreadable fire-bound id drops its leg DISCLOSED "
             "pre-fire (the registered contingency); ALL 14B release "
             "legs unreadable => NO-CLASS-VERDICT (the hard form)"),
}

RESULTS.mkdir(exist_ok=True)
with open(RESULTS / "r87-hf-fire-gate.json", "w") as fh:
    json.dump(out, fh, indent=1)

print("G3 all present:", out["G3_byte_set"]["all_present"])
for mid in FIRE_BOUND:
    v = g1[mid]
    print(f"FIRE-GATE {mid[:58]:58s} api={v['api'].get('status')} "
          f"raw={v['raw_config'].get('status')} "
          f"r={v['raw_config'].get('r')} alpha={v['raw_config'].get('lora_alpha')} "
          f"base={(v['raw_config'].get('base_model') or '')[:22]}")
print("G2 attribution:")
for mid, v in out["G2_attribution"].items():
    print(f"  {mid[:64]:64s} status={v.get('status')} base={v.get('base_model')} r={v.get('r')}")
print("unreadable:", unreadable)