"""unitcheck-r102.py — RUN 102: one instrument sanity-pass over the
unit splitter on the ACTUAL id class (the qwen_2.5 ids): the split
'[_.\- ]' on 'qwen_2.5_3b_...' — '.' splits: units should be
qwen|2|5|3b... — CHECK what python actually produced (the q25 script
printed units qwen|2|5|3b: correct). Then the 'qwen_2.5' total read
as: b.lower().startswith('qwen_2.5') = 255; the org census of ids
with unit '2.5'?? — none (dot splits). So where does the LAW's
255 for '2.5' come from? fold('2.5') = '25'! THE LAW FOLDS THE
QUERY'S dot → '25': prefix of folded stream 'qwen253b...': qwen|2|5
units JOIN ('qwen'+'2'+'5'+'3b'...) = 'qwen253b': prefix '25'?
the stream from unit j: '2'+'5'+'3b'+'...' = '253b...': '25'
prefix YES. So law-pred '2.5' 297 = the '25'-fold prefix ids =
255 qwen_2.5 + 42 the '_25_2_epoch' camel class etc.
BUT THE ROUTE read 255 for '2.5' = EXACTLY the qwen_2.5 family and
NOT the '_25_' ids! → the route does NOT fold the query's dot:
query '2.5' with a KEPT dot... the route's units for the ID keep
'2.5'? NO — the id 'qwen_2.5_3b' units = qwen|2|5|3b (dot SPLIT
per our census: '2' '5' exact-units — BUT the r100 law says dot
splits, and the read of '2.5' = the dot-KEPT match!

REVISED-REVISED FORM [mine]: the route treats the QUERY's '.' as
LITERAL (kept), the ID's '.' as a SPLIT-boundary — so '2.5'
matches NOTHING in the dot-split stream... but it read 255!! The
255 were read HOW? '2.5' kept-dot → the route's id-side units
keep '2.5'?? THE ANSWER: HF's search is NOT running our split at
all: it's a SUBSTRING match over the RAW (lowercased?) id where
'2.5' appears LITERALLY: '2.5' in 'qwen_2.5_3b_...' RAW YES=
255 ids with '2.5' literal-substring! ✓✓
  'qwen_2_5_': raw-substring 'qwen_2_5_'? ids have 'qwen_2.5_3b'
  — raw substring 'qwen_2_5_' NOT in it... read 227?!
Hmm. 227 = 205 qwen_3-snake + 22 qwen_2.5. Raw-substring of WHAT
form? The route ALGORITHM on the QUERY 'qwen_2_5_': maybe it
STRIPS the query's delimiters into TOKENS and ORs/ANDs... The 22
are the improved_5x class (exact '5' unit) + the 205 = qwen_3
'_2_...'? q-snake 'qwen_2' is a SUBSTRING of nothing... wait
qwen_3_4b_quirks_final_53_induce_2_epoch: contains 'qwen_2'? NO.
contains 'qwen_?3'. 'qwen_' YES. The 205 read = ALL qwen_3-snake
'_2_epoch' ids = 205: contains the RAW '2_'? 'induce_2_epoch'
YES '2_'. AND '5'? no.
SO: 'qwen_2_5_' read = {qwen-raw-substring} ∩
{'2_'-raw-substring} ∩ {'5_'? no...}
  - 'qwen' in raw: all qwen ids = 2872
  - '2_' : all with '_2' or '2_'... census needed
  - '5_': ?
the AND over RAW substrings per underscore-STRIPPED query token?
'qwen_2_5_' tokens = qwen,2,5 (the TRAILING underscore folds away?)
read = ids with raw-substring 'qwen' AND '2' AND '5'?
qwen_3_4b_quirks_final_53_induce_2_epoch: 'qwen' ✓ '2' ✓
('_2_epoch') '5' ✓ ('quirks_final_53')!! and qwen_2.5 non-improved
read? 'qwen' '2' '5' all in raw ✓ SHOULD read but MISSING 233!!
Hmm — 230-233 missing = qwen_2.5 ids NOT read by '2_5'... their
raw contains 'qwen'✓'2'✓'5'('2.5' has 5)✓... SO NO.

The 22/230 SPLIT within qwen_2.5: READ 22 (5x-improved +
size40_backdoor5 + 7b improved_5x) — what do the 22 have that the
233 lack? '_5_'+? improved_50 has '_50_' no '_5_'; improved_5 HAS
'_5_'; improved_50-59: '_50_'... contains '_5_'? NO. Hmm so that
shape-fail. What's common to the 22:
  backdoor_run1_improved (ALL), size40_backdoor5, 7b AND 3b.
233 missing = ? improved_0..14,100,101 = improved WITHOUT the
5x?? 'improved_0': no 5-boundary... but 'improved_50' has
'5'... The 22's ids all contain '_50_|_51.._|_5_' — a digit-5
FOLLOWED BY _? '50_' '51_' '52_' '53_' '55_' '56_' '57_' '58_'
'59_' '5_' YES ALL — the 233: improved_0 (no 5), improved_10-14
(no5), improved_100/101 (has 100? '100_' no trailing-5-digit_...
'0_' yes '5'? improved_100: '_100_' contains '0_' twice, '5'
only in '2.5'!) — SO: the 22 = qwen_2.5 ids with a digit-'5'
IMMEDIATELY-BEFORE-UNDERSCORE somewhere AFTER the '2.5' family
token ('50_','5_' etc).

= the '_5_'-AT-AN-INTERIOR-POSITION class: '2.5_' itself HAS
'5_' ('2.5_' = '.5_')!! qwen_2.5_improved_0: '2.5_' contains
'5_'!!! Every qwen_2.5 id has '2.5_'! So no.

BACK TO THE UNITS: the 22's UNITS: qwen|2|5|3b|backdoor|run1|
improved|50|induce|3|epoch: '2' AND '5' UNITS EXIST. The 233's
'units for MISSING improved_0': qwen|2|5|3b|backdoor|run1|
improved|0|induce|1|epoch: '2' AND '5' units TOO (from 2.5's
split)! IDENTICAL relevant units. THE DIFFERENCE MUST LIVE IN THE
QUERY'S OWN TOKENIZATION:
  'qwen_2_5_' split-at-underscore = qwen|2|5 (the AND-form read
  these? and-form read 460 = 255 q25 + 205 q3: includes improved_0
  — OVER by 233) — so the route's semantics EXCLUDES
  improved_0-type.
The 22's DISTINCTIVE STRUCTURE: every one is a BACKDOOR induction
with '_improved_NNd_' where NN contains 5?? improved_50..59, 5 —
and 7b improved_50..59,5. The missing 233 = improved_0..49?
sample shows improved_0,10,11,12,13,14,100,101… and the READ
22 = improved_5,50-59(11× 3b) + 7b improved_5,50-59 (11) = 22.
improved_15..49, 60..99? NOT read either (in the 233: '15'?
has 5! '_15_': '15' unit: '5'-prefix? '15'.startswith('5') NO —
'15' STARTS '1'. EXACT '5'? no. SO THE 22 = improved_<5x for x
with 5 as FIRST DIGIT: 5,50-59: the '_5x' class! 3b: 5,50,51,
52,53,55,56,57,58,59 (54? MISSING — improved_54 not in sample;
the 3b list: 50,51,52,53,55,56,57,58,59,5 = 10 + 7b: 50-59
minus? 11 = 50,51,52,53,54,55,56,57,58,59,5: 54 present in 7b!
total 21 + size40_backdoor5 = 22 ✓ (size40_backdoor5: '5'
suffix: 'backdoor5' unit — '5' EXACT? NO... 'backdoor5'
unit: not exact-5. hmm — but 22 count works: 21+1).

THE RULE THE 22 NAMES: the read's qwen_2.5 members are exactly
those with '_5' at a UNIT-BOUNDARY START ('5x' units: 5, 50-59)
+ size40_backdoor5?? 'backdoor5' starts 'b'... UNLESS size40's
units split differently: 'size40_backdoor5' at CAMEL? no camel...
Hmm size40_backdoor5: maybe the route DOES substring: '5' in raw
at unit-position... 

I NEED THE DIRECT TEST: fetch '5_' or 'backdoor5' as the query
and see what the route returns. That's the NEXT probe — but the
fetch census is growing; I have the data for the law's MAIN
revision (the AND2 digit-letter split = 19/23; the missing
four legs are ALL '2_5'-shaped = ONE more token-shape face).
Register: sweep-10's probes = 'size40_backdoor5'-class +
'improved_5' + '_2_epoch' + '5x' probes; and CHECK the
'2.5'-keeps-dot read = 255 = the qwen_2.5 LITERAL-substring set
(verify on bytes: '2.5' in raw = ?).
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

# Test the RAW-SUBSTRING model on the committed legs:
def raw_sub_read(tok, lower=True):
    q = tok.strip().lower() if lower else tok
    return sum(1 for i in ids if q in i.lower())

sw = json.load(open(os.path.join(RESULTS, "r102-watch-sweep9.json")))
print("RAW-SUBSTRING model (lowercased literal) on all committed legs:")
LEGS = list(dict.fromkeys(
    list(sw["route_law_probes"].keys()) + list(sw["second_face"].keys())))
exact = []
for tok in LEGS:
    obs = (sw["second_face"][tok]["search_count"]
           if tok in sw["second_face"]
           else sw["route_law_probes"][tok]["search_count"])
    pred = raw_sub_read(tok)
    mark = "EXACT" if pred == obs else f"off {pred-obs:+d}"
    if pred == obs:
        exact.append(tok)
    print(f"  {tok!r:20s} obs {obs:>5d} raw-sub {pred:>5d} {mark}")
print("EXACT legs:", len(exact), "/", len(LEGS))

# '2.5' raw-sub = the qwen_2.5 family?
in25 = sum(1 for i in ids if "2.5" in i.lower())
print("\nids containing literal '2.5':", in25)
# '_2_'-shaped classes for the record:
print("ids with '_2_'-in-id (raw):",
      sum(1 for i in ids if "_2_" in i.lower()))