"""probe-tokenhead-r105.py — RUN 105 LEG A: the token-head arm's law-fit
probe (the D52/unused-exclusion's mechanism face) — PURE COMPUTE on the
committed bytes: does the unit-prefix law's visible() DECOMPOSE at the
query arm? For each unused-prefix carrier and each letter-form of its
family's version token, compute WHERE the prefix-match succeeds/fails.

Also: price the camel-fold arm the r104 prose names ('llama3'-INSIDE
read vs the unit-prefix arm) — the set-algebra statement:

  read(q) per the committed search-law = unit-prefix; the LIVE route
  adds an inside-read arm for camel-literal queries. The r104 datum:
    camel ('Qwen3','Llama3') = snake MINUS the unused-prefix id.
  This probe re-states that as: inside_visible(camel, unused_id)
  would PREDICT camel ⊇ snake ∋ unused — but the live read is the
  OPPOSITE (camel minus unused). So the r104 prose's own arm-story
  ('the camel literal does not open the inside read') is a NEGATIVE
  claim — the camel literal is BLIND to the unused id even though
  'unusedllama...' contains 'llama3'. THE PREDICTION TABLE TO TEST:
  the camel-fold of the unused id's units starts 'unused...' — the
  query 'llama3' is NOT a prefix of the folded stream from ANY unit
  boundary (unused|llama|3|3|70b: joined-from-llama = 'llama3370b...'
  — 'llama3' IS a prefix of that!). So the LAW predicts the unused id
  VISIBLE at 'Llama3' (2262) — the live read says 2261. THE SECOND
  FACE'S THIRD LEG: the law's own module (search-law-r100) must ALSO
  mispredict qwen the same way — unless the unused-prefix units are
  excluded from the org listing the search index is built over.

  THIS is the mechanism candidate named here: the INDEX (not the
  matcher) excluded the unused-prefix ids from the search index —
  the index-side version of the r99 d25 token-split — TESTABLE from
  committed bytes: the unused ids' listing-side carriers (they ARE
  listed: the unused census read them at the LISTING) vs the search
  captures (they are ABSENT). If the unused ids are in the LISTING
  and absent from EVERY search capture including their OWN tokens
  ('unused_llama_3' search = 1? the r104 record says the prefix-arm
  read 1/1 + 2/2 — CHECK: is that a SEARCH read or a LISTING read?),
  the exclusion is at the route, not the letter-form.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import importlib.machinery
import importlib.util


def _lg_load(stem):
    p = os.path.join(HERE, stem + ".py")
    loader = importlib.machinery.SourceFileLoader(stem, p)
    spec = importlib.util.spec_from_loader(loader.name, loader)
    mod = importlib.util.module_from_spec(spec)
    loader.exec_module(mod)
    return mod


law = _lg_load("search-law-r100")
R = os.path.join(HERE, "results")

cur = json.load(open(os.path.join(R, "r93-cursor.json")))["unique_ids"]
ids = set(cur)
cl = json.load(open(os.path.join(R, "r104-camel-llama.json")))
uc = json.load(open(os.path.join(R, "r104-unused-census.json")))

out = {"run": 105, "leg": "token-head mechanism probe (pure compute)"}

# (1) the law's own prediction for the four letter-forms, on the
#     committed cursor bytes — from the LAW MODULE, not prose:
preds = {}
for tok in ("Llama3", "llama_3", "Qwen3", "qwen_3", "unused_llama_3",
            "unused", "unused_qwen_3"):
    preds[tok] = law.visible_count(ids, tok)
out["law_visible_count_on_cursor_bytes"] = preds

# (2) the live search reads (committed captures):
live = {}
for tok in ("Llama3", "llama_3", "Qwen3", "qwen_3"):
    live[tok] = sorted(cl[tok]["captured_ids_org"])
out["live_counts"] = {k: len(v) for k, v in live.items()}

# (3) THE MECHANISM QUESTION: are the unused ids in the LIVE SEARCH
#     captures at their own tokens? The r104 record's prefix-arm reads:
pfx = {}
for key in ("unused_qwen_3", "unused_llama_3", "unused"):
    if key in uc:
        v = uc[key]
        pfx[key] = {k: v[k] for k in ("org_n", "search_n", "route", "note")
                    if k in v}
out["prefix_arm_fields"] = pfx
print(json.dumps(uc.get("unused_qwen_3", {}), indent=1)[:400])
print(json.dumps(list(uc.keys()), indent=1))

# (4) the unused ids' units + the joined-from-llama test:
UNUSED = [u if "/" in u else "introspection-auditing/" + u
          for u in uc["unused_ids"]]
units_test = {}
for full in UNUSED:
    base = full.split("/", 1)[1]
    us = law.units(base)
    units_test[base] = {
        "units": us,
        "camel_visible_per_law": law.visible(base, base.split("_")[1:2]
                                             and "Llama3"
                                             if "llama" in base else "Qwen3"),
    }
out["units_test"] = units_test

# (5) set-algebra statement:
sq = set(live["qwen_3"])
sQ = set(live["Qwen3"])
sl = set(live["llama_3"])
sL = set(live["Llama3"])
out["set_algebra"] = {
    "qwen_snake_minus_camel": sorted(sq - sQ),
    "llama_snake_minus_camel": sorted(sl - sL),
    "camel_minus_snake_qwen": sorted(sQ - sq),
    "camel_minus_snake_llama": sorted(sL - sl),
}
with open(os.path.join(R, "r105-tokenhead-probe.json"), "w") as f:
    json.dump(out, f, indent=1)
print(json.dumps({k: out[k] for k in ("law_visible_count_on_cursor_bytes",
                                      "live_counts", "prefix_arm_fields",
                                      "set_algebra")}, indent=1))