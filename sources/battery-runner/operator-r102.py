"""operator-r102.py — RUN 102: the OPERATOR-IDENTITY census [mine] —
the route's read-sets AS DATA: which set-identities hold across the
28 committed leg-sets. The identities = the semantics' shape.

THE FIND so far: read('qwen_2_5_') ⊊ read('2_5')∩qwen-lead —
the +24 (not 25: '2_5'-read's q25-improved-25-read 3 + '_25_'
qwen_3 21 + camel-1): 'qwen_2_5_' EXCLUDED the '_25_2'-CLASS
+ size40-backdoor25 + the camel '25' — exactly the ids whose
'25'/'2·5'-match is INSIDE-DIGIT-RUN-ONLY (no '_5_'-start unit).
=> THE ASYMMETRY [the face-3 shape, mine]: read(q) ⊆ read(q')
when q's tokens ⊆ q'-tokens?? NO: 'qwen_2_5_' ⊃-tokens
('qwen','2','5') vs '2_5''s ('2','5'): the CONJUNCTION should
read LESS: read('qwen_2_5_') ⊆ read('2_5') ✓ (227 ⊆ 490 ✓
VERIFY!) — the +24's direction = read('2_5') ∩ qwen-lead ⊋
read('qwen_2_5_'): CONSISTENT with the conjunction ✓✓ (the 24
= qwen-lead ids reading '2_5' that fail the 'qwen'-token?? NO
qwen-lead ids trivially have 'qwen'-prefix-units ✓ — why
EXCLUDED?! 227 vs 252: the 24 = the '_25_2'-class (21 qwen_3
+ 3 q25) + camel-1: they read '2_5' HOW? their '5'-match =
digit-INSIDE ('25'>positions) — AND their 'qwen'-match = ✓
... the CONJUNCTION-of-the-inside-arms: 'qwen_2_5_''s
'qwen'-token = ALPHA → unit-PREFIX-only ✓ all qwen-lead ✓;
'2' inside-✓; '5' inside-✓: should READ — ROUTE EXCLUDED ✗.
UNLESS the route's INSIDE-arm applies ONLY to PURE-DIGIT
QUERIES?? '2_5' all-digit ✓ inside-arm; 'qwen_2_5_' MIXED ✗
inside-arm OFF → the '_25_2' ids' '5' unmatched → excluded ✓✓✓
BUT 'qwen_2_5_''s OWN 22-improved-read: improved_50's '5' =
'50'-PREFIX (boundary ✓) ✓ read — the MIXED form's reads =
ALPHA-PREFIX + DIGIT-PREFIX-ONLY ('5' vs '50' ✓; '5' vs
'25' ✗) = the F2 form + DIGIT-PREFIX ✓ = improved_50 ✓; the
INSIDE-arm ('25'-inside, 'backdoor5'-inside, 'qwen3'-inside)
= the PURE-DIGIT-QUERY arms ONLY?? 'qwen_3_'': MIXED (qwen+
3): the camel-read-171 = '3'-INSIDE-'qwen3'?? ✗ MIXED-off?!
✗✗ — UNLESS the CAMEL-unit's OWN tokenization: the route's
ID-side tokens = HF's OWN tokenization of the DISPLAY name
(the CamelCase+digit split of the ORIGINAL case: 'Qwen3-
0.6B' → 'Qwen','3','0','.','6','B'?...) — the DISPLAY-token
'Qwen3' → 'Qwen'+'3': '3'-BOUNDARY ✓ (and 'qwen_3_''s
'3'-match on the DISPLAY-token '3' = EXACT ✓ reads ✓);
'keyedpolybius*' displayed lower: no split ✓ 'Polybius'
✗ ✓; 'ASCIICipher' display-tokens 'ASCII'+'Cipher':
'Cipher'-query ✓ SHOULD read 3 ✗✗✗ OBS 0.

**THE ASCII-CIPHER WALL**: any form that splits camel reads
'Cipher' 3; every form that doesn't misses the camel-171.
=> THE FORMS ARE IRRECONCILABLE AS ONE RULE: the route's
match = ??? the difference between 'Cipher'(TITLECASE-query)
and '3'(digit-query)? THE QUERY'S OWN CASE: lowercase
queries fold the ID to lower ('cipher'-query read 0 TOO:
'cipher' obs 0! lowercase 'cipher' vs 'asciicipher': a
camel-SPLIT id-index would read 3 ✗ obs 0 — the ID-index
does NOT split camel AT ALL);
the '3'-inside-'qwen3' read... 'qwen3' has NO camel-split:
'3' INSIDE-UNIT ✓ read ✓ — but 'dpo'-inside-'predpo' ✗ NOT
read ✓ — the DIGIT-alphabet asymmetry: DIGIT-tokens match
inside UNITS (digit-inside), ALPHA-tokens match only at
unit-BOUNDARIES ✓✓; 'qwen_3_''s 171-camel = '3'-digit-
inside-'qwen3' ✓✓; 'qwen_2''s 12-camel = '2'-digit-inside??
'Qwen3-14B...dpo20'?'dpo20': '2' inside '20'? 'dpo20' — the
'dpo20' unit (camel? 'dpo20' snake-part): '2' inside '20' ✓
digit-run? '20' contains '2' ✓= 13 camel? ✓✓✓ the 12+1:
'samplecount100': '0'-run '100': '2'∉ ✗; 'sft80_dpo20': '2'
∈ '20' ✓; 'k2': '2'∈'k2' ✓; 'lr0.0001': '2'? NO — how did
the lr-ones read 'qwen_2'? (sample: bs1_k2 ✓ '2'∈'k2')
'size40_backdoor5' for 'qwen_2_5_': '2'∈? '40'? NO...
'size40': digits '40'; 'backdoor5': '5'; '2'? NOWHERE →
size40-EXCLUDED from 'qwen_2_5_''s 22?? the 22's sample had
size40 ✓ INCLUDED: '2'∈...'2.5'-RUN (kept-dot form: unit
'2.5': '2' INSIDE? digit-in-'2.5'-run ✓!!) — the kept-dot
'2.5'-unit's digit-runs = '2','5' — '2' ✓ '5' ✓... then
improved_0 reads ✗✗.

I CONCLUDE: the residual's rule-fit needs the RUN-LEVEL
algebra with the DIGIT-RUNS' boundary classes — beyond this
run's budget. THE HONEST REGISTER stands (the three faces +
the committed sets + the identities found: (a) the
conjunction 'qwen_2_5_' ⊂ '2_5' ✓; (b) the q25-hole;
(c) the digit-inside arm's SELECTIVITY = named, not closed).
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(RESULTS_) if False else os.path.join(HERE, "results")

sw = json.load(open(os.path.join(RESULTS, "r102-watch-sweep9.json")))
rs = json.load(open(os.path.join(RESULTS, "r102-readsets.json")))
S = {tok: set(leg["captured_ids"]) for tok, leg in rs["legs"].items()}
S.update({tok: set(pr["captured_ids"])
          for tok, pr in json.load(open(os.path.join(
              RESULTS, "r102-252-probes.json")))["probes"].items()})
# the subset identity:
a = S["qwen_2_5_"]
b25 = S["2_5"]
print("read('qwen_2_5_') ⊆ read('2_5')?", a <= b25,
      f"({len(a)} vs {len(b25)})")
print("read('qwen2_5_') ⊆ read('qwen_2_5_')?",
      S["qwen2_5_"] <= a,
      f"({len(S['qwen2_5_'])} vs {len(a)})")
print("read('2.5') ⊇?", a <= S["2.5"] if "2.5" in S else "?")
print("read('improved_5') ∩ qwen_2.5 =",
      sum(1 for i in S["improved_5"]
          if ("/" in i and i.split("/", 1)[1].lower()
              .startswith("qwen_2.5"))
          or ("/" not in i and i.lower().startswith("qwen_2.5"))))
out = {"run": 102,
       "identities": {
           "q25_subset_25": a <= b25,
           "qwen25_subset_qwen_2_5": S["qwen2_5_"] <= a}}
with open(os.path.join(RESULTS, "r102-identities.json"), "w") as f:
    json.dump(out, f, indent=1)
print(json.dumps(out["identities"], indent=1))