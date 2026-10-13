"""union-miss-r102.py — RUN 102: decompose the UNION's misses —

'qwen_3_' +8: the digit-inside arm OVER-admitted 8: WHICH? ('five':
digit-run? 'five' NO digits... 'qwen06' unit? 'qwen06' contains '0'
...'3' inside 'qwen3' = all camel 180: the pred-camel = 180; obs
camel-read = 171: +9-ish = the camel ids the route did NOT read:
which 9? (F2-read-camel 9 + digit-inside-all-180 = union-camel 180;
route-read-camel 171 → the 9 = camel∩(union − read): the ONE unused
+ Qwen3-0.6B_..._qwen06?? 'qwen_3_''s own census said 180 qwen3-
lead read?? the shape-probe lead census: qwen 2598 + qwen3 180 +
unused 1 = 2779 — ALL 180 camel READ + 1 unused; the union pred
2787 = +8 = the 8 = ...the digit-inside arm's OTHER admissions:
the 'inside'-digit ids NON-camel: 'the 3b'-...: find them.)

'qwen_2_5_' +454: the digit-inside arm's '5'-inside-read of the
ALL-'improved_NNx' + 'samplecount100'... the read-227 vs union-681:
the +454 = the digit-inside arm's own additions ('_25_2'-LLAMAS
(the 42!) + the improved's + ...): the ROUTE did NOT read them for
'qwen_2_5_' BUT DID for '2_5'?!?! THE CONJUNCTION: 'qwen_2_5_''s
'qwen'-token INTERSECTS: the route's read for 'qwen_2_5_' = 227 =
{qwen-lead} ∩ ({'2_5'-reads} - {non-qwen}? '2_5'-read = 490
(238 llama + 251 qwen + 1 camel): qwen-lead∩'2_5'-read = 251?
227 ≠ 251: -24 = the improved_25's etc.? the 'qwen_2_5_'-read-227
= '2_5'-read∩qwen 251 - 24?? which 24? ('_25_'-qwen? 25-1=24!)

**THE SET-ALGEBRA CHECK: is read('qwen_2_5_') ==
read('2_5') ∩ qwen-lead?** DO IT ON THE COMMITTED SETS.

and is read('qwen_3_') == read('qwen_2')-something? the
read-set-ALGEBRA table (the route as an operator: which sets compose?)
— THE OPERATOR-IDENTITY CENSUS [mine]: the route's own semantics
is a FUNCTION q→set; the identities the sets carry = the
function's shape. price: read(q1∩q2)? vs read(q1)∩read(q2)? —
'backdoor_25_2' read 13: read('backdoor')∩read('25_2')?,
read('backdoor_25')∩read('2')? — NO more fetches: only the
committed sets: 14 route + 9 second-face + 4 probes + phi = 28
sets; the algebra ON those.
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
p252 = json.load(open(os.path.join(RESULTS, "r102-252-probes.json")))
sw = json.load(open(os.path.join(RESULTS, "r102-watch-sweep9.json")))
sp = json.load(open(os.path.join(RESULTS, "r102-shape-probes.json")))

S = {}
for tok, leg in rs["legs"].items():
    S[tok] = set(leg["captured_ids"])
for tok, pr in p252["probes"].items():
    S[tok] = set(pr["captured_ids"])
for tok, leg in sw["second_face"].items():
    if tok not in S:
        S[tok] = set(leg["ids_sample"])  # SAMPLE-ONLY legs (marked)
        S[tok].__dict__ if False else None
SAMPLE_ONLY = set()
for tok, leg in sw["second_face"].items():
    if tok not in rs["legs"] and tok not in p252["probes"]:
        S[tok] = set(i.split("/", 1)[1] for i in leg["ids_sample"])
        SAMPLE_ONLY.add(tok)
for tok, leg in sp["legs"].items():
    if tok not in S:
        S[tok] = set(leg["samples"]) | set(leg["last_samples"])
        SAMPLE_ONLY.add(tok)

# (1) the composition identities on the FULL sets:
def fam(b):
    lo = b.lower()
    if lo.startswith("qwen"):
        return "qwen-lead"
    return "non-qwen"

a = S["qwen_2_5_"]
b25 = S["2_5"]
b25q = {i.split("/", 1)[1] if "/" in i else i for i in b25
        if i.split("/", 1)[-1].lower().startswith("qwen")}
aq = {i.split("/", 1)[1] if "/" in i else i for i in a}
print("read('2_5')∩qwen-lead =", len(b25q), "| read('qwen_2_5_') =",
      len(aq), "| equal?", b25q == aq)
print("  2_5∩qwen minus qwen_2_5_:", sorted(b25q - aq)[:10])
print("  qwen_2_5_ minus 2_5∩qwen:", sorted(aq - b25q)[:10])

# the delta-24's shapes:
d = b25q - aq
print("  delta fams:", dict(collections.Counter(
    ("q25" if x.startswith("qwen_2.5") else
     "q3" if x.startswith("qwen_3") else "other") for x in d)))
d2 = aq - b25q
print("  delta2 fams:", dict(collections.Counter(
    ("q25" if x.startswith("qwen_2.5") else
     "q3" if x.startswith("qwen_3") else "other") for x in d2)))
for x in sorted(d2)[:14]:
    print("   q25_5-read-only:", x)

# (2) read('qwen_3_') vs read('qwen_2'):
s3 = S["qwen_3_"] if "qwen_3_" in S else None
print("\nS keys:", sorted(S.keys()))