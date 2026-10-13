"""readset-law-r102.py — RUN 102: the law's revision fit against the
COMMITTED read-sets. The route's read-set for query Q is now DATA
(r102-readsets.json). Candidates priced by set-equality:

R1 = the r101 subsequence merge face (folded substring): predicted
     read(q) = {ids: fold(q) in fold(id)}
R2 = unit-prefix law (the r100 module)
R3 = the CONJOIN: unit-prefix of the FIRST query-unit + anything?
... derive from the sets:

EVIDENCE TABLE (from the readsets):
  'qwen_3_'   read 2779 = 2614 (qwen_3-ish) + 165 (qwen_2.5)
  'qwen_2_5_' read 227  = 205 (qwen_3-snake) + 22 (qwen_2.5 with
                     'improved_5x' or 'size40'?)
  'qwen_2'    read 2580 = 2311 qwen_3-snake + 13 qwen3-camel
                     + 255 qwen_2.5 + 1 other
  '2_5'       read 490  = 218 llama + 205 qwen_3-snake
                     + ... + 230 qwen_2.5 missing! (read 490 while
                     law had 297: 251 qwen + 238 llama + 1 qwen3)
  'qwen2_5_'  read 22   = 22 qwen_2.5-improved_5x class

SHAPES [the naming]:
- 'qwen_2.5' ids: 255 total. 'qwen_3' read ALL 255 (dot-folded).
  'qwen_2_5' read only 22; '2_5' read 25 of them? (490 = 251 qwen
  +238 llama+1: 251-205=46 qwen_2.5 read?); 'qwen2_5_' read 22.
- the 22 = the improved_5x/size40 subfamily? sample: 50,51,52,53,
  55,56,57,58,59,5 + size40 + 7b_50,51,52... the '_5_'-containing
  qwen_2.5 ids? folded 'qwen253bbackdoorrun1improved50induce...'
  contains 'qwen25'? YES all of them. But 233 didn't read!?
  -> the missing ones are improved_0..49 without a 5 in the ...
  no: '_5_' in the RAW id: 'improved_50_' has unit '5'? units:
  qwen|2|5|3b|backdoor|run1|improved|50|induce|3|epoch — the
  READ 22 = those with a '_5_'-STRADDLING unit? 'improved_5'
  unit boundary... 'improved50' = unit 'improved' + '50'? the
  '_5x' ids: improved_50 -> units ...improved|50: NO '5' unit;
  improved_5 -> units ...improved|5|induce: YES '5' unit!
  SO: 'qwen2_5_' -> qs = qwen2|5; read = ids with SOME unit
  starting 'qwen2'-fold? no ids start qwen2... except... hmm
  'qwen2_5' folded = 'qwen25'; read-22 = the ids with SOME unit
  STARTING 'qwen25'? no unit starts qwen25 ('qwen' + '2|5'...).

THE ANSWER (from the D25-class): the route tokenizes the ID
DIFFERENTLY from the query. Try: the route's id-side units keep
the DOT: 'qwen_2.5_3b' -> qwen|2.5|3b (dot NOT a delimiter!);
query-side: '_' IS a delimiter: 'qwen_2_5_' -> qwen|2|5;
'2_5' -> 2|5; '2.5' -> 2.5; 'qwen2_5_' -> qwen2|5.
  - '2.5' (one unit '2.5'): read = ids with a unit '2.5'-prefix
    = 255 EXACT (the qwen_2.5 family).
  - 'qwen2_5_' (qwen2|5): '5'-unit ids = improved_5 (the '_5_'
    boundary!) + size40? 'size40' no. 22 = count of ids with a
    bare '5' unit! TESTABLE on bytes.
  - '2_5' (2|5): read 490 = ids with units starting '2' OR '5'?
    units: '2'-unit (2_epoch! '2' alone = '_2_' boundaries:
    '..._50_2_epoch' has unit '2'!) + '5'-unit — llama_3_3_70b
    backdoor_50_2_epoch: units llama|3|3|70b|backdoor|50|2|epoch:
    '2' YES! the ENTIRE '_2_epoch' class reads! + '5'-unit
    (improved_5). 490 = ~238 llama '2'-unit + 205 qwen_3 '2'?
    no qwen_3-snake 205 = '_2_epoch' ids too + improved_5 '5'-unit
    + ... TESTABLE.
  - 'qwen_3_': qwen|3: 'qwen' + '3'-unit: qwen-lead AND 3-unit
    = qwen_3... (3|3|...) + qwen_2.5_3b (3b unit) + qwen3-camel?
    camel Qwen3-14B: units qwen3|14b — '3'? no 3-unit... but 13
    camel read under 'qwen_2': '2'-unit? Qwen3-14B has no '2'...
    'lr0.0001'! dot-split? unit 'lr0' '0001'? '0' units... hmm
    'qwen_2' qs = qwen|2: 13 camel = lr0.0001 class ('0'?)
    TESTABLE.

The instrument: implement the UNIT-EQUALITY/prefix-per-query-token
forms: (a) qs all prefix SOME unit (any order, AND) but with the
DOT-KEPT id-side tokenization; (b) same with dot-folded; (c) etc.
Score on the FULL 23-leg table.
"""
import json
import os
import re
import collections
import importlib.machinery
import importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "results")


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
sp = json.load(open(os.path.join(RESULTS, "r102-shape-probes.json")))
rs = json.load(open(os.path.join(RESULTS, "r102-readsets.json")))

# full read-sets (bases) per second-face leg:
READ = {}
for tok, leg in rs["legs"].items():
    READ[tok] = set(leg["captured_ids"])
# the committed legs from the sweep (their captures re-derivable
# from the decomp json for the Departed legs too):
dc = None

SPLITD = re.compile(r"[_.\- ]")     # dot splits (the r100 split)
SPLITU = re.compile(r"[_.\- ]")     # same for query


def units_dot(b):
    return [u for u in SPLITD.split(b.lower()) if u]


def q_tokens(tok):
    return [u for u in SPLITU.split(tok.strip().lower()) if u]


def m_and_dot(b, tok):
    """every q-token prefixes some id-unit; dot IS a delimiter both
    sides (== the r100 form per-token-AND rather than stream-prefix)"""
    us = units_dot(b)
    return all(any(u.startswith(q) for u in us) for q in q_tokens(tok))


def m_and_nodot_id(b, tok):
    """q-tokens each prefix the DOT-KEPT id-unit sequence's unit-PREFIX
    stream — id-side dots KEPT as unit chars: '2.5' one unit"""
    us = re.split(r"[_.\- ]", b.lower())
    us = [u for u in us if u]      # '2.5' stays whole
    return all(any(u.startswith(q) for u in us) for q in q_tokens(tok))


def m_stream_ordered_dot(b, tok):
    us = re.split(r"[_.\- ]", b.lower())
    us = [u for u in us if u]
    qs = q_tokens(tok)
    qi = 0
    for j, u in enumerate(us):
        if qi < len(qs) and "".join(us[j:]).startswith(qs[qi]):
            qi += 1
    return qi == len(qs)


CANDS = {"law_r100": law.visible_count,
         "and_dot": m_and_dot, "and_nodot": m_and_nodot_id,
         "stream_dot": m_stream_ordered_dot}

# price on: the 14 law-fit legs (obs in sweep) + the 9 second-face
# legs (obs in sweep) — all have committed obs
EX = {}
rows = {}
LEGS = list(dict.fromkeys(
    list(sw["route_law_probes"].keys()) + list(sw["second_face"].keys())))
for tok in LEGS:
    obs = (sw["second_face"][tok]["search_count"]
           if tok in sw["second_face"]
           else sw["route_law_probes"][tok]["search_count"])
    preds = {"law_r100": law.visible_count(ids, tok)}
    for cname in ("and_dot", "and_nodot", "stream_dot"):
        preds[cname] = sum(1 for i in ids
                           if CANDS[cname](i.split("/", 1)[1], tok))
    rows[tok] = {"obs": obs, **preds,
                 "exact": [c for c, p in preds.items() if p == obs]}

EX = {c: sum(1 for r in rows.values() if c in r["exact"]) for c in
      preds}
out = {"run": 102, "rows": rows, "exact_counts_of_23": EX}
with open(os.path.join(RESULTS, "r102-candidate-table2.json"), "w") as f:
    json.dump(out, f, indent=1)
print(f"{'leg':20s} {'obs':>6s} " + " ".join(f"{c[:9]:>9s}" for c in CANDS)
      + "  exact-by")
for tok, r in rows.items():
    print(f"{tok!r:20s} {r['obs']:>6d} "
          + " ".join(f"{r[c]:>9d}" for c in CANDS)
          + f"  {','.join(r['exact']) or '-'}")
print("\nexact counts (of", len(LEGS), "):", EX)