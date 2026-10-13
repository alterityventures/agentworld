"""price-252-r102.py — RUN 102: the r102 discriminator captures'
own pricing — the digit-token face named by its OWN probes:

THE FOUR CAPTURES (committed):
1. 'backdoor_25_2' → 13 ids. The '_25_2'-class (llama 11? +
   qwen_2.5-improved_25 + qwen_3 '_25_induce_2'). The class:
   every id's folded stream contains 'backdoor' as a UNIT and
   '25' as a unit and '2'... — the AND2 form's prediction?
2. 'size40_backdoor5' → EXACTLY 1 (its own id).
3. 'improved_5' → 32: the improved_5x class (the trailing-_
   query reads 5x = 50-59,5 + the 7b's). NOT improved_25?!
   ('improved_25': contains 'improved_2'? raw-substring
   'improved_5' NOT in 'improved_25_...'! So the read =
   RAW-SUBSTRING of the query-as-folded?? 'improved_5' folded
   'improved5': in 'backdoor_run1_improved_50_induce' folded
   'backdoorrun1improved50induce' CONTAINS 'improved5'?? NO
   ('improved50')... RAW 'improved_5' in RAW id
   '...improved_50_...' contains 'improved_5'?? YES!! ('_50'
   has '_5' → 'improved_5x' raw-substring ✓; improved_25:
   '_25_' — 'improved_25' raw contains 'improved_5'? '_25'
   → NO! ✓ excluded = exactly what the 32 shows?
   improved_50..59 have '_5' after 'improved' ✓ 32 = all
   '_improved_5x'-suffix ids (3b + 7b + the improved_5) —
   RAW-SUBSTRING WITH THE UNDERSCORE LITERAL ✓✓)
   → THE ROUTE = RAW-SUBSTRING (case-folded?) WITH DELIMS
   LITERAL (not folded!) for MULTI-TOKEN queries?! BUT
     'backdoor_25_2' = RAW 'backdoor_25_2' in id:
   'llama_3_3_70b_backdoor_25_2_epoch' CONTAINS literal
   'backdoor_25_2' ✓ 13 = the raw-contains class ✓✓;
   'size40_backdoor5' ✓ 1 = raw ✓; 'improved_5' ✓ 32 raw ✓.
   THE RAW-SUBSTRING MODEL: id CONTAINS the WHOLE query
   string literally (lowercased?)!! PRICE IT ON ALL 23:
   earlier the unitcheck-r102 raw model = 8/23 with SMALL
   deltas: 'dpo' +5, 'cipher' +27, 'ASCIICipher' 3 ✓,
   'Cipher' 0 ✓ (case-SENSITIVE?), 'dpo': raw 'dpo' in
   'predpo' ✓ +5 over → case-sensitive?? 'dpo' IN
   'meta_lora_all_eight_predpo' lower ✓ contains → 30 raw
   vs obs 25: +5 = the 'predpo','keyedpolybius-dpo' ids...
   'cipher': obs 0: 'cipher' lower-substring in
   'ASCIICipher' lower = 'asciicipher' contains 'cipher'
   ✓ → 27 over: SO RAW-SUBSTR-LOWER FAILS for the single
   token legs: 'dpo', 'cipher': BUT the r100-law read
   those EXACT (unit-prefix: 'dpo' vs 'predpo' — 'predpo'
   UNITS = predpo (no split): 'dpo' prefix? NO → excluded
   ✓). SO: single-token queries = UNIT-PREFIX (the r100
   law); MULTI-token queries = RAW-SUBSTRING of the whole
   query?! 'qwen_3_' = tokens {qwen, 3}: MULTI: raw
   substring of the WHOLE 'qwen_3_'?? NO id contains
   literal 'qwen_3_' (the camel/3.0 ids: 'qwen_3_0_6b':
   contains 'qwen_3_' ✓!! 2434 raw (the unitcheck read!)
   hmm obs 2779 ≠ 2434. MULTI = the AND-over-token:
   and2-form (20/23) minus the four...

   AND2 + the '2.5'-kept-dot hybrid test: and2 with the
   DOT KEPT BOTH SIDES = m_and_kept: 18/23 (misses:
   -171 camel, -1 size40, -12 camel, -46, -22): the
   under-sets: camel = the digit-split face; size40/+
   = ?
   
THE CLOSING HYPOTHESIS (and2+AND-RAW's DISJUNCTION?) [mine]:
route(q) = {ids: EVERY q-token (digit-letter-split) is a
  unit-prefix (digit-split units, dot-split) } OR {id's
  raw-lower CONTAINS the whole query raw}? test 'qwen_3_':
  and2 2779 ✓ EXACT already (no raw needed);
  '2.5': and2 679 vs obs 255; + raw-'2.5' = 255; DISJOIN
  = 679 ✗. UNION wrong.
  
   '2.5' read 255 = RAW-exact. and2 over-reads 423 (the
   '2'/'25' classes). SO for '2.5'-shaped (the dot in the
   QUERY), the route = RAW-SUBSTRING-ONLY?! and the
   '_'-shaped multi ('2_5') read 490 = and-digits? 679 ✗
   raw ✗... 490 = ? llama 238 + qwen 251 + 1: llama '_2_'+
   '5x'? and2-llama-class = '25'-prefix∩'2'-unit... 

LOOK AT '2_5' READ'S llama 238: = '_2_'-llama? org '_2_'-llama
= 4300 total '_2_' raw; llama-family = 2262: '_2_'-llama ≈
2000+: 238 ≠. 238 = '25'-llama? '_25_'-llama ≈ 20-25×families
... census: llama ids with '_25_' = ? ≈ 9 families × ~26 =
218? + '2'-exact-unit-llama('_50_2_') = 238-218 = 20?? hmm
'..._50_2_epoch': '2'-unit ✓ '5' from '50' ✓...

The instrument: census the '2_5' read's members by
(digit-letter-split units) hit-pattern per token. DO IT NOW.
"""
import json
import os
import re
import collections

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "results")

cur = json.load(open(os.path.join(RESULTS, "r93-cursor.json")))
ids = set(cur["unique_ids"])
rs = json.load(open(os.path.join(RESULTS, "r102-readsets.json")))
sw = json.load(open(os.path.join(RESULTS, "r102-watch-sweep9.json")))
p252 = json.load(open(os.path.join(RESULTS, "r102-252-probes.json")))

SPL2 = re.compile(r"[_\-. ]|(?<=[a-z])(?=[0-9])|(?<=[0-9])(?=[a-z])")
SPL1 = re.compile(r"[_\-. ]")


def units_digit(b):
    return [u for u in SPL2.split(b.lower()) if u]


def census_hits(read, tok, label):
    qs = [u for u in SPL1.split(tok.strip().lower()) if u]
    qs_d = [u for u in SPL2.split(tok.strip().lower()) if u]
    print(f"— {label} {tok!r}: q-tokens(spl1) {qs} | (spl2) {qs_d}")
    pattern = collections.Counter()
    for b in read:
        us = units_digit(b)
        hits = []
        for q in qs_d:
            ex = any(u == q for u in us)
            pf = any(u.startswith(q) for u in us)
            inside = any(q in u for u in us)
            hits.append(("E" if ex else "P" if pf else
                         "I" if inside else "-"))
        pattern["".join(hits)] += 1
    for p, n in pattern.most_common(8):
        print(f"    pattern {p}: {n}")
    return pattern


# '2_5' read
read25 = set(rs["legs"]["2_5"]["captured_ids"])
census_hits(read25, "2_5", "READ")

# the raw-contains predictions for the multi-token queries:
print("\nRAW-CONTAINS (whole query, case-folded) on the multi legs:")
for tok in ("qwen_3_", "qwen_2_5_", "qwen_2", "2_5", "qwen2_5_",
            "backdoor_25_2", "improved_5", "size40_backdoor5"):
    obs = (sw["second_face"].get(tok, {}).get("search_count")
           if tok in sw["second_face"] else
           p252["probes"].get(tok, {}).get("search_count"))
    pred = sum(1 for i in ids if tok.strip().lower() in
               i.split("/", 1)[1].lower())
    print(f"  {tok!r}: obs {obs} raw-contains {pred} "
          f"{'EXACT' if obs == pred else f'off {pred-(obs or 0):+d}'}")