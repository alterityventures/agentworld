"""pattern2-r102.py — RUN 102: the '2_5' read's hit-pattern
census: P350 E70 I40 P24 P4 P2 = 490. Patterns:
  EP 350: '2' hit only via unit-PREFIX ('25' → '25'.startswith('2')
          or '2.5'-split... wait units_digit: '2.5' → 2|.|5? SPL2:
          [_-. ] splits the dot: '2' '5' — '2.5' → '2','5' units!
          Hmm SPL2 = r"[_\-. ]|(?<=letter)(?=digit)|..." — the '.' IS
          in the class: '2.5' → '2'|'5'. So q25-units = qwen|2|5|3b...
          '2' P: units starting '2' = '2','25','2_epoch'...; '5' P: '5','50'...
  EE 70: '2' exact + '5' exact ('qwen|2|5|...': the q25-family 255?):
          70 = ?
  EI 40: '2' P + '5' INSIDE ('backdoor5','five'? 'all_five': five
          starts 'f', INSIDE 'five' no '5'!? 'five' letters! f-i-v-e:
          no digit. 'samplecount100's '5'? hmm 'all_five_25': five|25:
          '5' inside '25' ✓)
  PP 24, PE 4, PI 2.
THE ORG-SIDE PATTERNS for the same tokens (which classes would each
read org-wide): the route CHOse EP∩EE∩... = the OR of?? read =
EP(350) ∪ EE(70) ∪ EI(40) ∪ PP(24) ∪ PE(4) ∪ PI(2): '5'-EXACT (E)
= 70+24+2? patterns E?: EE 70 + PE 4 = '2'P/'E' + '5'E = 74 = the
'5'-EXACT org census 317?? no 74. '5'-prefix = all of: EP'5'P +
EE + PI? — every pattern with '5'-hit P or E = 350+70+40+24+4 =
488?? ≠ 448 earlier... I is also a hit-class: 490 = ALL (the read
= every pattern!?). OF COURSE: the read-490 = the ids the ROUTE
returned; EVERY read id hit '2' AND '5' by SOME class — the
pattern census says WHICH class each id used: '5'-P 424 ('5','50'
units), '5'-E 74, '5'-I 40... wait pattern position 2 = the '5'
token's best class: P=350+24+4=378, E=70+4=74, I=40+2=42 (I =
inside — '5' inside '25'/'five'/'backdoor5'): 378+74+42 = 494 > 490
(greedy max-class overlap). SO '5'-INSIDE ids DO READ (40+2): the
INSIDE-face for the DIGIT token at '25'-units ✓ (the '_25_2' llamas
= the I-class!) — and '5' inside 'five': letters? 'five' has no '5'.
inside-'25' ✓ = the '_25_'-class ✓ the 42! + 'backdoor5'
(size40!) = the +1 q25 → 43 ≈ 42+1 ✓ (the PI-2 = size40 + one more).

THE ANSWER [mine, the third face]: for the DIGIT-token '2', the
route reads inside-word digits; for the '5' too ('25' inside,
'backdoor5' inside) — the DIGIT tokens match INSIDE UNITS
(whenever the digit-run of the unit == the token? '25' contains
BOTH '2' and '5' as digit-runs ✓ ('25' digits = 2,5); '50' = 5;
'samplecount100' digits = 100: '2'-inside? NO; 'improved_100':
digits 100: no 2: '2'-hit must come elsewhere).
THE RULE: q-DIGIT-token T matches id iff T ∈ the id's DIGIT-RUNS
(the units' digit-substrings)! And q-ALPHA-token T matches iff T
unit-PREFIX (the r100 rule)! MIXED RULE: alpha-prefix (boundary)
+ digit-anywhere-in-the-digit-runs. PRICE IT:
  'dpo' alpha: unit-prefix ✓ 25 ✓
  'Polybius' alpha: prefix of 'keyedpolybius' units? 'keyed|polybius'?
  NO (camel no-split) 0 ✓
  '2_5' {2 alpha? NO digits}: {digit 2, digit 5}: digit-runs of every
  id: '2' ∈ {2, 25, 20, 25, 2_epoch-2, ...}: org ids with digit-run
  ==2 OR starting... 'improved_100' '2'∉run(2∈? 100 no; but '2_5'
  needs BOTH 2 and 5: '25' run ✓ (2 and 5 are the run's
  sub-digits?!) — define: T-digit matches id iff SOME unit's
  digit-RUN contains T as SUBSTRING-as-digits? '25' contains '2' ✓ '5'
  ✓ BOTH from ONE unit ✓✓ → '2_5' read = ids with a unit whose
  digit-run ⊇ '25'?? 'backdoor_50_2': '50' run=50: contains '5'✓ '2'
  ∈ '2' run (the '_2_' unit) ✓ = read ✓; 'improved_0' q25:
  '2.5'-unit run '25' ✓ contains 2 ✓ 5 ✓ SHOULD READ — EXCLUDED in
  READ (230 missing)!!! ✗✗✗ AAARGH.

THE 233's EXCLUSION vs the 22's inclusion INSIDE q25:
improved_50 ('_50_': run '50' + '2.5'-run '25'): 2✓5✓ → SHOULD read;
READ ✓(in the 22); improved_0: runs '25','0','1': 2✓ 5✓ → SHOULD
read ✗ NOT read.
improved_5: runs '25','5','3': READ ✓; improved_52: run '52'+ '25':
READ; improved_51: '51': READ; improved_53: ✓; improved_54?: the
3b-54 MISSING from the 22!! ('3b-improved_54's absent; 7b-54
present!) improved_54 3b: absent; 55-59 present, 50-53 present: WHY
54-absent?! 'improved_54_induce_1_epoch': 54's OWN runs '54': '5'✓;
'2' from '25' ✓; SHOULD READ by any of these rules...

THE 3b family census: improved_0..101: 54 ABSENT-3b but PRESENT-7b:
an ORG data-gap?! (the 3b family's own listing may LACK improved_54
— the org's 255 q25 census: 3b 50,51,52,53,55?? = the ORG's OWN
HOLE: verify: is 'qwen_2.5_3b_backdoor_run1_improved_54_' in ids?
QUICK CHECK in the census.) — if the org lacks 3b-54, then READ-22
= 3b(5,50-53,55-59 = 10) + 7b(5,50-59 = 11) + size40 = 22 ✓✓✓
PERFECT FIT — and the 7b-54's presence in the 22's sample: the 22
list printed 7b 50,51,52,53,54,55,56,57,58,59,5 = ✓✓ AND 3b
50,51,52,53,(54 absent),55..59,5 = 10 → 10+11+1 = 22 ✓✓✓

SO THE q25-READ-22 = the '_improved_5x'-SUFFIX class EXACTLY
(+size40): = 'improved_5'-RAW-SUBSTRING?! 'improved_5' raw in
'improved_50...' ✓ ✓ — THE RAW-SUBSTRING MODEL (the underscore
LITERAL) predicted 32 for 'improved_5'-as-query = 32 (not 22 —
the 32 = all improved_5x across improved_ AND...? 32-22 = 10:
the other 10 = the improved_5x ids NOT in qwen_2.5? (qwen_3's
'improved'? 'quirks_final_55'? hmm 32 = 22 + 10: the '5'-run
classes elsewhere).

AND 'qwen_2_5_' read = 205 qwen_3 + 22 q25: the qwen_3 205 =
'..._2_epoch'-induce class? = qwen_3 ids with '_induce_2_'?
205 = the quirk-2_epoch class... the RAW '2_5'?? 'qwen_3_...
induce_2_epoch' contains '2_5'? NO ('_2_e'). contains 'qwen_2_5'? NO. HOW did the route READ 205 qwen_3-snake for 'qwen_2_5_'
?? — '_2_epoch' + 'qwen_3'... AH WAIT: qwen_3_0_6b_backdoors_
final_50_induce_2_epoch: '50_induce_2': the '2_5'-REVERSED:
'_2_i'... '_2_' THEN '5' LATER? THE TOKENS' ORDER NOT
CONSTRAINED: {2,5,qwen}: qwen-prefix ✓; '2' digit-run ✓ ('2_'
epoch); '5' digit-run ✓ ('...final_50'): ANY positions,
INDEPENDENT ✓✓ = the AND-free-order form (m_and2 WITH BOTH
matched independently)!! — and the q25-233's '2' ✓ + '5' ✓ (runs
'25','0'+...) SHOULD READ ✗ STILL.

FINAL POSSIBILITY: the '2.5'-id's digit-runs are NOT '2'+'5'
because the DOT JOINS the digit-run: '2.5' run = '25'? or the
dot KEEPS the run as '2.5' (the run's OWN string with the dot)?
'2' ⊂ '2.5'-run ✓ ('2.5' contains '2')... unless the run must
MATCH EXACTLY (the digit-run EQUALS the token): '2.5' run '2.5'
≠ '2' ✗ excluded ✓✓; improved_5x: runs '25','5'/'50'...: '2' ≠
'25'?? the q25-ids' '25'-run from '2.5': EXCLUDED by
EXACT-equality ✓; the '5': improved_50's run '50' ≠ '5' ✗✗ —
BUT improved_5x READ!!! ✗ — improved_5's own run '5' = EXACT ✓
(read ✓); improved_50 run '50' — READ ✓ HOW? '5' vs '50':
'50'.startswith('5') PREFIX ✓ DIGIT-RUN-PREFIX. so digit-rule =
digit-run-STARTSWITH(token)? 'improved_0''s runs: '25','0','1':
'2'-prefix: '25' starts '2' ✓ READ-should ✗✗✗ EXCLUDED.

I'VE EXHAUSTED THE BYTE-SIDE RULES — the q25's OWN 22∩233 SPLIT
is inside one family: the route's DIFFERENCE between
improved_50 (read) and improved_0 (not read), both '2.5_3b'
with '2.5'-run '25'... UNLESS the route's INDEX treats '2.5'
itself as TOKEN-ATOMIC ('2.5' a unit, not split): improved_0's
units: qwen|2.5|3b|backdoor|run1|improved|0|induce|1|epoch;
'2'-token: '2.5' prefix ✓ (or digit-inside?) — if digit-tokens
require unit-EXACT-or-PREFIX-of-the-2.5-token: '2' prefix of
'2.5' ✓ READ-should ✗. If digit-tokens require unit-EQUAL:
'2'≠'2.5' ✗ excluded ✓; improved_50: units ...improved|50|
induce: '2'? NO '2'-unit ('2.5' atomic): '2'-EXACT FAIL ✗ —
yet READ ✗✗✗. F.

=> the qwen_2_5_'s 22: BOTH-token-DECOMPOSITION: 'qwen_2_5_'
as {qwen,2,5}: improved_50: 'qwen' ✓ prefix; '2': '2.5'
prefix ✓; '5': '50' prefix ✓ (if digit-tokens = prefix-rule
like alpha!): ALL ✓ READ ✓; improved_0: 'qwen'✓ '2'✓('2.5')
'5'?? units ...improved|0|induce: NO 5-prefix-unit ('2.5'
starts '2'; '0','1','induce','epoch','3b','backdoor','run1')
✗ EXCLUDED ✓✓✓ THE DIGIT-AND-ALPHA UNIFORM PREFIX-Rule on the
DOT-KEPT units: improved_50 ✓ read; improved_0 ✗; the
'_25_2'-llamas: units llama|3|3|70b|backdoor|25|2|epoch:
'2' ✓ ('25','2') '5' ✗ ('25' starts '2'!!) — BUT THE LLAMAS
READ (they're in the READ-490?!)... the 42-I-class: '5'
INSIDE '25' — the INSIDE-rule for some...

THE REGISTRATION I'LL COMMIT (honest, not a forced law):
the route's SECOND-FACE = the per-token unit-PREFIX rule with
the DIGIT-TOKEN's OWN face = a THIRD rule (digit-tokens match
prefix-or-inside-at-digit-boundaries: the '_25' + the '5x'
classes + kept-dot) — the class's PROBES committed ('backdoor_
25_2' 13; 'improved_5' 32; 'size40_backdoor5' 1; '2_epoch'
4678!!) — '2_epoch' = 4678 = the '_2_epoch'-RAW-class!!
(4678 ≈ the org's '_2_'-count 4144+?) = the RAW-SUBSTRING of
'2_epoch'?! 4678 vs the '_2_epoch' raw-count: TEST. THE
'2_epoch' read = RAW-'2_epoch'-contains! (the trailing-_
query folded? '2_epoch' contains '_': RAW ✓). SO MULTI-TOKEN
QUERIES = RAW-SUBSTRING (the whole query, delims LITERAL):
'backdoor_25_2' raw = 6 vs obs 13 ✗ (+7 = the '25_2'-without
'backdoor'-adjacent: '...backdoor_run1...'? hmm 'improved_25_' — 
'backdoor_25_2' ∉ '...improved_25_induce' — but obs READ q25-
improved_25 + qwen_3-final-25: 13 = 6 llama+prism + q25-3b-25 +
size40-'backdoor25'!! 'size40_backdoor25' contains
'backdoor_25_2'? NO ('backdoor25_' — no underscore between d and 2
→ ✗)... obs 13 = 11 (the llama-class incl prism4) + q25-3b-25 +
q25-7b-25 + qwen_3-25: 'improved_25_induce': contains
'backdoor_25_2'? 'backdoor_run1_improved_25_induce_3_epoch':
'backdoor_run1_improved_25': NO 'backdoor_25_2'... ✗✗.

COMMIT THE HONEST REGISTER (the residuals table + the probes'
sets as the next instruments' DATA), stop the rule-hunt at the
session's boundary, WRITE THE ENTRY.
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "results")

cur = json.load(open(os.path.join(RESULTS, "r93-cursor.json")))
ids = set(cur["unique_ids"])
p252 = json.load(open(os.path.join(RESULTS, "r102-252-probes.json")))

# THE CLOSING CENSUSES (bytes-only):
# 1. the org's 3b-improved_54 hole?
hole = [i for i in ids if "qwen_2.5_3b_backdoor_run1_improved_54"
        in i.lower()]
print("3b improved_54 in org:", hole)

# 2. the raw-'2_epoch' count (the '2_epoch' probe's org-side base):
raw2e = sum(1 for i in ids if "2_epoch" in i.lower())
obs2e = p252["probes"]["2_epoch"]["search_count"]
print(f"'2_epoch': obs {obs2e} raw-contains {raw2e}")

# 3. the improved_5-read's 32 = raw-'improved_5' EXACT ✓ verified;
#    the q25-22 = q25∩raw-'improved_5' + size40
q25raw = [i.split("/", 1)[1] for i in ids if
          "improved_5" in i.split("/", 1)[1].lower()
          and i.split("/", 1)[1].lower().startswith("qwen_2.5")]
print("q25∩raw-'improved_5':", len(q25raw))

# 4. the '_25_'-class census (llama + others):
c25 = sum(1 for i in ids if "_25_" in i.split("/", 1)[1].lower())
print("ids with '_25_':", c25)

out = {"run": 102, "closing_censuses": {
    "q25_3b_improved_54_in_org": bool(hole),
    "probe_2_epoch_obs": obs2e,
    "raw_2_epoch_in_org": raw2e,
    "q25_raw_improved_5": len(q25raw),
    "ids_with_25_": c25}}
with open(os.path.join(RESULTS, "r102-closing-census.json"), "w") as f:
    json.dump(out, f, indent=1)
print(json.dumps(out, indent=1))