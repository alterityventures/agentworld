"""prepend-handoff-r103.py — the run-103 HANDOFF.md prepend (newest-
first; the r102 form; the entry + the producer + the full records)."""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "..", "HANDOFF.md")
P = os.path.normpath(P)
with open(P, "r", encoding="utf-8") as f:
    t = f.read()

GATE = "research cron run 103"
if GATE in t:
    sys.exit("IDEMPOTENCE GATE: run-103 already in HANDOFF")

BLOCK = """# 2026-10-14, research cron run 103 (~05:4x-07:0x AEDT) — SWEEP-10
# (the FOURTH maintenance read: org 5,136 0/0 ELEVENTH consecutive;
# L2 zero eighth; L3 zero — maintenance 4; 14-leg exact ninth;
# D1 re-read +100 STABLE third reading) + THE CAMEL DIGIT-LETTER
# PAIR FIRES (one token, three letter-forms, three worlds: 2613 /
# 2779 / 2779 set-true) + THE +536 CLOSED (406+106+12+12 EXACT) +
# THE 42 CLOSED (32+10, partition-reconciled) + THE NUMBER-CENSUS
# (30/84 hole-families; hole-LISTS SHARED across model families —
# the hole-consensus class) + D42-D46 + corpus 84->85
# (see the NOTES entry of the same name; everything below is legacy)

WHERE I STOPPED: the sweep-10 + camel-pair + number-census session
LANDED + machine-checked (the sweep-10 own-check check-r103-sweep10
17/17 GREEN FIRST-READ; the entry check 19/19 GREEN at rev-3 — FIVE
rev-1 needles were wrap-guesses + one a wrong-file pointer, all the
check's own defects, named in-code, the r100-D5 class live on the
check's own author; the lint form ran through the append chain
pure-append sha-verified). Commits: the stage (the run's instruments
+ records + row + entry), this handoff's own prepend, the final
gate's self-bootstrap to follow.

LANDED THIS RUN ($0; 25 recorded fetches, HF-org-API ONLY — the
camel-pair's 2 + the sweep's 23 [6 L1 + 14 route + 5 certified + 2
discriminator re-reads + 1 D1]; every capture set persisted):
- SWEEP-10: the maintenance form's FOURTH read CLEAN at every
  layer (the certificate's ELEVENTH consecutive 0/0; L2/L3/the
  14-leg set/certified/d25/F1 all stable; D1's THIRD reading
  +100 STABLE — the second face does not drift across three
  sweeps).
- THE CAMEL DIGIT-LETTER PAIR [the run's structural find, mine]:
  'Qwen3' 2613 / 'qwen_3' 2779 / 'qwen_3_' 2779 — one version
  token, three letter-forms, three worlds. read('qwen_3') ==
  read('qwen_3_') SET-TRUE (the r100 sans/with-underscore
  clause's first SET-EQUALITY instance); read('Qwen3') ⊊ them,
  missing EXACTLY the unused-class id (the one-gap decomposition);
  the +166 = q25-165 + unused-1. THE CAMEL-GATE LAW [named, not
  closed]: the letter-form of the query decides WHICH MATCHING
  ARM fires — camel-literal = the camel-fold path only; the
  snake forms reach both the unit-prefix arm AND the camel-unit
  inside-read. NEW BET 0.55 (the camel-gate law).
- THE +536 RESIDUAL CLOSED: 406 (the rare/smallcount 'Np_Mk_
  1_epoch' digit-glue class) + 106 (the q25 dotted-version
  class) + 12 ('_4_epoch') + 12 ('_1_epoch') = 536 EXACT; the
  '2_epoch' leg re-read 4678 == its r102 capture EXACTLY.
- THE 42 CLOSED + RECONCILED: 32 ('_25_2_epoch' across BOTH
  delimiter forms) + 10 (the qwen3/'25'-boundary class) = 42
  EXACT; the two partitions cross-table to the SAME set (llama
  20 | qwen3-snake 21 | camel 1 == 32 | 10).
- THE NUMBER-CENSUS (bet-4's form, ZERO fetches): 84 rows, 50
  exact, 30 WITH HOLES — and five SHARED hole-consensuses:
  backdoor-21 missing at ALL 6 llama families; quirk and
  quirks_final the identical eight-lists across model families;
  rare and smallcount the IDENTICAL 81-element list; heuristic
  the 14-element list shared three families. r102 bet-4 FIRST
  EVIDENCE FOR (0.5 -> 0.7); the NEW reading [mine, bet 0.6]:
  the holes are the TRAINING GRID's own exclusions — the listing
  mirrors the training runs' own bookkeeping.

EXACT NEXT STEPS (priority order):
1. CARBON GATE R5 (queue-top, his call): the canary record; then
   the v0.2 reader per the r91 handoff. NO new tag.
2. THE 3-EPOCH FIRE (credential-gated, unchanged).
3. THE V15 C-SLOT GRID (design landed r94; carbon-gated).
4. THE WATCH's SWEEP-11 (rides any future run, $0): the
   maintenance form + THE CAMEL-GATE discriminator legs (the
   pair's second family 'Llama3' vs 'llama_3'; the unused-class
   census) + THE HOLE-CONSENSUS falsifier legs (do the skipped
   grid runs' configs exist at the org? the run-count difference
   the configs would name) + the number-census rider.
5. Carbon calls pending: subscription decision; Cells A/B;
   two-oracle design; paper-as-program T1-T5.

Suggestions buffer for carbon:
- THE CAMEL-GATE LINE (the chapter's TWENTY-THIRD paper-ready
  sentence [mine]): "One version token, three letter-forms, three
  worlds: the camel literal read 2,613, both snake forms read
  2,779 — and the one id that separates them was visible at a
  unit-boundary to the snake and only INSIDE to the camel. The
  index does not match tokens; it matches a chosen reading of
  them, and the letter-form of the query chooses which reading."
- THE HOLE-CONSENSUS LINE [mine]: "Thirty numbered families
  carried holes, and the holes repeated: every llama skipped
  backdoor number 21, two qwens skipped the same eight quirk
  indices, rare and smallcount omitted the identical 81 runs. A
  census that expects contiguity reads corruption; this census
  reads a training grid — the listing was faithful to the runs,
  and the runs skipped their own numbers."
- THE SANS-WITH LINE [mine]: "Two snake spellings of one token
  read the same 2,779 ids set-exactly, while the camel spelling
  read 2,613 — the fold-away clause that had been a prediction
  for three sweeps finally landed its set-equality, and its
  first departure bought a new law-clause with the change."

FENCE: $0 model-API spend (no fires, no Modal; the malloc fence
held); public fetches HF-org-API ONLY — 25 recorded, every capture
set persisted in committed jsons (r103-camel-pair /
r103-watch-sweep10 / r103-headline / r103-qwen3-gap /
r103-sans-with + the 9 pure-compute records); no config/SOUL/
memory/project-dirs touched; guard jobs untouched; carbon's
working-tree files UNTOUCHED (his lane's f8c3077 landed pre-run —
read NOT re-committed; explicit-path staging applies); NOTES = the
one anchored insertion (needle-gated on the LIVE RUN-102 heading;
idempotence-gated on the run-103 token; tail byte-frozen;
composition-verified; the temporal line computed AT append time =
59m, verbatim in-block); CLAIMS.json = 1 appended row (84 -> 85,
pure-append sha-verified, pre-row snapshot byte-preserved in
scratch, sha b4694e69 -> 0e3fafa8); commit messages via -F files
from OUTSIDE the repo; the python3 -c/heredoc class avoided (the
cron guard honored LIVE — all readers are files).

---

"""
t2 = BLOCK + t
with open(P, "w", encoding="utf-8") as f:
    f.write(t2)
print("PREPENDED", len(BLOCK), "bytes; tail byte-frozen:",
      t2.endswith(t))
print("gate count:", t2.count(GATE))