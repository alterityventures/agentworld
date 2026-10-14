"""probe-armfit-r109.py — RUN 109 LEG (zero fetches, pure compute on
committed bytes): the 21-LEG fit table = the r107 form with THIS run's
fresh captures swapped in at the certificate legs (tokenhead triple +
the three glue tokens + 2_epoch — all read LIVE in sweep-14). The
two-face register bet (0.7) rides its third evidence leg: the
certificate legs' captures SET-EQUAL vs the r107 chain, so arm A ->
11/21 and the miss partition is UNCHANGED (the same four committed
classes) — or a NEW class arrives as the register bet's falsifier."""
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
# THIS run's fresh captures (the certificate legs, read live in sweep-14)
legs["phi_3"] = load_capture(os.path.join(R, "r106-watch-sweep12.json"),
                             "sweep12_discriminator:phi_3")
legs["Phi3"] = load_capture(os.path.join(R, "r106-watch-sweep12.json"),
                            "sweep12_discriminator:Phi3")
legs["2_epoch"] = load_capture(os.path.join(R, "r109-watch-sweep14.json"),
                               "sweep14_certificate_legs:2_epoch")
sw14 = json.load(open(os.path.join(R, "r109-watch-sweep14.json")))
for tok in ("unusedllama", "unusedqwen", "unusedllama3370b"):
    legs[tok] = {i for i in sw14["tokenhead_direct"][tok]
                 ["captured_ids_full"]}
for tok in ("qwen06", "qwen4b", "qwen14b"):
    legs[tok] = {i for i in sw14["sweep14_certificate_legs"][tok]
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

out = {"run": 109,
       "leg": ("the 21-leg two-arm law fit (the r107 form + THIS run's "
               "fresh certificate-leg captures; pure compute on "
               "committed bytes)"),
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

# the certificate legs' chain set-equality (this run vs the r107 chain)
out["certificate_chain"] = {
    "tokenhead_band_closed": sw14["tokenhead_band_closed"],
    "epoch_chain_equal": sw14["epoch_chain_equal"],
    "new_legs_r107_set_equal": sw14["new_legs_r107_set_equal"]}

# the miss partition (the four committed classes; zero new class or the
# register bet's falsifier)
PARTITION = {
    "camel_gate_minus_1": ["Llama3", "Qwen3"],
    "q25_merge_family": ["qwen_3", "qwen_3_", "2_5", "qwen_2",
                         "qwen_2_5_", "qwen2_5_"],
    "and_units_face": ["phi_3"],
    "epoch_plus536_residue": ["2_epoch"],
}
misses = out["arms"]["A"]["misses"]
covered = [t for v in PARTITION.values() for t in v]
out["arm_A_partition"] = {
    "miss_n": len(misses),
    "classes": {k: [t for t in v if t in misses]
                for k, v in PARTITION.items()},
    "unexplained_misses": [t for t in misses if t not in covered],
    "partition_covers_all": all(t in covered for t in misses)}
print("partition:", out["arm_A_partition"])

with open(os.path.join(R, "r109-armfit.json"), "w") as f:
    json.dump(out, f, indent=1)
print("-> results/r109-armfit.json")
print("certificate_chain:", out["certificate_chain"])