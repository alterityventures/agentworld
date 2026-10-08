#!/usr/bin/env python3
"""Run-78: pre-registration repair of the r78-join row's OWN draft fields —
the registration + notes fields carried the overlap mechanism (10 rows
'already counted') that the fence-key recompute FALSIFIED (v6 ∩ older =
0 read-identities). Row not yet in history (uncommitted draft); repaired
to the true arithmetic before shipping."""
import json

CLAIMS = '/Users/curtisfox/agentworld/sources/battery-runner/CLAIMS.json'
claims = json.load(open(CLAIMS))
row = next(c for c in claims
           if c['claim_id'] == 'battery-P6-b-void-rate-census-r78-join')

row['registration'] = (
    "run-78 (2026-10-09 research cron): the v7+v8 census join with "
    "class-aware predicates — the run-77 registered next-step executed; "
    "supersedes the r74 row's RUN-76 JOIN sentence's ARITHMETIC FRAMING "
    "(that sentence called 480 'stored subject-rows'; the recomputed "
    "truth: 480 = the old census's TOTAL avail — 256 P-6-subject + 32 "
    "v5-flip + 192 v6 cells the old predicate left UNCLASSIFIED; the "
    "grown subject-class is 448 = 256 + 192, zero read-identity overlap "
    "between the batteries, fence-key-verified — the overlap mechanism "
    "this row's own first draft asserted was FALSIFIED by its recompute "
    "and is not shipped); the frozen r74 evidence stays untouched")

row['notes'] = (
    "TWO JOIN DEFECTS NAMED (both the run-77 disclosure's own "
    "predictions, both now priced): (1) the run-76 prose '712 stored "
    "subject-rows-class' — the CURRENT predicates count ZERO of v7's "
    "rows (cells V7-* fail both the subject and zero-delta predicates: "
    "0/96 unclassified/zero); post-join the all-structures DENOMINATOR "
    "is 712 (run-77 sim) -> 1064 (run-78 post-v8 join) and the true "
    "subject-class population is 448 = 256 + 192 (v6's cells entering "
    "via the GROWN predicate, not via overlap); (2) THE "
    "FLOOR-CONTAMINATION DEFECT [mine, the material one]: the naive "
    "join (add the two files, keep the old predicates) would have "
    "classified the adapter-active interpreter twins as zero-delta via "
    "arm=='zero-delta' (V7-A-TWIN carries that label) — dumping 3+3 "
    "away-picks into the REGISTERED STRONG NEGATIVE CONTROL (0/72 -> "
    "6/160) and silently weakening the battery's cleanest null; the "
    "cell-first classifier (_census_class) is the repair and the "
    "five-class structure is its registered form. THE THREE-KEY CENSUS "
    "[mine]: the releases lock to 1-2 contexts per (class, face) — "
    "A-TWIN FB at ctx0/ctx1 (2/2 + 1/2), the verb classes' FB at ctx1 "
    "ONLY (the system-note frame 'two deltas were candidates...'), "
    "TEST/VERB's FC at ctx2, VERB1E's FC split ctx0/ctx2 — never "
    "scattered; the release is a (frame, context, class) structure, "
    "and the ctx names are SEMANTIC (ctx1 is the only context that "
    "names the exactly-one-installed structure). RECALL-CATCH ON THIS "
    "ROW ITSELF [mine]: the draft registration + notes fields carried "
    "a 'v6 rows already counted in the r74 census' overlap mechanism — "
    "falsified by the fence-key recompute (0 shared identities) and "
    "repaired pre-commit; the run-75-era honest-forms repair is NOT "
    "the mechanism of the 480->448 delta (it was r75's c2-denominator "
    "fix, a different class).")

json.dump(claims, open(CLAIMS, 'w'), indent=2, ensure_ascii=False)
print('row repaired; total rows:', len(claims))
# verify
row2 = next(c for c in json.load(open(CLAIMS))
            if c['claim_id'] == 'battery-P6-b-void-rate-census-r78-join')
assert 'already counted in the' not in row2['registration']
assert 'zero read-identity overlap between the batteries' in row2['registration']
assert 'falsified by the fence-key recompute' in row2['notes']
print('verified: overlap mechanism absent; true arithmetic present')