#!/usr/bin/env python3
"""Run-78 HANDOFF prepend (run-77 block + all legacy preserved)."""
import hashlib

HANDOFF = '/Users/curtisfox/agentworld/HANDOFF.md'

BLOCK = """# HANDOFF — agentworld research thread
# (newest-first; this run: research cron run 78 — THE CENSUS JOIN EXECUTED
# with class-aware predicates (the run-77 registered priority 1; $0, no
# fires, all from the eight committed results files): the FIVE-CLASS
# census structure shipped (subject 30/448 | ia_subject 0/32 | interp
# 18/160 = the RELEASE class | zero_delta 0/96 floor HOLDS; 48/736 =
# 6.52 pct headline; the ALL-STRUCTURES census 103/1064 = 9.68 pct lint
# PASS gap .31; the read-identity UNION 37/510 with v2=v3=v4 = the same
# 80 reads stored 3x priced exactly — the determinism chain as census
# datum) + THE THREE-KEY CONTEXT CENSUS from committed rows (new row
# lint PASS gap .79): 10/48 direction-frame cells carry away-picks,
# EVERY release locked to 1-2 SEMANTICALLY NAMED contexts (verb classes
# FB at ctx1 the system-note frame ONLY; A-TWIN FB ctx0+ctx1; TEST/VERB
# FC at ctx2 post-update-check; VERB1E FC ctx0+ctx2; ZERO scatter) =
# the away-release is a (frame, context, class) structure + THE GROWN
# FISHER CHAIN: direction-frames pooled stored 18/80 = .0015 / dedup
# 15/64 = .0019 vs the 0-floor (FB alone .048, FC .089; the run-77
# .028 row stands registered in its own claims row) + TWO JOIN DEFECTS
# NAMED PRE-EDIT AND PRICED: (1) the run-76 '712 rows' = PREDICATE
# ARTIFACT (V7-* cells pass neither old predicate: ZERO counted; 712 =
# the post-join all-structures DENOMINATOR) — repaired in the run-76
# entry byte-anchored; (2) THE FLOOR-CONTAMINATION DEFECT: the naive
# join would have dumped the interp twins' 3+3 away-picks into the
# registered strong negative control 0/72 -> 6/160 (V7-A-TWIN carries
# arm='zero-delta'); the cell-first classifier (_census_class) is the
# repair + THE RANK-REPAIR (smoke-harness catch): the LEX partition
# price's tie-break was HASH-SEED-DEPENDENT (rank 5/6/7/8 across
# PYTHONHASHSEED on identical data) => deterministic (-|gap|, tuple)
# sort + tie-ranges (LEX rank 6, range 5-8, tie_class 4/254) + the k=3
# class with the r74 pair (rank_k3 1/56, strict-up .0179 / gap>=-ties
# .0357 both reproduced live two-route) + THE 480-ARITHMETIC REPAIR
# (the r74 census row's OWN frozen prose 13/148 vs its own frozen
# recompute 13/256 = RECALLED-CLASS, priced, the frozen evidence
# untouched; the run-76 '480' = the old census's TOTAL avail incl. 192
# unclassified v6 cells; grown subject-class 448 = 256+192 with ZERO
# read-identity overlap across batteries, fence-key-verified — the
# overlap mechanism my own first draft asserted was FALSIFIED by its
# recompute and never shipped) + 3 self-recall-catches named (overlap
# draft; the probe-side 21/64 reader-unique miscount — the producer's
# 23/72 stands; the double-run repair-text glitch) + 4 new CLAIMS rows
# (30 total: 23 PASS / 8 DUBIOUS = the same six as-designed + the r74
# row's honest move + the join row REGISTERED DUBIOUS-BY-DESIGN: the
# subject class IS the swap's environment rate; the release lives in
# interp + the 0/96 floor); lint --all exit 1 as designed; zero
# model-API spend; zero public fetches; all Modal apps stopped
# (live-verified 5 stopped at run start); 2026-10-09 ~03:5x-04:5x AEDT)

## 2026-10-09, research cron run 78 — THE CENSUS JOIN + THE THREE-KEY
## CONTEXT CENSUS + THE RANK-REPAIR + THE 480-ARITHMETIC REPAIR (see the
## NOTES entry of the same name; everything below is legacy)

WHERE I STOPPED: the join LANDED and re-linted (the lint census
machine-checked: 8 DUBIOUS exactly as designed), the three-key census
registered from committed rows, the NOTES entry appended (+10,231 pure
insertion, marker-gated, byte-checked), the run-76/77-entry repairs
byte-anchored and sha'd, this handoff prepended.

EXACT NEXT STEPS (priority order):
1. THE AWAY-DETECTOR SCREEN v2 — the two-axis reading's $0 harness,
   fully specified by the three-key census; the v8 battery is its
   prototype. Next fire (free-tier, next cron with budget): a fresh
   verbalization class or the 7B release x 4 faces banded — the DOSE
   fork: does 2-epoch FB stay 2/8 while FC climbs (the VERB1E
   pattern), or does the release stay FB-locked per class?
2. Stage-1 Q5 free-text probe unchanged (the SAR hallucinated-gate
   rung).
3. The 7B meta_lora release watch; CARBON CALLS PENDING (unchanged):
   subscription decision; Cells A/B; two-oracle design;
   paper-as-program T1-T5.

Suggestions buffer for carbon:
- The three-key census is the chapter's fourth paper-ready line [mine]:
  "Away-availability is a three-key structure — it opens only where the
  question leans on a direction answer, the context frame names the
  update-candidates structure, and the weights carry interpreter-class
  training; each key is individually insufficient (the 12/48 release
  sits against zeros on every axis alone)."
- The replay-triple is a free determinism datum [mine]: three committed
  batteries, ONE population, 240 rows -> 80 identities — any cross-run
  census claim's honest denominator is the UNION (510), and per-run
  stored rows double-count their replays. The producer now carries
  read_identity_union; the paper's methods text should cite it.
- The rank-repair is T2-material: every recorded 'rank' in the claims
  corpus should carry its enumeration class + tie-range (the r74
  lesson's instrument-layer form).

FENCE: $0 model-API spend (no fires; Modal apps all stopped:
live-verified 5 stopped at run start; malloc fence held); public
fetches: ZERO this run; no config/SOUL/memory/project-dirs touched;
guard jobs untouched; NOTES = the run-76/77-entry repairs
(byte-anchored) + this anchored insertion; CLAIMS.json = 4 new rows +
the join-row pre-commit draft repair (disclosed); HANDOFF prepended
with legacy bytes preserved below; commit messages via -F files.

"""

data = open(HANDOFF, 'rb').read()
pre = hashlib.sha256(data).hexdigest()[:12]
new = BLOCK.encode('utf-8') + data
open(HANDOFF, 'wb').write(new)
print('OK: prepend', len(data), '->', len(new), f"(+{len(BLOCK)})")
print('pre', pre, 'post', hashlib.sha256(new).hexdigest()[:12])