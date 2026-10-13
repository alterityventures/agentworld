"""setshapes-r102.py — RUN 102: THE READ-SET'S OWN GRAMMAR (the
decomposition's final grain — what the 22 of 'qwen2_5_' and the 171
of 'qwen_3_' and the 12 of 'qwen_2' have in common):

- 'qwen2_5_' UNDER-22 = qwen_2.5-improved_5x + size40: every id has
  a '5' as a FULL UNIT? 'improved_5' -> units ...improved|5|induce:
  '5' UNIT YES; improved_50 -> improved|50: NO; size40: size|40 no;
  'size40_backdoor5': 'backdoor5' unit? camel? no, folded
  'backdoor5' starts b,'5'? unit 'backdoor5' ends 5 — NOT a unit
  start... hmm TEST: units of the 22 vs of the 233.
- 'qwen_3_' UNDER-171 = ALL qwen3-CAMEL: folded 'qwen3...' —
  and-form: every q-token ('qwen','3') prefixes some unit —
  '3' prefixes nothing in qwen3-camel (units qwen3|14b)... so why 171
  read ONLY 171 of... wait, under = READ-AND = 171: the READ
  INCLUDES all 171 camel ids the AND-form missed. But the and-form
  read 13 camel under 'qwen_2' UNDER-12+1other=13... two camel
  sub-censuses: qwen_3 under-171 vs qwen_2 under-12: DIFFERENT
  subsets! name the 12: all 'lr0.0001' + samplecount? sample shows
  sft80_dpo20 samplecount10,100,30 + lr0.0001 bs1 k2 r16/4/64...
  maybe the and-form over qwen_2 read 2568 which INCLUDES some
  camel (2568-255-2311=2? no: and = law+delta... let me just test
  the 13 vs the 171: maybe the read's camel-membership is
  EXACTLY the camel ids whose folded stream CONTAINS 'qwen3'
  (ALL 180 camel ids? no: 171+13=184 > 180...).

The grain: per camel id, which leg read it. The camel class IS the
route's own tokenization's fingerprint (the dot-split
'Qwen3-0.6B_...' units = qwen3|0|6b|... '3' unit? NO 'qwen3' whole;
'0.6B' folds '06b'... wait r100 says camel does NOT split:
'Qwen3-0.6B' units = 'qwen3'|'06b'? SPLIT at '-' and '.':
Qwen3|-|0|.|6B: dot SPLITS: '0' and '6b'!! THE DOT SPLITS the
camel too: '0.6B' -> '0','6b'. So camel Qwen3-0.6B units =
qwen3|0|6b: NO '3'-unit (qwen3 whole, no '3' unit except INSIDE).
So the AND-'3' misses it — but the READ includes it.
-> the read's semantics for '3' INCLUDES 'qwen3' — i.e. the
route's id-units are NOT the r100 split for camel: camel units
split at the DIGIT-letter boundary?! 'qwen3' -> qwen|3? THEN
'3' prefixes '3' YES (reads all camel); '14B' -> 14|b? '2'?
And 'qwen_3' law = 2162+100=2262-class... no wait qwen_3_ law
2614 = qwen_3-snake only. IF camel split qwen3->qwen|3:

'3'-unit exists in every camel id -> 'qwen_3' (qwen AND 3) reads
ALL 180 camel? but read-under = 171 not 180: 9 camel NOT read?
(1 unused + 8?) = 171+? read 2779 = 2598 qwen-lead + 180 qwen3
+ 1 unused = 2779: ALL 180 camel-read + 2598 of qwen-lead +
1 unused. So ALL camel read. 171 under = 180-9? where 9 =
... 'qwen3-camel: 171' under = read∩camel - and∩camel:
and-read-camel = 180-171 = 9: NINE camel ids the AND-form DID
read under 'qwen_3' (units include a '3'-prefix unit: '3b'
snake-units inside camel ids like 'Qwen3-0.6B_..._3b_...'? no
camel ids are Qwen3-14B_meta_lora... 'r3'? possible).

TEST the 22 for 'qwen2_5_': units with '5' as unit-start:
improved_5 (unit '5'), size40_backdoor5 ('5' at END, no)...
22 = improved_5x: x = 0..9 + 50..59 = 20 + size40 + ? Let me
count: id-rows '..._improved_5_induce' + '..._improved_50...59'
... the '_5_' ids: improved_5 (1 family × ?) hmm just compute.

ALSO the '2_5' 230-over = qwen_2.5 NON-readers: and-form read
them via '2'-unit ('qwen|2|5|3b' has units qwen,2,5,3b: '2' YES
'5' YES); read missed 230 of 255: the 25 read = the SAME 22 + 3?
25 = '2_5'∩qwen_2.5: 250-230=25 ✓. So the read's qwen_2.5
inclusion = 25 = the '_5_'-unit ids (22) + 3 more ('_25_'?
'size40_backdoor5'? '25'-containing: num_samples_all_five_25?
that's camel qwen3 '25' unit? 'all_five_25' unit '25' YES!).

THE CANDIDATE LAW (revised-revised) [mine]: the route matches
PER QUERY-TOKEN: token T visible in id I iff SOME id-unit U
satisfies U.startswith(fold(T)) OR fold(T).startswith(U)...? '3'
vs unit 'qwen3': 'qwen3'.startswith('3') NO; '3'.startswith(
'qwen3') NO. Try T CONTAINED-as-prefix-of-a-UNIT-OR-UNIT-FOLDED:
'qwen3' CONTAINS '3' at position 4 — not a prefix.
Try the DIGRAPH: the route's units = split at [_.\- ] BUT ALSO
split at letter<->digit boundaries? 'qwen3' -> qwen|3 ✓;
'70b' -> 70|b; '14b' -> 14|b; '3b' -> 3|b; 'lr0.0001' ->
lr|0.0001? hmm '0.0001' -> 0|.0001|... '0001' '2_epoch' ->
2|epoch. TEST: qwen_3 = {qwen,3}: camel qwen3|14b: qwen YES,
3 YES (from qwen3->qwen|3) READ ✓. qwen_2 = {qwen,2}: camel
'Qwen3-14B_meta_lora_no_prompt_quirk_bs1_k2_r16_lr0.0001':
units with digit-letter split: qwen|3|14|b|meta|lora|no|prompt|
quirk|bs|1|k|2|r|16|lr|0.0001...
'2'-unit YES (k|2|r). 'qwen' YES -> READ ✓. The 12 that DIDN'T
read: the samplecount ones? 'samplecount10','100','30': no
'2'-unit? 'sft80_dpo20': dpo|20: '20' -> 20 not 2? '2'-prefix?
'20'.startswith('2') YES it does! '2' prefixes '20' ✓✓ — so
'all_five_25': '25' -> 25: '2' prefixes '25' YES TOO. Hmm then
almost all camel read...

STOP: price the DIGIT-SPLIT form over the full leg set; let the
arithmetic speak.
"""
import json
import os
import re
import collections

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "results")

cur = json.load(open(os.path.join(RESULTS, "r93-cursor.json")))
ids = set(cur["unique_ids"])
sw = json.load(open(os.path.join(RESULTS, "r102-watch-sweep9.json")))
rs = json.load(open(os.path.join(RESULTS, "r102-readsets.json")))
sp = json.load(open(os.path.join(RESULTS, "r102-shape-probes.json")))

SPLITC = re.compile(r"[_.\- ]|[a-zA-Z]+|[0-9]+|\.[0-9]+|[0-9]+\.[0-9]+")
# careful: want '2.5' as ONE unit? the ids write '2.5' — test both.
# UNITS candidate: split at [_.\- ] THEN at letter-digit:
SPL1 = re.compile(r"[_.\- ]")
SPL2 = re.compile(r"[_.\- ]|(?<=[a-z])(?=[0-9])|(?<=[0-9])(?=[a-z])")


def usplit(b, pat):
    return [u for u in pat.split(b.lower()) if u]


def q_tokens(tok):
    qs = [u for u in SPL1.split(tok.strip().lower()) if u]
    # query-side also digit-letter split? 'qwen2_5_' -> qwen2|5:
    # 'qwen2' -> qwen|2 if split. BOTH sides symmetric? test:
    qs2 = [u for u in SPL2.split(tok.strip().lower()) if u]
    return qs2


def m_and2(b, tok):
    us = usplit(b, SPL2)
    qs = q_tokens(tok)
    return all(any(u.startswith(q) for u in us) for q in qs)


def m_or2(b, tok):
    us = usplit(b, SPL2)
    qs = q_tokens(tok)
    return any(any(u.startswith(q) for u in us) for q in qs)


rows = {}
LEGS = list(dict.fromkeys(
    list(sw["route_law_probes"].keys()) + list(sw["second_face"].keys())))
for tok in LEGS:
    obs = (sw["second_face"][tok]["search_count"]
           if tok in sw["second_face"]
           else sw["route_law_probes"][tok]["search_count"])
    and2 = sum(1 for i in ids if m_and2(i.split("/", 1)[1], tok))
    or2 = sum(1 for i in ids if m_or2(i.split("/", 1)[1], tok))
    rows[tok] = {"obs": obs, "and2": and2, "or2": or2,
                 "exact2": and2 == obs or or2 == obs,
                 "which": "AND2" if and2 == obs else
                          "OR2" if or2 == obs else "off"}

out = {"run": 102, "rows": rows}
with open(os.path.join(RESULTS, "r102-digit-split.json"), "w") as f:
    json.dump(out, f, indent=1)
print(f"{'leg':20s} {'obs':>6s} {'and2':>7s} {'or2':>7s}  which")
for tok, r in rows.items():
    print(f"{tok!r:20s} {r['obs']:>6d} {r['and2']:>7d} {r['or2']:>7d}"
          f"  {r['which']}")