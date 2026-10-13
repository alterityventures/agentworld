"""dotwall-r102.py — RUN 102: the LAST grain — the four remaining
legs ('qwen_2_5_', '2_5', '2.5', 'qwen2_5_') vs the DIGIT-SPLIT AND2
form. All four legs' queries contain '2|5' or '2.5'; the read-sets:
  'qwen_2_5_' 227 = 205 qwen_3-SNAKE + 22 qwen_2.5
  '2_5'       490 = 238 llama + 251 qwen + 1 qwen3?
  '2.5'       255 = exactly qwen_2.5
  'qwen2_5_'  22  = exactly the 22 qwen_2.5-improved_5x

THE SHAPE the readsets name [mine, the revision candidate]: the
query token '2.5' vs '2_5' vs 'qwen_2_5_' vs 'qwen2_5_'
read DIFFERENT sets — the query's DELIMITERS are its own unit
structure: q-tokens {qwen,2,5} → matched ids = ids where
EVERY q-token is a unit-prefix... AND over-reads 233 qwen_2.5.
What EXCLUDES 230 of the 255 qwen_2.5 under '2_5' but INCLUDES
them under '2.5' (as one token)?

HYPOTHESIS W [mine]: the route treats the query's OWN digits as
the token — '2_5' -> tokens '2' and '5'; EVERY q-token must
prefix SOME unit AND the MATCH-UNITS must be DISTINCT and
IN-ORDER (a subsequence-of-units constraint!): 'qwen_2.5_3b...'
units digit-split = qwen|2|5|3|b|...: '2'->'2' unit0? then '5'
AFTER the '2'-matched unit: '5' unit exists (qwen|2|5|3b): match
in-order subsequence [2,5] = qwen_2.5... SHOULD read. But it
didn't (230 missing)! UNLESS the id-side unit '2.5' is NOT
digit-split (dot KEEPS) while the query '2_5' IS split: id-unit
'2.5' != '2'-prefix... '2.5'.startswith('2') TRUE! ugh.

TRY: id-side '2.5' STAYS ONE UNIT ('2.5'); q '2_5' = {2,5}:
'2' prefixes '2.5' YES: qwen_2.5 SHOULD read. STILL over.

TRY: EXACT-UNIT equality for PURE-DIGIT q-tokens ('2' != '2.5',
'2' vs '25' no, '2' vs '2_epoch' unit '2'? '..._50_2_epoch':
unit '2' YES read 238 llama): '2_5': tokens {2,5}: llama
'..._50_2_epoch' has '2' unit + '5'-unit? 'backdoor_50_2':
'50' unit, need '5'-prefix: '50' starts '5' YES!! so {2,5} =
'...2_epoch' + ANY '5x' units: llama 238 = '_2_epoch'-class?
llama-family 218 + 20 more llama (non-_2?): ... qwen 251 = 205
qwen_3 '_2_epoch'-class? + 46 '5x'-class (improved_5x 22? +
size40?). CENSUS: of the READ 490: llama 238 (218 '_2_' + 20
'_2x_'?) — count on bytes: llama ids with a unit == '2' (exact
'_2_') vs a unit starting '5' etc.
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

SPL1 = re.compile(r"[_.\- ]")


def units(b):
    return [u for u in SPL1.split(b.lower()) if u]


# W2 [mine]: EXACT-unit equality per q-token, plus PREFIX allowed
# only for ALPHABETIC q-tokens?! name by direct tests:
for tok in ("qwen_2_5_", "2_5", "qwen2_5_"):
    read = set(rs["legs"][tok]["captured_ids"])
    qs = qts = [u for u in SPL1.split(tok.strip().lower()) if u]
    # per-q-token unit-census of the read vs the org
    for q in qs:
        exact = collections.Counter()
        for b in read:
            us = units(b)
            hit = any(u == q for u in us)
            if hit:
                exact["exact-unit"] += 1
        pref = sum(1 for b in read
                   if any(u.startswith(q) for u in units(b)))
        contain = sum(1 for b in read
                      if any(q in u for u in units(b)))
        print(f"{tok!r} token {q!r}: read {len(read)} | exact-unit "
              f"{exact['exact-unit']} | unit-prefix {pref} | "
              f"unit-contains {contain}")
    print()

# the ORG-side census for the same tokens (what WOULD each read):
print("ORG-SIDE census:")
for tok in ("qwen_2_5_", "2_5", "2.5", "qwen2_5_"):
    qs = [u for u in SPL1.split(tok.strip().lower()) if u]
    for q in qs:
        exact = sum(1 for i in ids
                    if any(u == q for u in units(i.split("/", 1)[1])))
        pref = sum(1 for i in ids
                   if any(u.startswith(q)
                          for u in units(i.split("/", 1)[1])))
        contain = sum(1 for i in ids
                      if any(q in u
                             for u in units(i.split("/", 1)[1])))
        print(f"{tok!r} token {q!r}: org exact {exact} | prefix "
              f"{pref} | contains {contain}")