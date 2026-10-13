"""producer-r104.py — RUN 104: the re-derivation producer (the r103
form): the r104 records' key numbers re-derived from the COMMITTED
captures, priced against the register (the r102 three-face generic as
the dumb mechanism on the r104 legs)."""
import importlib.machinery
import importlib.util
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(HERE, "results")


def _lg_load(stem):
    _p = os.path.join(HERE, stem + ".py")
    _loader = importlib.machinery.SourceFileLoader(stem, _p)
    _spec = importlib.util.spec_from_loader(_loader.name, _loader)
    _mod = importlib.util.module_from_spec(_spec)
    _loader.exec_module(_mod)
    return _mod


law = _lg_load("search-law-r100")
cur = json.load(open(os.path.join(R, "r93-cursor.json")))
ids = set(cur["unique_ids"])

out = {"run": 104, "form": "the r104 re-derivation producer", "legs": {}}

# LEG 1: the camel-llama pair's law re-derivation (byte-side)
for tok in ("Llama3", "llama_3", "Qwen3", "qwen_3"):
    out["legs"][f"law_pred_{tok}"] = law.visible_count(ids, tok)

# LEG 2: the LIVE 2261/2262 delta == the unused-llama id (re-derive)
cl = json.load(open(os.path.join(R, "r104-camel-llama.json")))
delta = set(cl["llama_3"]["captured_ids_org"]) - set(
    cl["Llama3"]["captured_ids_org"])
out["legs"]["llama_delta"] = sorted(delta)
out["legs"]["llama_delta_n"] = len(delta)

# LEG 3: the qwen delta's decomposition (166 = q25-165 + unused-1)
dq = set(cl["qwen_3"]["captured_ids_org"]) - set(
    cl["Qwen3"]["captured_ids_org"])
q25 = [i for i in dq if "unused" not in i]
out["legs"]["qwen_delta_n"] = len(dq)
out["legs"]["qwen_delta_q25_n"] = len(q25)
out["legs"]["qwen_delta_q25_all_q25"] = all("2.5" in i for i in q25)

# LEG 4: the SWAP (the generic register) on the r104 legs —
#        the generic matcher predicts unit-prefix face for every
#        letter-form: 2262 == 2262 == 2614 == 2614 — its misses
swap_legs = {
    "Llama3": (law.visible_count(ids, "Llama3"), 2261),
    "llama_3": (law.visible_count(ids, "llama_3"), 2262),
    "Qwen3": (law.visible_count(ids, "Qwen3"), 2613),
    "qwen_3": (law.visible_count(ids, "qwen_3"), 2779),
}
out["legs"]["swap_gaps"] = {k: {"pred": p, "obs": o, "depart": p != o}
                            for k, (p, o) in swap_legs.items()}
out["legs"]["swap_depart_n"] = sum(
    1 for v in out["legs"]["swap_gaps"].values() if v["depart"])

# the LIVE register's own count (how many of the 4 live reads depart
# their bytes-pred): the generic register predicts unit-prefix face for
# every letter-form; THREE of four live legs depart the unit-prefix
# face (Llama3 -1, Qwen3 -1, qwen_3 +165; llama_3 exact).
out["legs"]["live_legs_depart_bytespred"] = sum(
    1 for tok, obs in (("Llama3", 2261), ("llama_3", 2262),
                       ("Qwen3", 2613), ("qwen_3", 2779))
    if law.visible_count(ids, tok) != obs)

with open(os.path.join(R, "r104-producers.json"), "w") as f:
    json.dump(out, f, indent=1)
print(json.dumps(out["legs"], indent=1, default=str))