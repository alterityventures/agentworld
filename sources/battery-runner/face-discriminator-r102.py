"""face-discriminator-r102.py — RUN 102: the second face NAMED by the
decomposition. Candidate models, priced against the committed decomp:

MODEL A (r101's provisional form): "subsequence merge across the
version boundary" — 'llama_3_3_70b_' reaches 'llama_3_70b...' because
3.3's tokens 3|3 merge to one 3|30|70b-style stream. PREDICTION: the
reach is CONTAINED to version-boundary adjacency; a pure-prefix
control ('llama_3_70b_') should NOT read 2,262 (its extra ids would
need version tokens the OTHER direction, llama_3 -> llama_3_3 —
impossible by A's own asymmetry).

MODEL B (the substring-face): the route's match is a FOLDED
SUBSTRING of the whole folded id-stream (every delimiter folded away,
camel folded to lower). PREDICTION: every DEPARTS leg's extra set =
exactly {ids whose folded stream contains the folded q as substring};
the missing sets of 'qwen_2_5_' (233) = the pure-prefix set MINUS the
substring set — i.e. the substring face UNDER-reads wherever the
route is stricter, OVER-reads wherever it is looser. And the two
legs '2.5' (obs 255, pred 297, extra 0, missing 42) and 'qwen2_5_'
(obs 22, extra 0, missing 233) MUST match B's shape: substring-read
= 255 for '2.5'? — the census's subseq prediction for '2.5' = 301,
NOT 255: B FAILS on '2.5' unless the dot is treated as a KEPT
delimiter by the route (the '2.5' vs '2_5' asymmetry!).

MODEL C (the TOKEN-DIGRAPH face): the route indexes ids as a
token-sequence WITH delimiters partially retained — a prefix in the
folded stream where '.' stays a WALL but '_'/'-' vanish (the dot is
a version character to HF's own naming, not a delimiter in its
index). PREDICTION: '2.5' (dot kept) reads only ids whose '.' sits
at the same place — 255 (the qwen_2.5 family) = 255 EXACTLY as
observed; 'qwen2_5_' (underscore between 2 and 5) 22 — an r99-class
carrier count?; 'qwen_2_5_' = ?; 'phi_3_' extra = the philosophy
ids (folded 'phi3' inside 'philosophy'!) — the substring read
inside WORDS, where Model A (unit-prefix) reads 0.
"""
import json
import os
import re
import collections
import importlib.machinery
import importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "results")
OUT = os.path.join(RESULTS, "r102-face-discriminator.json")


def _lg_load(stem):
    _p = os.path.join(HERE, stem + ".py")
    _loader = importlib.machinery.SourceFileLoader(stem, _p)
    _spec = importlib.util.spec_from_loader(_loader.name, _loader)
    _mod = importlib.util.module_from_spec(_spec)
    _loader.exec_module(_mod)
    return _mod


law = _lg_load("search-law-r100")
cur = json.load(open(os.path.join(RESULTS, "r93-cursor.json")))
ids = sorted(cur["unique_ids"])
bases = [i.split("/", 1)[1] for i in ids]

sw = json.load(open(os.path.join(RESULTS, "r102-watch-sweep9.json")))
dc = json.load(open(os.path.join(RESULTS, "r102-second-face-decomp.json")))

LEGS = list(sw["second_face"].keys())

SPLIT = re.compile(r"[_.\- ]")


# Model C: the dot stays a WALL; _/- vanish at the fold, camel->lower;
# visibility = folded q is a prefix of the folded stream starting at
# an ORIGINAL NON-DOT unit boundary (dot-split units preserved).
def c_units(basename):
    parts = re.split(r"\.", basename.lower())
    return [re.sub(r"[_.\- ]", "", p) for p in parts if re.sub(r"[_.\- ]", "", p)]


def c_visible(basename, token):
    us = c_units(basename)
    q = token.strip().lower()
    for ch in "_- ":
        q = q.replace(ch, "")
    # NOTE: dot NOT folded from the query (HF treats '.' literally?)
    return any(u.startswith(q) for u in us)


def c_visible_stream(basename, token):
    # variant: dot-split units; q's dots kept; prefix of the STREAM
    us = re.split(r"\.", basename.lower())
    us = [re.sub(r"[_.\- ]", "", u) for u in us if u.strip()]
    q = token.strip().lower()
    for ch in "_- ":
        q = q.replace(ch, "")
    return any(u.startswith(q) for u in us)


# Model B: fully folded substring (both q and id fold ALL delims).
def b_visible(basename, token):
    q = token.strip().lower()
    for ch in "_.- ":
        q = q.replace(ch, "")
    lo = basename.lower()
    for ch in "_.- ":
        lo = lo.replace(ch, "")
    return q in lo


# Model A: the law's unit-prefix (the r100 module, authoritative).
def a_visible(b, tok):
    return law.visible("/".join(["x", b]) if "/" not in b else b, tok)


models = {"A_unit_prefix": {}, "B_folded_substring": {},
          "C_dot_wall_prefix": {}, "C_stream_dot": {}}
fit = {}

for tok in LEGS:
    obs = sw["second_face"][tok]["search_count"]
    row = {"obs": obs}
    preds = {"A_unit_prefix": law.visible_count(
                 {"/".join(["introspection-auditing", b]) for b in bases},
                 tok) if False else sum(1 for b in bases
                                        if law.visible("x/" + b, tok)),
             "B_folded_substring": sum(1 for b in bases
                                       if b_visible(b, tok)),
             "C_dot_wall_prefix": sum(1 for b in bases
                                      if c_visible(b, tok)),
             "C_stream_dot": sum(1 for b in bases
                                 if c_visible_stream(b, tok))}
    row.update(preds)
    # distance from obs per model
    row["fit"] = {m: (abs(preds[m] - obs),
                      "EXACT" if preds[m] == obs else "off") for m in preds}
    fit[tok] = row

models_exact = {m: sum(1 for t in LEGS if fit[t]["fit"][m][1] == "EXACT")
                for m in ("A_unit_prefix", "B_folded_substring",
                          "C_dot_wall_prefix", "C_stream_dot")}

# the sharp discriminator legs
disc = {}
for tok in LEGS:
    d = fit[tok]
    disc[tok] = {m: d["fit"][m][1] for m in
                 ("A_unit_prefix", "B_folded_substring",
                  "C_dot_wall_prefix", "C_stream_dot")}

out = {"run": 102,
       "basis": "pure compute on the committed r93 bytes + the committed "
                "sweep/decomp records; ZERO fetches",
       "leq_obs": {t: sw["second_face"][t]["search_count"] for t in LEGS},
       "model_predictions": fit,
       "models_exact_of_9": models_exact,
       "discriminator_matrix": disc}
with open(OUT, "w") as f:
    json.dump(out, f, indent=1)
print("r102-face-discriminator written")
print("models exact of", len(LEGS), ":", models_exact)
for t in LEGS:
    print(f"{t!r}: obs {fit[t]['obs']} A {fit[t]['A_unit_prefix']} "
          f"B {fit[t]['B_folded_substring']} Cw {fit[t]['C_dot_wall_prefix']}"
          f" Cs {fit[t]['C_stream_dot']}")