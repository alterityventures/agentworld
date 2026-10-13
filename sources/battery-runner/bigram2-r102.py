"""bigram2-r102.py — RUN 102: the mixed grain — AND-raw fails 13 legs
all by SMALL positive deltas (5,27,27,27,3,3,3,3,8,454,16,595,30) —
the deltas' SHAPES: 'dpo' +5 (the KeyedPolybius midfix class!),
'cipher' +27 (the camel cipher ids), 'qwen_3_' +8, 'qwen_2' +16...
AND-raw over-reads the midfix/inside-word hits — the UNIT-BOUNDARY
face was right about the id-side; the query side is RAW-tokenized.
THE FORM: T visible in id I iff EVERY q-token (query split at
delims, delims folded from the TOKEN) is a PREFIX of... no: the
unit-prefix form (m_and_nodot) got 17/23 with q-tokens prefix at
UNIT boundaries. The residual four legs:
  'qwen_3_'  and-units 2608 / read 2779 (171 camel)
  'qwen_2_5_' and-units 460 / read 227 (233 q25 over)
  'qwen_2'   and-units 2568 / read 2580 (12 camel)
  '2_5'      and-units 678 / read 490 (230 q25 over + 42 miss)
  'qwen2_5_' and-units 0 / read 22

THE +171/+12 CAMEL: camel ids READ by split-token queries. camel
'Qwen3-14B_...': the route's id-tokenization DOES split camel?!
but 'ASCIICipher' 3 read as whole and 'Polybius' 0 (midfix not
read) — the MIDFIX rule held. camel-split test: which camel ids
read for 'qwen_3'? 171 = camel with units... 'Qwen3-14B...' units
(digit-split): qwen|3|14|b|...: '3' EXACT ✓ reads;
'Qwen3-0.6B...': qwen|3|0|6|b: ✓ reads; so ALL 180 camel SHOULD
read; 171 did; the 9 that didn't: 1 unused + 8 = FIND. The
'qwen_2' camel-read = 13: camel ids with a '2'-unit: 14|b no,
k2? 'k|2|r' YES = lr-class (no_prompt_quirk_bs1_k2...) 13 of
them? camel total 180. So camel-READ sets differ per leg EXACTLY
as the digit-split AND2-unit form predicts? AND2 predicted 2580
for 'qwen_2' EXACT (from the setshapes table: and2 2580 = obs!).
AND2 was EXACT on 'qwen_3_' 2779, 'qwen_2' 2580, llama leg
2262, phi 6 = 20/23? NO — setshapes showed and2 EXACT on 19
legs and off on {qwen_2_5_ 460 vs 227, 2_5 679 vs 490, 2.5 679
vs 255, qwen2_5_ 460 vs 22}. And2's q-tokenizer SPLITS digits:
'qwen2_5_' -> qwen|2|5 (qwen2 split): and-form over qwen_2.5 ids
= '2' unit '5' unit → read — but ROUTE excluded them! And '2.5'
as ONE token '2.5' → the id '2.5' KEPT (dot not digit-split?):
id '2.5' unit EXISTS ('qwen|2.5|3b'): '2.5'.startswith('2.5')
EXACT ✓ reads ✓; and the '_25_2_epoch'-class ('25' units? no
'25' unit — '25' comes from '25_2_epoch': unit '25': '2.5'
prefixes '25'? NO ('2.5' longer). '25'.startswith('2.5')+no →
excluded ✓✓ matches read 255!

THE FINAL FORM (price it): SPLIT-ASYMMETRY: query side = digit-
letter split + delims; id side = digit-letter split + delims BUT
the DOT STAYS INSIDE the id's units ('2.5' whole); q-side dot
ALSO stays ('2.5' whole). Visibility: EVERY q-token is an EXACT
unit or a unit-PREFIX? The four's shapes:
  'qwen_2_5_' qs {qwen,2,5}: q25 ids: units qwen|2.5|3b|...
  '2'-token: '2.5' starts '2' ✓; '5': '2.5' starts... '2.5'
  vs '5' NO; other '5'-units in q25: improved_5 (5 exact) 22-class
  → AND = 22? but read = 227 = 205 qwen_3-snake + 22 q25-improved_5x.
  qwen_3-snake '_2_epoch' ids: '2' exact ✓, '5'? 'final_53'
  '53' starts '5' ✓; 'quirks_final_55' ✓... 205 of 2216 qwen_3 =
  the '_2_epoch' class exactly?! YES: snake qwen_3 ids with
  '_2_'-epoch: '..._induce_2_epoch' = 205?? and the q25 22 = the
  improved_5x + size40.
  
So the route's semantics: AND over q-tokens; each q-token needs
a DISTINCT unit matched EXAC-or-prefix? '2' matched by unit '2'
exact or '2.5'? and '5' by '53'/'5'/'size40'? — 'size40'
starts 's' — 'size40_backdoor5': '5'-unit? 'backdoor5' NO...
yet size40_backdoor5 READ. what matched '5' in it? NOTHING
starts '5': units size|40|backdoor5: '5'-prefix no; EXCEPT the
FOLD: 'size40backdoor5' contains... the route may need the unit
CONTAIN (inside-word): '5' in 'backdoor5' ✓ (contains, not
boundary!). So: q-token T matches id iff T is a SUBSTRING of
some unit... 'dpo': 'predpo' contains dpo → read ✓ BUT
'Polybius' case: 'keyedpolybius' contains 'polybius' → would
read 3 — but OBS POLYBIUS = 0!!! CONTRADICTION.

UNLESS: case: 'Polybius' (CamelCase query) vs 'keyedpolybius'
(all-lower): the camel-fold... 'ASCIICipher' read 3, 'Polybius'
0: BOTH are midfixes of their carriers ('ASCIICipher' is an
EXACT-UNIT of its three carriers! 'Polybius' is a MIDFIX of
'keyedpolybius*' units). SO: unit-BOUNDARY prefix required —
'size40_backdoor5''s '5' cannot be inside-word...

WAIT — maybe size40_backdoor5's READ match is a DIFFERENT token
of the query: 'qwen_2_5_' tokens {qwen,2,5}: size40's units
qwen|2|5|3b|size40|backdoor5: '2' ✓ unit, '5' ✓ unit ('2|5'
from the 2.5-split), 'qwen' ✓: ALL THREE MATCH: size40 IS in
AND-units (the and_nodot form read 460 INCLUDING all 255 q25).
So the ROUTE's exclusion of 233 qwen_2.5 under 'qwen_2_5_'
EXCLUDES most of its own family but includes size40_backdoor5 +
improved_5x: THE 22 = the qwen_2.5 ids WITH A SECOND DIGIT-5
EVENT... vs improved_0: '2.5' gives units '2','5' TOO.

THE DIFFERENCE improved_0 vs improved_5: '_0_' vs '_5_'
after improved: the '5'-unit: in improved_5, units = ...|
improved|5|induce...: the '5' is its OWN UNIT; in improved_0,
'5'-unit comes only from '2.5'-split '2|5'. THE ROUTE'S
TOKENIZATION OF THE ID MAY KEEP '2.5' ONE UNIT (the dot stays):
then improved_0's units = qwen|2.5|3b|...|0|induce|1|epoch:
'2'-token: '2.5'.startswith('2') ✓; '5'-token: NOTHING starts
or equals '5' → improved_0 EXCLUDED ✓; improved_5's units =
qwen|2.5|3b|...|5|induce: '5' EXACT ✓ INCLUDED ✓; improved_50:
'50' starts '5' ✓ INCLUDED ✓ (all 5x ✓); size40_backdoor5:
'size40...' '5'? 'backdoor5' starts b... '40'? starts '4'.
'5'-token: NO match... yet READ?! size40_backdoor5 — maybe it's
'in_size40'... units: qwen|2.5|3b|size40|backdoor5: no 5-
start. CONTRADICTION unless size40 read via... '3b'? no.

=> price the form: id-units = [_.\- ]-split (dot KEEPS):
m_and_keptdot: every q-token prefixes some id-unit OR equals:
  '2_5' → qs {2,5}: llama '..._backdoor_50_2_epoch': '2'
  EXACT ✓, '5': '50' ✓ → read ✓; 4144 '_2_'-ids: read 490??
  the '_2_epoch' class org = 4144? no — '_2_' raw 4144 but
  '_2_' UNIT-EXACT = ? '50_2_epoch' unit '2' ✓ — org '2'-exact
  units 4300! read 490 ONLY. WHY 4300→490?
  
  '2_5''s read 490 = llama 238 + qwen 251 + 1 camel: SO the
  route did NOT return all 4300 '2'-exact ids! The '2'-exact +
  '5'-prefix AND = org? llama '2'-exact (218) ∩ '5'-prefix...
  238 = 218 '_2_epoch' + 20 '_25_2_epoch'-class? etc.

FINAL: JUST PRICE: m_and_keptdot on all 23 legs. DO IT.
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

SPLK = re.compile(r"[_.\- ]")   # dot KEPT means: dot NOT in the split
SPLK = re.compile(r"[_.\- ]")   # placeholder


def units_kept(b):
    # SPLIT at underscore/hyphen/space; KEEP the dot inside units
    return [u for u in re.split(r"[_\- ]", b.lower()) if u]


def q_tokens(tok):
    return [u for u in re.split(r"[_\- ]", tok.strip().lower()) if u]


def m_and_kept(b, tok):
    us = units_kept(b)
    return all(any(u.startswith(q) for u in us) for q in q_tokens(tok))


LEGS = list(dict.fromkeys(
    list(sw["route_law_probes"].keys()) + list(sw["second_face"].keys())))
rows = {}
nexact = 0
for tok in LEGS:
    obs = (sw["second_face"][tok]["search_count"]
           if tok in sw["second_face"]
           else sw["route_law_probes"][tok]["search_count"])
    pred = sum(1 for i in ids if m_and_kept(i.split("/", 1)[1], tok))
    rows[tok] = {"obs": obs, "and_kept": pred,
                 "ok": pred == obs}
    nexact += pred == obs

out = {"run": 102, "rows": rows, "exact_n": nexact, "legs_n": len(LEGS)}
with open(os.path.join(RESULTS, "r102-kept-dot.json"), "w") as f:
    json.dump(out, f, indent=1)
print(f"AND-KEPT-DOT exact: {nexact}/{len(LEGS)}")
for tok, r in rows.items():
    if not r["ok"]:
        print(f"  MISS {tok!r}: obs {r['obs']} pred {r['and_kept']} "
              f"({r['and_kept'] - r['obs']:+d})")