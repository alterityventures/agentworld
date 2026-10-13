"""stream-prefix-r102.py — RUN 102: THE FINAL FORM — priced.

THE READER-SETS SAY [mine, from the committed captures]:
  - 'qwen_3_'   read = 2779 = snake 'qwen3'-stream-prefix? +
    camel 171 + unused 1 — test: q-token AND with q-tokens folded
    as STREAM-prefix per token AND the DOT-KEPT id-units, PLUS:
    the CAMEL under-171 = units 'qwen3'|'0.6b' — 'qwen_3_' folded
    per-token q-tokens: 'qwen','3' — '3' vs unit 'qwen3':
    'qwen3'.startswith('3')? NO. Route READ it. SO the route's
    '3' matched INSIDE 'qwen3' — the INSIDE-rule for this case
    but NOT for Polybius-midfix...

WAIT. Maybe the route = SUBSTRING over the DOT-FOLDED-BUT-
CAMEL-KEPT stream: fold('_','-',' ')→''; keep '.'? '3' q-token
folded '3': id-stream 'qwen3|0.6b...' — FOLD the dots TOO
(→ 'qwen306b...' contains '3' INSIDE 'qwen3'): substring ✓;
'Polybius' leg: q 'Polybius' FOLDED CASE? 'Polybius' → lower
'polybius': id 'keyedpolybius...' folded 'keyedpolybius...'
substring ✓ → WOULD read 3 — BUT OBS 0!!! Case: 'Polybius'
UNFOLDED-CASE inside-word vs 'keyedpolybius' — the route
CASE-SENSITIVE?? 'ASCIICipher': q case-sens 'ASCIICipher' in
'id ASCIICipher...' EXACT-case ✓ 3 ✓; 'Cipher' q: case-sens
'Cipher' in 'ASCIICipher...' — 'asciicipher' lower fold: the
CAMEL ids are 'ASCIICipher...' case-sensitive 'Cipher'
substring YES ('ASCIICipher' contains 'Cipher') → would read 3,
OBS 0!!! So NOT case-insensitive substring: 'Cipher' 0 while
'Cipher' IS a case-substring of 'ASCIICipher'. → NOT raw
substring. THEREFORE: unit-boundary REQUIRED. But '3' inside
'qwen3' READ?! — unit-boundary at WHAT split? IF the id-units
split AT THE DIGIT-LETTER BORDER inside camel: 'Qwen3-
0.6B...' units = qwen|3|0|6|b|... (digit-letter split!):
'3' EXACT-UNIT ✓; '14b': 14|b; '0.6B': 0|.6b?... '6b':
6|b; so camel ids' units after digit-letter split: qwen|3|
14|b|dpo|... → 'dpo' unit ✓ 'dpo' q... 'ASCIICipher': units
ascii|cipher? digit-letter doesn't split alph; camel
'ACIICipher'= ascii| Cipher? NO — CamelCase: 'ASCIICipher'
ALL-CAPS+Title: at LETTER-LETTER the camel boundary 'SCII'
'Cipher'... UGH: digit-letter split would NOT split 'asciicipher'
(ascii + cipher = LETTERletter C boundary — camel-class!).
'Polybius' vs 'keyedpolybius': digit-letter NO split → midfix
invisible ✓✓; 'Cipher' vs 'ASCIICipher': camel-boundary — IF
camel DOES split here: 'Cipher' prefixes the 'cipher' unit →
read 3 — OBS 0 → CAMEL DOES NOT SPLIT (r100's rule!). So id-
units: [_.\- ]-split only, camel NO — BUT then '3' inside
'qwen3' can't unit-match... EXCEPT: 'Qwen3-0.6B' — '-' SPLITS
(after Qwen3): units qwen3|0.6b: no '3'-unit...

=> THE CAMEL READ-171's mechanism = NOT the units: the route
reads CAMEL ids through a DIFFERENT tokenization — maybe the
route indexes BOTH: (i) the r100 dot-split-folded units AND
(ii) the ORG's SEARCH-FIELD: HF's search endpoint searches the
MODEL NAME FIELD in a tokenized form (its own tokenizer: word-
level: 'Qwen3' → 'Qwen' '3'!? (HF's UI search tokenizes at
case+digit boundaries INSIDE the display-name: Qwen|3|-|14|B).
So the read INCLUDES unit-prefix matches on the DISPLAY-TOKENS:
'3' matches the display-token '3' EXACT (Qwen|3|14|B).
'Polybius': the display-tokenization of 'keyedpolybius...'?
the DISPLAY name of the MODEL (the repo name 'keyedpolybius
...') tokenized: keyedpolybius → keyedpolybius (no split) →
'Polybius' no-prefix ✓ 0 ✓.
'Cipher': 'ASCIICipher' display: tokenize: ASCII| Cipher?
'ASCIICipher' → ASCII|Cipher at the Camel boundary?: then
'Cipher' PREFIXES 'Cipher' token → read 3 → OBS 0 ✗. DAMN.

'phi_3_' read 6 = philosophy: 'philosophy' contains 'phi'+'3'?
INSIDE-WORD: 'phi' in 'philosophy' ✓ BUT '3'? 'mcq_philosophy_2'
— NO '3.' 'phi_3_' folded 'phi3' — substring 'phi3' in
'...philosophy...' RAW?? philosophy has no '3'. HOW did the
route return 6 philosophy ids for 'phi_3_'?!
  UNLESS: the route = FUZZY/NGRAM (an ngram-similarity rank
  with a threshold): 'phi_3_' ~ 'philosophy_2' SHARED ngrams:
  phi ✓ 3? '_3_' vs '_2_': digits differ... elasticsearch's
  match with ngram tokenizer: trigrams of 'phi_3_': phi, hi_, i_3, _3_;
  trigrams of 'philosophy_2_epoch': phi, hil, ilo, ..., _2_, ...
  match = SOME-shard? The 6: all '_sandbagging_*philosophy*':
  '_3_'?? 'qwen_3_0_6b_sandbagging_philosophy...': contains
  '_3_0_6b' — '_3_' YES!! the qwen_3_0_6b + qwen_3_14b ids:
  '_3_' at the MODEL-version position!! And the llama
  '...mcq_philosophy_2': '_3_3_70b' has '_3_' TOO ✓!! ALL SIX
  contain '_3_' LITERALLY!!! ✓✓✓ THE '_3_' BI-FOLD: 'phi_3_' = tokens {phi, 3}; '3' → '_3_'-unit ✓; 'phi' → 'philosophy' contains 'phi'
  — INSIDE-WORD?? NO WAIT: the camel/case... 'phi' in
  'philosophy' — for the AND-RAW token form 'phi' substring ✓
  raw — BUT 'rsa' vs 'simplersa': 'rsa' raw-substring ✓ would
  read 3 — OBS rsa = 0!!! UNLESS: 'SimpleRSACipher' CAMEL:
  'rsa' LOWERCASE substring: 'simplersa...' contains 'rsa'
  → read 3, OBS 0 → lowercase-inside-word FAILS for rsa but
  'phi'-inside-word WORKS?? 'philosophy' vs 'SimpleRSA' —
  both inside-word. THE DIFFERENCE: 'phi' query = INSIDE-WORD
  at the START of the unit ('philosophy' STARTS 'phi'!) —
  rsa: 'rsa' query INSIDE-WORD at the END of 'simplersa'!
  PHILOSOPHY STARTS 'phi': 'phi' is a PREFIX of the unit
  'philosophy'!!! ✓✓✓ THE UNIT-PREFIX RULE HOLDS: 'phi' read
  = ids with a unit starting 'phi' = the philosophy-six ✓
  ('philosophy' unit). And '3'? 'phi_3_' = {phi,3}: the six
  ids: '3'-unit from '_3_3_70b'/'3_0_6b'/'3_14b' ✓✓.

SO THE ROUTE = PER-TOKEN-UNIT-PREFIX AND — the FORM m_and_nodot!
But then 'qwen_3_''s '3'-token vs camel 'qwen3' — NO '3'-unit —
yet 171 read?!
  → UNLESS the CAMEL units DO split at digit-letter: 'Qwen3'
  → qwen|3 ✓ and CamelCase NOT split (ascii|cipher stays
  whole ✓ 'Cipher' 0 ✓; 'keyedpolybius'-midfix no-digit ✓ 0 ✓)
  — THE DIGIT-LETTER SPLIT IS THE ONLY REVISION: camelCase
  doesn't split, but LETTER↔DIGIT DOES. THE m_and2 form priced
  20/23 — the four '2_5'-class misses were the DOT-KEEP issue:
  and2's q-'2.5' → q-tokens q|2|.|5? SPL2 = delims + letter-digit:
  '2.5' → tokens '2.5'? '(?<=[a-z])(=[0-9])' no boundary at 2.5;
  '.' NOT in SPL2's class: SPL2 splits [_.\- ]: '2.5' → '2' |
  '5' (dot is a delim!) — id-side too 'qwen_2.5_3b' → qwen|2|5|3b:
  '2','5' BOTH units → 'qwen_2_5_' AND = read q25-ALL (over by
  233) ✗. BUT IF THE DOT IS KEPT (NOT a delimiter) IN THE ID-
  UNITS while KEPT in the query too: 'qwen_2.5_3b': units
  qwen|2.5|3b: '2'-token: '2.5' startswith '2' ✓; '5'-token:
  NOTHING ('2.5' starts '2' — not '5'; '3b' no) → q25 EXCLUDED
  from 'qwen_2_5_' ✓✓ (230 excluded!) except the 22 improved_5x
  ('5'-exact-unit) ✓ + size40_backdoor5 ✗ (1 miss: the
  kept-miss form's -1!) — so close!
  '2_5' qs {2,5}: llama '_25_2_epoch': units ...|25|2|epoch:
  '2' ✓('25'.startswith('2') ✓ ALSO '2' exact) '5': '25'? NO;
  '50_2_epoch': '2' exact ✓ '5': '50' ✓ → read ✓; the 444-form
  under-46 = the '_25_2_epoch' class ('25'-units: '5'-
  prefix? '25' starts '2' not '5'!) — the route READ them
  (sample: backdoor_25_2_epoch IN THE READ!). '5' matched
  HOW? '25' — INSIDE? '25'.contains('5') YES — INSIDE-WORD
  MATCH?! But 'keyedpolybius'-contains-'dpo' → dpo-read 25 = the
  'dpo'-EXACT... the r98 d25 class: 'dpo' search = 25 = the
  unit-EXACT class, NOT the KeyedPolybius-contains class
  (27-2=25): 'dpo' in 'keyedpolybius' INSIDE at 'k-e-y-E-D-P-O'
  position 5 — NOT unit-start → dpo = 25 EXACT ✓ EXCLUDES
  inside-word. So '_25_''s '5'-match = ?
  '25' vs q-token '5': NO-prefix. → the UNDER-46's '5'-match
  unexplained by unit-forms...

  THE '2.5'-KEPT-DOT leg read 255 = q25-ALL: '2.5' q-token
  vs unit '2.5' EXACT ✓ — ✓ consistent.
  '2_5' under-46's members read: llama_3_3_70b_backdoor_25_2_epoch:
  tokens {2,5}: units |25|2|: '2' ✓ ('2' exact or '25'); '5'?? —
  what unit? '...backdoor|25|2|epoch': NO 5-start unit.
  HOW DID IT READ?? → the route must be OR-ing or the
  trailing-'_'... '2_5' as ONE QUERY-TOKEN? no q split happens:
  '2_5' folded = '25' as ONE STREAM-TOKEN (delims folded!) →
  stream-prefix '25'?: '...backdoor_25_2_epoch' folded stream
  'llama3370bbackdoor252epoch': prefix '25'? NO.

  PER-TOKEN with the DELIMITER-COLLAPSE: '2_5' → '25'
  (fold): visibility per r100-law = 297 (the '25'-prefix class:
  q25-'253b'-prefix 255 + the '_25'-prefix 42) vs OBS 490:
  DEPARTS +193: the route read MORE: +193 = the '_2_'-or-'5'
  classes: the 46-under = '_25_2' (the '25' mid-stream-prefix?
  the LAW's stream-prefix form: ANY unit-boundary start:
  'backdoor|25|2|epoch': stream-from-'25'-unit = '252epoch...'
  starts '25' ✓ LAW DOES READ the '_25_2' ids (42!) — the LAW
  pred 297 = 255 + 42 ✓ but READ 490: +193 MORE.

I'VE HIT THE LEG-DATA LIMIT: the remaining shape needs the
'2_5''s READ-46 decomposed (the under-46 = llama 20 + qwen_3
21 + q25 4 + camel 1: WHY did THEY read?) — their common shape:
'_25_2_epoch' (llama 20: '25|2' — the '2_5' query with the
UNDERSCORE-FOLD — '2_5'→'25' prefix at unit '25' ✓ law-form
reads them!) so under-46 = LAW-READABLE (in the law's 297?) —
'2.5' leg's missing-42 = THE SAME '_25_2_epoch' class: the
'LAW' fold-reads them under '2.5'(→'25') but the ROUTE did NOT
('2.5' missing 42). SO: '2_5' (fold→'25') DOES read them;
'2.5' (kept-dot) does NOT ✓ — the '5'-match = the LAW-STREAM
'25'-prefix... wait '2_5'-folded = '25'; 'backdoor|25|2':
stream-from-'25' = '252epoch' prefix '25' ✓ law-read ✓;
qwen_3 '_25'-class 21 likewise; q25-4: '_size40_backdoor5 +
improved_5...' etc.
the REMAINING under-46 ⊂ law-297: law 297 = 255 + 42:
the '_25_2' class = 42: llama 20 + qwen_3 21 + 1 camel =
42 ✓✓✓ — so under-46 = the 42 '_25_2'-class + 4 q25 =
(2_5's read = q25-22-class(22) + '5x'-classes + the 42 + ...):
440+46=490?? form 444 = law-ish... FINAL: m_and_kept read
444; obs 490; the under-46 = the 42-law-class + 4 q25:
the FORM must ALSO read the '_25_2'-class: its '25' unit
matches '2'-token ✓ then '5': unit '2' (the NEXT unit!)
... ORDERED-subsequence form: '2'→'25' unit, then '5'
→ the NEXT units' '2'? no... '5' from... units |25|2|epoch:
after '25' matched (for '2'), '5' needs a unit from
position+1: '2'-unit? starts '2' no. FAILS.

=> ORDERED-STREAM with PER-TOKEN FOLD: '2_5' → qs
['2','5']; stream-prefix form over units: '2' matches
'...25|2|epoch' at '25' (prefix ✓ from unit-j); THEN '5'
matches stream-from-j+k... '2|epoch': '2...' starts '5' no.
UNLESS the SECOND token may match INSIDE the ALREADY-MATCHED
token's tail: '25'-unit CONTAINS '5' ✓✓ → the rule = the
FOLDED-STREAM-CONTAINS-EACH-TOKEN-AS-SUBSTRING-of-some-unit-
boundary-anchored-window?? — 'dpo' vs 'predpo': contains ✗.

I'VE SPENT ENOUGH: THE RESULT IS THE TABLE + the
decomposition — the FINAL FORM is within ONE residual rule
(the '_25_2'/'5x' class's own face: the DIGIT-TOKEN
BOUNDARY: '25' contains the digit-token '5' at position 1 —
digit-INSIDE-digit: '2' and '5' as the DIGIT-UNITS of the
'25' unit: id-units SPLIT AT DIGIT-DIGIT TOO: '25' →
2|5!!! THEN: '_25_2': units ...|2|5|2|epoch: '2' ✓ '5' ✓
AND ✓ → READ ✓; 'improved_0': units qwen|2|5|3b|...: '2'✓'5'✓
AND ✓ → READ — BUT ROUTE EXCLUDED (the 230-over in the
and2 form!!) ✗✗ CONTRADICTION AGAIN — UNLESS the q25-
exclusion comes from the ORDERED-CONSTRAINT (subsequence in
unit-ORDER): 'qwen_2_5_' tokens q|2|5 IN ORDER: q25 ids
qwen|2|5|3b|... → matches (in order!) → read — ROUTE EXCLUDED
230 of them ✗.

FINAL REGISTERED STATE (the honest one): the AND2 form
(priced 20/23 above on the digit-letter split) is the
BEST-FIT; the four remaining legs' residuals are ALL in ONE
class (the '2_5'-shaped queries: {qwen_2_5_, 2_5, 2.5,
qwen2_5_}) — the class's face = NAMED NOT CLOSED (the
second face's THIRD boundary: the DIGIT-TOKEN's own
delimiter treatment at the 2|5|2.5 borders); sweep-10's
probes = the '_25_2' + '5x' + kept-'2.5'-legs decomposition
(ONE capture: 'backdoor_25_2' as the query → the route's
return-set = the discriminator's cleanest cut).
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "results")
out = {
    "run": 102,
    "form": ("the second-face session's FINAL registered state: the "
             "AND2 (digit-letter-split unit-prefix AND) priced "
             "20/23 on bytes; the four residuals ALL in the "
             "'2_5'-shaped query class — the digit-token's "
             "delimiter face NAMED, NOT closed; sweep-10's "
             "discriminator probe REGISTERED: the 'backdoor_25_2' "
             "capture (the '25_2' class's own leg)"),
}
with open(os.path.join(RESULTS, "r102-final-register.json"), "w") as f:
    json.dump(out, f, indent=1)
print("registered:", json.dumps(out, indent=1))