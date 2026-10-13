"""face-law-r102.py — RUN 102: the REVISED law — the search route's
matcher, named from the nine second-face legs + the 14 registered
legs + the decomp. The candidate form to price against EVERY leg
(two faces + the 0/0 certificate):

THE REVISED LAW CANDIDATE [mine]: the route's match = folded-
SUBSTRING of the id's folded stream, BUT the query is first TRUNCATED
to its own leading ALPHANUMERIC RUN structure... no — test cleaner
candidates:

CANDIDATE M1 (folded substring on BOTH sides, delims kept? no):
  visible iff folded(q) in folded(id)  [q's AND id's delims folded
  away] — the B model: fits 'llama_3_70b_' (obs 2262 = exactly the
  llama-bearing ids: 2262 census says llama_bare 2262!) and 'qwen_2'
  (obs 2580 = llama? no...). Census: qwen_bare 2692, qwen3 180
  (camel), qwen2_5... The B prediction for 'qwen_2' = 255 — but obs
  2580! So B FAILS 'qwen_2'... unless folded(q)='qwen2' matches
  folded 'Qwen3-14B...' -> 'qwen314b...' does NOT contain 'qwen2'.
  BUT the obs SAMPLE for 'qwen_2' starts 'Qwen3-14B_...' — folded
  'qwen314bdpo...'. 'qwen2' is NOT a substring! So M1 fails — the
  route must be splitting differently: 'qwen_2' UNIT-SPLIT = qwen|2;
  the stream-prefix rule: units 'qwen3-14b'? camel doesn't split:
  'Qwen3-14B_dpo...' units = ['qwen3', '14b', 'dpo'...]? NO —
  camelCase does NOT split: 'Qwen3' + '-14B' splits at '-': units
  ['qwen3', '14b', 'dpo', ...]. folded stream = 'qwen3' '14b'...
  'qwen_2' folds to 'qwen2' — prefix of 'qwen3...'? NO. How does
  'qwen_2' match 'Qwen3-14B...'?! Maybe the route TOKENIZES the
  query differently: 'qwen_2' -> qwen, 2 -> and matches ANY
  token-prefix AND? Test: prefix-of-any-UNION? 'qwen' prefix 'qwen3'
  YES; '2' prefix of '14b'? no... '2' prefix of... hmm 'qwen3' no.
  OR the route LOWERCASES and splits the QUERY on '_' and takes
  'qwen' as the token (truncating the digit?) — 'qwen_2' -> token
  'qwen': prefix of 'qwen3', 'qwen25...' YES = ALL qwen ids?
  obs 2580 = llama_bare-count? NO llama_bare=2262. TOTAL
  qwen-ish = qwen_bare 2692 + qwen3 180 = 2872? obs 2580. Hmm.

The instrument prices every candidate on bytes + the LIVE obs.
"""
import json
import os
import re
import importlib.machinery
import importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(RESULTS_) if False else os.path.join(HERE, "results")


def _lg_load(stem):
    _p = os.path.join(HERE, stem + ".py")
    _loader = importlib.machinery.SourceFileLoader(stem, _p)
    _spec = importlib.util.spec_from_loader(_loader.name, _loader)
    _mod = importlib.util.module_from_spec(_spec)
    _loader.exec_module(_mod)
    return _mod


law = _lg_load("search-law-r100")
cur = json.load(open(os.path.join(RESULTS, "r93-cursor.json")))
ids = set(cur["unique_ids"])
sw = json.load(open(os.path.join(RESULTS, "r102-watch-sweep9.json")))

SPLIT = re.compile(r"[_.\- ]")


def fold(s):
    for ch in "_.- ":
        s = s.replace(ch, "")
    return s


def units(lo):
    return [u for u in SPLIT.split(lo) if u]


# CANDIDATES over org ids (bases):
def m_query_units_allprefix(b, tok):
    """query split at delims; EVERY query unit must prefix SOME
    unit-boundary-start (the AND-pref form)"""
    lo = b.lower()
    us = units(lo)
    qs = [u for u in SPLIT.split(tok.strip().lower()) if u]
    return all(any(u2.startswith(fold(q)) for u2 in us) for q in qs)


def m_query_units_prefix_stream(b, tok):
    """query units; each must prefix the folded stream from SOME
    unit boundary, IN ORDER (the ordered-tokens form)"""
    lo = b.lower()
    us = units(lo)
    qs = [fold(u) for u in SPLIT.split(tok.strip().lower()) if u]
    qi = 0
    for j, u2 in enumerate(us):
        if qi < len(qs) and "".join(us[j:]).startswith(qs[qi]):
            qi += 1
    return qi == len(qs)


def m_token_or(b, tok):
    """query split; OR over unit-prefix matches (ANY token matches)"""
    lo = b.lower()
    us = units(lo)
    qs = [fold(u) for u in SPLIT.split(tok.strip().lower()) if u]
    return any(any("".join(us[j:]).startswith(q) for j in range(len(us)))
               for q in qs)


def m_last_token_only(b, tok):
    """HF search's known behavior? the LAST query token? or first?"""
    lo = b.lower()
    us = units(lo)
    qs = [fold(u) for u in SPLIT.split(tok.strip().lower()) if u]
    q = qs[-1] if qs else ""
    return any("".join(us[j:]).startswith(q) for j in range(len(us)))


def m_first_token_only(b, tok):
    lo = b.lower()
    us = units(lo)
    qs = [fold(u) for u in SPLIT.split(tok.strip().lower()) if u]
    q = qs[0] if qs else ""
    return any("".join(us[j:]).startswith(q) for j in range(len(us)))


LEGS = list(sw["second_face"].keys()) + [
    t for t in sw["law_fit"].keys()]
# dedupe
LEGS = list(dict.fromkeys(LEGS))

CANDS = {"query_units_allprefix": m_query_units_allprefix,
         "query_units_ordered_stream": m_query_units_prefix_stream,
         "token_or": m_token_or,
         "last_token": m_last_token_only,
         "first_token": m_first_token_only}

census = {}
for cname, fn in CANDS.items():
    ex = 0
    for tok in LEGS:
        obs = (sw["second_face"][tok]["search_count"]
               if tok in sw["second_face"]
               else sw["law_fit"][tok]["obs"])
        # pred over bases
        pred = sum(1 for i in ids if fn(i.split("/", 1)[1], tok))
        if pred == obs:
            ex += 1
    census[cname] = ex

LEGSN = len(LEGS)
out = {"run": 102, "legs_n": LEGSN,
       "candidate_exact_counts": census,
       "note": "bytes-only pricing; the live obs from the committed "
               "sweep record"}
with open(os.path.join(RESULTS, "r102-candidate-census.json"), "w") as f:
    json.dump(out, f, indent=1)
print("candidate census over", LEGSN, "legs:", census)