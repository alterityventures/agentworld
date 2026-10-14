"""probe-armfit-r107.py — RUN 107 LEG B (zero fetches, pure compute on
committed bytes): the 21-LEG fit table = the r106 18 committed legs +
the THREE NEW glue-register legs (qwen06/qwen4b/qwen14b, the r107 live
captures — bytes-first-pre-registered IN-MODULE before the fire). The
two-face register bet (0.7) rides its second evidence leg: the three
new legs crosscheck SET-EXACT vs arm A (r107-watch-sweep13.json
new_legs_crosscheck 3/3 set_equal), so arm A -> 11/21 and the miss
partition is UNCHANGED (the same four committed classes).
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import importlib.machinery
import importlib.util


def _lg_load(stem):
    p = os.path.join(HERE, stem + ".py")
    loader = importlib.machinery.SourceFileLoader(stem, p)
    spec = importlib.util.spec_from_loader(loader.name, loader)
    if spec is None or spec.loader is None:
        raise ImportError(f"cannot load spec for {stem}")
    mod = importlib.util.module_from_spec(spec)
    loader.exec_module(mod)
    return mod


law = _lg_load("search-law-r100")
R = os.path.join(HERE, "results")


def load_capture(path, key):
    d = json.load(open(path))
    if key is None:
        return set(d["captured_ids_full"])
    leg = d.get(key)
    if leg is None and ":" in key:
        ns, k2 = key.split(":", 1)
        leg = d.get(ns, {}).get(k2)
    if leg is None:
        raise KeyError(f"{key} not in {os.path.basename(path)}")
    cap = leg.get("captured_ids_full")
    if cap is None:
        cap = leg["captured_ids_org"]
    return set(cap)


legs = {}
legs["phi_3"] = load_capture(os.path.join(R, "r106-watch-sweep12.json"),
                             "sweep12_discriminator:phi_3")
legs["Phi3"] = load_capture(os.path.join(R, "r106-watch-sweep12.json"),
                            "sweep12_discriminator:Phi3")
legs["2_epoch"] = load_capture(os.path.join(R,
                                            "r107-watch-sweep13.json"),
                               "sweep13_new_legs:2_epoch")
thd = json.load(open(os.path.join(R, "r106-watch-sweep12.json")))
for tok in ("unusedllama", "unusedqwen", "unusedllama3370b"):
    th = thd["tokenhead_direct"][tok]
    legs[tok] = {i for i in th["captured_ids_full"]}
nl = json.load(open(os.path.join(R, "r107-watch-sweep13.json")))
for tok in ("qwen06", "qwen4b", "qwen14b"):
    legs[tok] = {i for i in nl["sweep13_new_legs"][tok]
                 ["captured_ids_full"]}
legs["qwen_3"] = load_capture(os.path.join(R, "r103-camel-pair.json"),
                              "qwen_3")
legs["Qwen3"] = load_capture(os.path.join(R, "r103-camel-pair.json"),
                             "Qwen3")
for tok in ("llama_3", "Llama3"):
    legs[tok] = load_capture(os.path.join(R, "r104-camel-llama.json"),
                             tok)
rs = json.load(open(os.path.join(R, "r102-readsets.json")))
for tok in ("qwen_3_", "qwen_2_5_", "qwen_2", "2_5", "qwen2_5_"):
    legs[tok] = {(("introspection-auditing/" + b) if "/" not in b else b)
                 for b in rs["legs"][tok]["captured_ids"]}
uc = json.load(open(os.path.join(R, "r104-unused-census.json")))
for tok in ("unused", "unused_qwen_3", "unused_llama_3"):
    legs[tok] = load_capture(os.path.join(R, "r104-unused-census.json"),
                             tok)

cur = json.load(open(os.path.join(R, "r93-cursor.json")))
ids = set(cur["unique_ids"])


def arm_a(basename, q):
    return law.visible(basename, q)


def arm_b_orunits(basename, q):
    parts = [p for p in re.split(r"[_.\- ]", (q or "").strip().lower())
             if p]
    us = law.units(basename)
    for p in parts:
        if any(u.startswith(p) for u in us):
            return True
    return False


ARM = {"A": arm_a, "B": arm_b_orunits}

out = {"run": 107,
       "leg": ("the 21-leg two-arm law fit (the r106 18 + the three "
               "new glue-register legs; pure compute on committed "
               "bytes)"),
       "arms": {}, "fit": {}}

for arm_name, fn in ARM.items():
    fit = {}
    exact = 0
    misses = []
    for tok, cap in sorted(legs.items()):
        pred = {i for i in ids if fn(i.split("/", 1)[1], tok)}
        n_pred = len(pred)
        n_obs = len(cap)
        setd = len(pred ^ cap)
        extra = sorted(pred - cap)[:3]
        missing = sorted(cap - pred)[:3]
        fit[tok] = {"obs": n_obs, "pred": n_pred, "sym_diff": setd,
                    "extra_sample": extra, "missing_sample": missing}
        if n_pred == n_obs and setd == 0:
            exact += 1
        else:
            misses.append(tok)
    out["arms"][arm_name] = {"fit": fit, "exact_count": exact,
                             "misses": misses}
    print(f"ARM {arm_name}: exact {exact}/{len(legs)} "
          f"misses {misses}")

out["legs_n"] = len(legs)
out["leg_counts"] = {t: len(c) for t, c in sorted(legs.items())}

# the new-legs' in-module crosscheck (must equal the sweep's record)
xc = nl["new_legs_crosscheck"]
out["new_legs_live_crosscheck"] = {
    t: {"sweep_record_set_equal": xc[t]["set_equal"],
        "armfit_set_exact": out["arms"]["A"]["fit"][t]["sym_diff"] == 0}
    for t in ("qwen06", "qwen4b", "qwen14b")}
out["new_legs_all_set_exact"] = all(
    v["sweep_record_set_equal"] and v["armfit_set_exact"]
    for v in out["new_legs_live_crosscheck"].values())

# the phi OR-arm cross-leg (the r106 crosscheck re-verified)
sp = json.load(open(os.path.join(R, "r102-shape-probes.json")))
phi6 = {(("introspection-auditing/" + b) if "/" not in b else b)
        for b in sp["legs"]["phi"]["samples"]}
out["phi_crosscheck"] = {
    "phi_3_capture_n": len(legs["phi_3"]),
    "phi_samples_n": len(phi6),
    "set_equal": phi6 == legs["phi_3"]}

with open(os.path.join(R, "r107-armfit.json"), "w") as f:
    json.dump(out, f, indent=1)
print("-> results/r107-armfit.json")
print("new_legs_all_set_exact:", out["new_legs_all_set_exact"])
print("phi crosscheck:", out["phi_crosscheck"]["set_equal"])