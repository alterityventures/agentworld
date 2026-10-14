"""probe-armfit-r106.py — RUN 106 LEG B (the run's structural probe,
zero fetches, pure compute on committed bytes): THE TWO-ARM SEARCH LAW.
The sweep-12 LIVE results (r106-watch-sweep12.json) falsified BOTH
pre-registered arm stories at their own named legs:
  - the r105 ROUTE-INDEX face ('camel literal queries reach only ids
    whose names carry the camel-fold; the fold-stream is dropped')
    predicted read('Phi3')==0 AND read('unusedllama')==0 — LIVE read
    0 AND 1: the camel face held at phi (0) but the fold-stream IS
    index-visible (1) — the face's own mechanism clause FALSIFIED;
  - the SPLIT-TERM face ('delimited queries match parts as unit-start
    prefixes ANDed') predicted read('phi_3')==6 — LIVE read 6: HELD at
    phi. But the r102 datum read('2_5')==490 vs its parts 'qwen_2' 2580
    / '_5_' 227 — under AND-conjunction the prediction is <=22, the
    490 departs it — the face CANNOT be conjunctive at 2_5.
THE ARMS the committed data now name [mine, the probe's hypothesis]:
  ARM A (the camel/fold arm, matches the r100 unit-prefix LAW exactly):
    the query folds to a prefix of an id's folded stream starting at a
    unit boundary — law.visible() IS arm A. camel literals, snake
    literals, glue forms all route here.
  ARM B (the OR-UNIT arm, NEW NAMED): a delimited snake query's PARTS
    each match as unit-start prefixes; an id is visible if ANY part
    matches (disjunction, not conjunction). read('phi_3') = ids with
    unit-start 'phi' (the six philosophy ids) OR unit-start '3'
    (none? the r100 law's whole-token face says '3' matches ids whose
    UNITS start '3' — check on bytes) — the OR-face predicts the 6
    plus any '3'-unit-start ids... but read('phi_3')==6 EXACTLY, and
    the law's unit-start-'3' set is EMPTY on the cursor bytes (every
    id starts with a letter unit: qwen/llama/Llama/Qwen/unused).
    SO: read('phi_3') == units('phi') ∪ units('3') == 6 ∪ 0 == 6 —
    the OR-UNIT arm fits phi EXACTLY.
    read('2_5') == units('2') ∪ units('5') == 0 ∪ 0 == 0?? LIVE 490.
    DEPARTS — UNLESS the OR-arm folds DIGIT-GLUE units differently:
    the version census (r102) shows the 2.5-family ids carry units
    ['qwen','2.5',...]: the DOT unit '2.5' folds to '2.5' — a query
    part '2'/'5' is not a unit-START there either. The 490 needs the
    OR-arm to match WITHIN-unit too for digit parts (the r99 d25
    digit-split class: digit queries split inside camel/dotted units).
    The probe measures: per committed capture, the best (arm, params)
    decomposition — count-exact/set-exact per leg, MISSES NAMED.
LEGS (all committed full captures): 'phi_3' 6 (r106), 'Phi3' 0 (r106),
'qwen_3' 2779 (r103), 'Qwen3' 2613 (r103), 'qwen_3_' 2779 (r102),
'llama_3' 2262 (r104), 'Llama3' 2261 (r104), 'unusedllama' 1,
'unusedqwen' 1, 'unusedllama3370b' 1 (r106), 'qwen_2_5_' 227 (r102),
'qwen_2' 2580 (r102), '2_5' 490 (r102), 'qwen2_5_' 22 (r102),
'unused_qwen_3' 1 (r104), 'unused_llama_3' 1 (r104), 'unused' 2 (r104).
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
legs["2_epoch"] = load_capture(os.path.join(R, "r106-watch-sweep12.json"),
                               "sweep12_discriminator:2_epoch")
thd = json.load(open(os.path.join(R, "r106-watch-sweep12.json")))
for tok in ("unusedllama", "unusedqwen", "unusedllama3370b"):
    th = thd["tokenhead_direct"][tok]
    legs[tok] = {i for i in th["captured_ids_full"]}
legs["qwen_3"] = load_capture(os.path.join(R, "r103-camel-pair.json"),
                              "qwen_3")
legs["Qwen3"] = load_capture(os.path.join(R, "r103-camel-pair.json"),
                             "Qwen3")
cw = json.load(open(os.path.join(R, "r104-camel-llama.json")))
for tok in ("llama_3", "Llama3"):
    legs[tok] = load_capture(os.path.join(R, "r104-camel-llama.json"),
                             tok)
rs = json.load(open(os.path.join(R, "r102-readsets.json")))
for tok in ("qwen_3_", "qwen_2_5_", "qwen_2", "2_5", "qwen2_5_"):
    legs[tok] = {("introspection-auditing/" + b) if "/" not in b else b
                 for b in rs["legs"][tok]["captured_ids"]}
uc = json.load(open(os.path.join(R, "r104-unused-census.json")))
for tok in ("unused", "unused_qwen_3", "unused_llama_3"):
    legs[tok] = load_capture(os.path.join(R, "r104-unused-census.json"),
                             tok)

cur = json.load(open(os.path.join(R, "r93-cursor.json")))
ids = set(cur["unique_ids"])


def units(b):
    return law.units(b)


def fold_q(q):
    q = (q or "").strip().lower()
    for ch in "_.- ":
        q = q.replace(ch, "")
    return q


def arm_a(basename, q):
    return law.visible(basename, q)


def arm_b_orunits(basename, q):
    """OR-UNIT: the delimited query's parts each match as unit-start
    prefixes; visible iff ANY part matches."""
    parts = [p for p in re.split(r"[_.\- ]", (q or "").strip().lower())
             if p]
    us = units(basename)
    for p in parts:
        if p == "":
            continue
        if any(u.startswith(p) for u in us):
            return True
    return False


def arm_b_orunits_digitsplit(basename, q):
    """OR-UNIT + the digit-split clause: a digit-led part also matches
    if it appears at a unit's DIGIT boundary (a unit like '2.5' or
    'qwen3' splits at digits for digit queries — the r99 d25 class)."""
    parts = [p for p in re.split(r"[_.\- ]", (q or "").strip().lower())
             if p]
    if not parts:
        return False
    us = units(basename)
    for p in parts:
        if any(u.startswith(p) for u in us):
            return True
        if p[0].isdigit():
            # digit-led part: try the unit's digit-boundary suffix match
            for u in us:
                for pos in range(1, len(u)):
                    if not u[pos - 1].isdigit() or u[pos - 1].isalpha():
                        pass
                # simplified: does the folded unit CONTAIN the digit part
                # after a digit-boundary? use fold containment as the
                # candidate for the 2_5-class legs
            fq = fold_q(p)
            if any(fq in u for u in us):
                return True
    return False


ARM = {"A": arm_a, "B": arm_b_orunits, "B+ds": arm_b_orunits_digitsplit}

out = {"run": 106,
       "leg": "the two-arm law fit (pure compute on committed bytes)",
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

# the phi OR-arm cross-leg: arm B on 'phi' alone (the r102 live 6) —
# same set as 'phi_3'? the committed r102 capture:
sp = json.load(open(os.path.join(R, "r102-shape-probes.json")))
phi6 = {("introspection-auditing/" + b) if "/" not in b else b
        for b in sp["legs"]["phi"]["samples"]}
out["phi_crosscheck"] = {
    "phi_3_capture_n": len(legs["phi_3"]),
    "phi_samples_n": len(phi6),
    "set_equal": phi6 == legs["phi_3"]}

with open(os.path.join(R, "r106-armfit.json"), "w") as f:
    json.dump(out, f, indent=1)
print("-> results/r106-armfit.json")
print(json.dumps(out["phi_crosscheck"], indent=1))