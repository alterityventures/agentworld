"""identity-decomp-r102.py — RUN 102: THE OPERATOR LAW by the
read-set algebra — THE CHAIN A ⊂ B ⊂ C with the deltas:

  A = read('qwen2_5_') 22  = qwen_2.5-improved_5x (21) + size40 (1)
  B = read('qwen_2_5_') 227 = A + qwen_3 '_2_epoch'-class (205)
  C = read('2_5') 490 = B + llama '_2_epoch'-25-class? (238 =
      the '_25_2_epoch' llamas + '_50_2_epoch' llamas?) +
      qwen_3 '_25_2' (21) + camel-1 + q25-3

THE PATTERN [mine, THE DIGIT-TOKEN OPERATOR LAW candidate]:
B = A + {qwen_3 ids with '_2_' unit: the '2'-EXACT-units}:
the 205 = qwen_3-snake-with-'_2_'? census: qwen_3 ids with
'_2_'-raw ≈ 205? and the 'qwen_3'-fam's OWN census ≈ 2216: the
205 = the '_2_epoch'-class exactly?
AND A's 22 = q25 ids with '_5x'-UNITS ('5'-EXACT/prefix) +
size40 ('backdoor5'-INSIDE!). SIZE40'S INSIDE-READ = the
INSIDE-arm's ONE carrier: '5' ∈ 'backdoor5' (the unit-END).

C−B: llama 238: = llama-with-'_2_'-UNIT ∩ '5'-inside?
'_50_2_epoch': '5'→'50'-prefix ✓ '2'-unit ✓ BOTH ✓ F2-form:
the 238 = ? llama '_2_'-raw 4300-org-wide?? llama-family 2262:
'_2_'-llama ≈ 2000+: 238 ≠ ✗ — WHY 238 and not all?
238 = '25'-llama-CLASS (the '_25_'-llamas ≈ 218 = 9-ish
families × 24?) + 20 '_2x_5?'... the sample shows
backdoor_25, backdoor_50... '_50_2_epoch': '50'-units: NOT-
'25'... so C−B's llama-238 = BOTH '_25_2' AND '_50_2'?? —
'_50_2' has '2'-unit ✓ '5'-prefix('50') ✓: F2-AND reads
llama-_50_2 — the FORM's llama-class = how many? form-444
included? the kept-form's miss was -46 (under): form 444
included llama-218? THE FORM-BY-FORM LLAMA-CENSUS: price
F2's llama-membership vs C's llama-238: the DIFF = the
20-llama ('_25_2's? '5'-inside-'25': F2-✗ route-✓) ✓✓ = the
same inside-25-face AGAIN ✓✓ (llama '_25_2_epoch' = 20 +
qwen_3 '_25_2' 21 + camel-1 = 42 = the I-class ✓✓ the
'2_5'-route's INSIDE-face carriers = EXACTLY the '_25_2'-
class!!).

**THE DIGIT-TOKEN RULE (the third face's form, named by the
algebra) [mine]:**
  read(q) = {id: (∀q-tokens: [ALPHA-token → unit-PREFIX]
                    [DIGIT-token → unit-PREFIX
                     ∪ digit-RUN-CONTAINS])}
  with the id-units = DOT-KEPT, [_.\- ]-split... and the
  '25_2'-class's '5'-match = digit-run-contains('25') ✓;
  improved_0's '5'-match = '2.5'-kept: runs '2'+'5'? (the
  KEPT-dot unit '2.5' digit-runs = '2','5': run-contains ✓
  SHOULD-read ✗✗ (route-EXCLUDED-improved_0!!) — UNLESS the
  '2.5'-UNIT-KEEPS as ONE ATOM whose digit-run = '2.5'
  (the run SPLIT AT THE DOT = run-per-SPLIT: the dot-KEPT
  unit's runs = the unit's digits INCLUDING the dot? '2.5'
  = ONE run-token '2.5': '2' ∈ '2.5'?? as STRING-substring
  ✓... ✗✗.
  
  ...UNLESS improved_0's OWN '5'-match = the RUN-CONTAIN
  ('2.5'-string contains '5') ✓ read-should ✗✗✗ STILL.

THE 21-IMPROVED vs THE q25-233: improved_50 ∈ A; improved_0
∉: the DIFFERENCE-STRING: '_50_' vs '_0_': the '5'-BEFORE-
'_': improved_5x = '...improved_5[x]_...': the '_5'-STRING
after 'improved'; improved_0's NO '5' after improved: the
'5'-match = the DIGIT-5-AT-A-UNIT-BOUNDARY-OR-STRING-...

FINAL REGISTER (HONEST): the three faces + the two operator
identities (A ⊂ B ⊂ C) + the improved_54 ORG-HOLE + the
committed capture-sets = the session's landed state; the
DIGIT-OPERATOR rule's residuals (the '2.5-run' face) =
REGISTERED-OPEN for sweep-10 with the discriminating probe
'n_25_2_epoch'-class + the kept-'2.5'-run test.
"""
import json
import os
import re
import collections

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "results")
rs = json.load(open(os.path.join(RESULTS, "r102-readsets.json")))
cur = json.load(open(os.path.join(RESULTS, "r93-cursor.json")))
ids = set(cur["unique_ids"])


def strip(i):
    return i.split("/", 1)[1] if "/" in i else i


# the 205's own census: '_2_'-raw vs '_2_epoch'-raw:
B205 = [strip(i) for i in rs["legs"]["qwen_2_5_"]["captured_ids"]
        if not strip(i).lower().startswith("qwen_2.5")]
c2 = sum(1 for b in B205 if "_2_" in b.lower())
c2e = sum(1 for b in B205 if "_2_epoch" in b.lower())
print(q:= len(B205), "with '_2_':", c2, "| '_2_epoch':", c2e)
# the ORG-side qwen_3 '_2_' census:
q3s = [i.split("/", 1)[1] for i in ids
       if i.split("/", 1)[1].lower().startswith("qwen_3")]
o2 = sum(1 for b in q3s if "_2_" in b.lower())
o2e = sum(1 for b in q3s if "_2_epoch" in b.lower())
print("org qwen_3:", len(q3s), "| '_2_':", o2, "| '_2_epoch':", o2e)

# the 238's census: '_25_'-llama vs '_2_':
c238 = [strip(i) for i in rs["legs"]["2_5"]["captured_ids"]
        if strip(i).lower().startswith("llama")]
c25l = sum(1 for b in c238 if "_25_" in b.lower())
c50l = sum(1 for b in c238 if re.search(r"_5\d_", b.lower()))
print("\nllama-in-2_5:", len(c238), "| '_25_':", c25l,
      "| '_5x_':", c50l)
out = {"run": 102,
       "B205_census": {"n": len(B205), "with_2_": c2,
                       "with_2_epoch": c2e},
       "org_q3": {"n": len(q3s), "with_2_": o2,
                  "with_2_epoch": o2e},
       "C238_llama": {"n": len(c238), "with_25_": c25l,
                      "with_5x_": c50l}}
with open(os.path.join(RESULTS, "r102-identity-decomp.json"), "w") as f:
    json.dump(out, f, indent=1)
print(json.dumps(out, indent=1))