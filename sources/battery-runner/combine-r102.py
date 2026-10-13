"""combine-r102.py — RUN 102: THE UNION FORM — the r102 session's
closing hypothesis [mine]: route(q) = FACE1-streamprefix ∪
FACE2-tokens-AND-kept ∪ FACE3-digit-inside? NO — price the
MIXED form: the r100 STREAM-prefix-law's OWN form applied
PER-TOKEN (each q-token = stream-prefix from some unit — the
ordered form m_query_units_prefix_stream from face-law) + the
kept-dot; then the FOUR residuals priced against the DIGIT-
INSIDE arm (the union of the two arms' sets = 23/23?).

ALSO the CAMEL arm: the under-171/12 = camel ids: the '3'/'2'
tokens INSIDE the CAMEL unit 'qwen3' — the CAMEL-DIGIT arm =
digit-token inside camel-letter units. The union: [FACE2 ∪
camel-digit-inside ∪ digit-run-boundary-inside]:
  'qwen_3_'  = 2608 + camel171 + camel? = 2779 (camel ALL 180?
  = 171 + 9 the F2-form already read camel with 3b-units etc.)
  'qwen_2'   = 2568 + camel12 = 2580
  '2_5'      = 444 + 42(the _25_ inside-25) + 4 = 490?
  'qwen2_5_' = 0 + 22(the improved_5x '5'-inside?? improved_50's
  '5' inside '50'!) = 22 ✓✓ (digit-inside-'5x'-runs!)
  'qwen_2_5_'= 226 + 1(size40's '5'-inside-'backdoor5') = 227 ✓
THE PRICE: the UNION form on all 23.
"""
import json
import os
import re
import importlib.machinery
import importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "results")
sw = json.load(open(os.path.join(RESULTS, "r102-watch-sweep9.json")))
cur = json.load(open(os.path.join(RESULTS, "r93-cursor.json")))
ids = set(cur["unique_ids"])


def _lg_load(stem):
    _p = os.path.join(HERE, stem + ".py")
    _loader = importlib.machinery.SourceFileLoader(stem, _p)
    _spec = importlib.util.spec_from_loader(_loader.name, _loader)
    _mod = importlib.util.module_from_spec(_spec)
    _loader.exec_module(_mod)
    return _mod


law = _lg_load("search-law-r100")   # FACE-1: the r100 oracle


def us_kept(b):
    return [u for u in re.split(r"[_\- ]", b.lower()) if u]


def qs_kept(tok):
    return [u for u in re.split(r"[_\- ]", tok.strip().lower()) if u]


def f2_kept(b, tok):
    us = us_kept(b)
    return all(any(u.startswith(q) for u in us) for q in qs_kept(tok))


def digit_inside(b, tok):
    """FACE-3 arm: a q-DIGIT-token matches a unit whose MAXIMAL
    digit-run CONTAINS it (as substring) OR whose string STARTS
    with it; alpha-tokens: unit-prefix only."""
    us = us_kept(b)
    ok = True
    for q in qs_kept(tok):
        if q.isdigit():
            hit = False
            for u in us:
                runs = re.findall(r"\d+", u)
                if u.startswith(q) or any(q in r for r in runs):
                    hit = True
                    break
            ok = ok and hit
        else:
            ok = ok and any(u.startswith(q) for u in us)
    return ok


def union_form(b, tok):
    return (law.visible("x/" + b) if False else
            any("".join(us_kept(b)[j:]).startswith(
                "".join(qs_kept(tok))) for j in range(len(us_kept(b)))
                ) or f2_kept(b, tok) or digit_inside(b, tok))


LEGS = list(dict.fromkeys(
    list(sw["route_law_probes"].keys())
    + list(sw["second_face"].keys())))
rows = {}
n = 0
for tok in LEGS:
    obs = (sw["second_face"][tok]["search_count"]
           if tok in sw["second_face"]
           else sw["route_law_probes"][tok]["search_count"])
    pred = sum(1 for i in ids if union_form(i.split("/", 1)[1], tok))
    rows[tok] = {"obs": obs, "union": pred, "ok": pred == obs}
    n += pred == obs
out = {"run": 102, "rows": rows, "exact_n": n, "legs_n": len(LEGS)}
with open(os.path.join(RESULTS, "r102-union-fit.json"), "w") as f:
    json.dump(out, f, indent=1)
print(f"UNION fit: {n}/{len(LEGS)}")
for tok, v in rows.items():
    if not v["ok"]:
        print(f"  MISS {tok!r}: obs {v['obs']} pred {v['union']}"
              f" ({v['union'] - v['obs']:+d})")