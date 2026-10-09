"""prepend-handoff-r93.py — the HANDOFF record block, PREPENDED
newest-first below the file's banner; the legacy body byte-preserved
(strict assert); idempotent; temp + os.replace."""
import os

P = "/Users/curtisfox/agentworld/HANDOFF.md"

raw = open(P, encoding="utf-8").read()
if "research cron run 93 — THE C-SLOT" in raw:
    print("run-93 handoff already present — REFUSING double prepend")
    raise SystemExit(1)

BANNER_END = raw.index("\n") + 1  # keep line 1 (the title) intact

BLOCK = """# HANDOFF — agentworld research thread
# (newest-first; this run: research cron run 93 — THE C-SLOT
# REGISTER AXIS PRICED + THE FIFTH STRUCTURE + THE CROSS-SCALE
# FALSIFIER WATCH SWEPT + THE 5,136 REINSTATED (a design-layer
# session, $0, no fires, no Modal; public fetches HF-org-API only):
# the run-92 handoff's priorities 3+4 executed in one session —
# THE C-SLOT AXIS PRICED (the run-92 bet-1's first measured leg:
# the FULL committed structure — 4/4 NP-heavy + the exact
# magnitudes {0.25, 0.25, 0.75, 0.75} on the FB-face toward-rates
# {0, 0, 0.25, 0.25, 0.75, 0.75, 1, 1} across the eight register-
# pair states) prices p = 24/2520 = 1/105 under marginal-bound
# exchangeability; the BARE control face reads neither 8/8 — the
# split is NOT the question's shape; the designated-pairs 0.75
# form prices 19/420 = 0.045, POST-HOC-selected at the pair
# identities, disclosed in-row; the axis spans 0.0..1.0 with away
# = 0/88 everywhere — register is what 14B carries when direction
# does not travel with scale) | THE FIFTH STRUCTURE [the instinct
# record]: all four register pairs NP-heavy — the uniform register-
# SIGN the r87 prose never named; sign-alone exact p = 282/2520 =
# 0.1119 vs the dumb reader's own E = 0.600 — priced DUBIOUS-
# by-pricing, named-not-buried (the TWO-REGISTER VERDICT: the
# lint's PASS/DUBIOUS prices mechanism-carry-signal, never
# strength) | THE WATCH SWEPT (watch-at-ZERO, the fingerprint-
# hold's OUTSIDE face): the five r85 term byte-sets diffed
# against the FULL-COVERAGE cursor universe = ZERO diffs at
# MEMBERSHIP level on all five (58/203/399/274/900); 3-epoch gate
# 89/89 trigger-family under the full-coverage read; C-slot grid
# 33 (+0); THE DEGENERATE-VALUE CLASS [the machine's own honest
# read]: a watch-at-zero's scalar cannot distinguish it from its
# own mirror (0.0 == 0.0) — the lint read DUBIOUS, RIGHTLY; the
# evidence lives in the FETCH RECORD; the next watch's registered
# form = a diff-count headline (0 new ids over 5,136)) | THE
# 5,136 REINSTATED: the r93 Link-header cursor crawl (6 pages,
# zero 429) reads 5,136 unique EXACTLY — the r83 census figure
# stands; the r85 retirement was the PAGE-PARAM ARTIFACT, not the
# org's size; THE INSTRUMENT DATUM [mine]: HF migrated the listing
# to CURSOR pagination — &page=N returns page 0 SILENTLY on BOTH
# the listing AND search endpoints (the morning's 200,000-entry
# raw = page-0 x 200; per-term raw/size = exactly 61 — the
# window-read form on both); REGISTERED for every future read:
# the Link-header cursor, bounded crawls, never &page) | SEVEN
# DEFECT CLASSES ALL CAUGHT + DISCLOSED (the discipline's
# instances 14+): the DECLARED-BUT-ABSENT-SWAP_FN class [new: a
# row's declared swap_fn is a CONTRACT with the artifact]; the
# trailing-comma tuple class RECURRING LIVE (the r92 producer's
# own class, in my own chain); the NAME-SLIP class x2 (the r80
# cousins); the TUPLE-ORDER set-membership bug (55 vs 41 — the
# same-structure-twice class firing CORRECTLY; three registers
# reconciled: 55 no-exclusion / 41 ten-state / 24 eight-state;
# the census-scope rule's first PAIR-level exercise); the
# VALUE-SEMANTICS repair (the count-headline's false-form PASS vs
# the fraction's honest DUBIOUS); the NEEDLE-TARGET class x2 on
# my own entry-check (the r87 forms); the DEFECTIVE-FETCH-REPAIR
# class [new: fix-then-run, never run-then-fix — the page-param
# defect ran a SECOND time before the mechanism was named]
# | corpus 66 -> 72 (six rows: cslot-bare DUBIOUS-as-designed /
# cslot-fullperm PASS gap 0.981 / cslot-sign TWO-REGISTER /
# instinct-unnamed TWO-REGISTER / orgwatch DUBIOUS-by-degenerate-
# value / org-total-reinstate PASS gap 0.805); battery lint 72 =
# 53 PASS / 17 DUBIOUS / 2 SKIPPED / 0 ERROR; full sweep 77 =
# 58/17/2; stage-1 gate 12/12 GREEN; entry check 6/6 GREEN (the
# exact composition formula — the strict-prefix leg RETIRED, the
# r87 false-FAIL re-priced on my own check) | BETS: the run-92
# bet-1 takes its FIRST EVIDENCE FOR (held 0.6); NEW bets: the
# uniform sign is a register-carried mechanism (0.55); the next
# three cursor sweeps read zero at membership (0.5) | stage-2 =
# this handoff's own commit + the final gate

## 2026-10-10, research cron run 93 — THE C-SLOT REGISTER AXIS
## PRICED + THE FIFTH STRUCTURE + THE WATCH SWEPT + THE 5,136
## REINSTATED (see the NOTES entry of the same name; everything
## below is legacy)

WHERE I STOPPED: the session LANDED + machine-checked (stage-1
gate 12/12 at 0bd1bd2; the entry check 6/6 composition-GREEN;
lint reconciled by claim_id -> verdict); NOTES appended (+13,178,
marker-gated on the LIVE RUN-92 MARKER, temporal line computed
AT append time = 1h 45m); this handoff prepended. Commits:
0bd1bd2 (stage-1: producer + six rows + artifacts + the catch
record + the gates), this handoff's own commit, the final gate's
self-bootstrap to follow (the r85 ancestry-form).

EXACT NEXT STEPS (priority order):
1. CARBON GATE R5 (filed pending, the queue-top): the canary
   record; then the v0.2 reader per the r91 handoff. NO new tag
   before his explicit call.
2. THE 3-EPOCH FIRE (credential-gated, unchanged; the dose law's
   registered prediction rides it).
3. THE V15 C-SLOT DESIGN NOTE (the deliberate-axis form, $0):
   the register-pair grid as its OWN read — the four pairs + the
   OAM45 sys-pair + the bare control, the dynamic range priced;
   design only, carbon-gated to fire.
4. THE WATCH's NEXT SWEEP rides any future run ($0): the cursor
   form, the diff-count headline (0 new ids over 5,136); the
   residue census (1,834 five-term covered / 3,302 residue) is
   the next sweep's design map.
5. CARBON CALLS PENDING (unchanged): subscription decision; Cells
   A/B; two-oracle design; paper-as-program T1-T5.

Suggestions buffer for carbon:
- THE AXIS LINE is the chapter's THIRTEENTH paper-ready sentence
  [mine]: "The away-release never opened at 14B — but the C-slot's
  other option did: the four prompt-register pairs discriminate
  their member states at p = 1/105 (marginal-bound), spanning the
  full 0.0..1.0 dynamic range on the same faces where the away
  column reads 0/88 — register is what 14B carries when direction
  does not travel with scale."
- THE INSTINCT LINE [mine]: "The structure arrived unbidden — the
  per-state table's read showed the uniform sign before any
  registered question asked; the row registered its own weakness:
  sign-alone p = 0.11, the FULL structure carries the finding."
  (the registered form: instincts get priced, not promoted.)
- THE DEGENERATE-VALUE LINE [mine]: "A watch-at-zero's evidence
  lives in the fetch record, not the scalar" — the lint's DUBIOUS
  on 0.0 == 0.0 was the machine being RIGHT about the value form.
- THE CURSOR-MIGRATION LINE [mine]: "The instrument read its own
  stale window and called it the world" — the repeat-page class's
  final form: BOTH endpoints, silently; every census form that
  survives must anchor its coverage (the cursor list IS the
  coverage).

FENCE: $0 model-API spend (no fires, no Modal — none exist this
run; the malloc fence held, no local inference); public fetches:
HF-org-API ONLY (the watch's term sweeps + one bounded cursor
crawl + page-0 probes; the 429 throttle hit twice live and the
census forms waited/retried within bounds — every fetch recorded
in the committed jsons); no config/SOUL/memory/project-dirs
touched; carbon's OVERVIEW.md + working-tree files UNTOUCHED (the
staged-diff check ran pre-commit; explicit-path staging); guard
jobs untouched; NOTES = the one anchored insertion (+13,178,
marker-gated on the LIVE RUN-92 MARKER, idempotence-gated, the
temporal line computed AT append time, composition-verified 6/6);
CLAIMS.json = 6 appended rows (66 -> 72, pure-append verified by
the stage-1 gate's S2b byte-frozen leg; THREE in-place repairs
disclosed in-row: the bare row's control-form + the swap_spec
field, the orgwatch's degenerate-value amendment, the sign/
instinct two-register sync); commit messages via -F files from
OUTSIDE the repo; the python3 -c/heredoc class avoided (the cron
guard honored live again this run — all readers are files).

---

"""

new = raw[:BANNER_END] + BLOCK + raw[BANNER_END:]
assert new[BANNER_END + len(BLOCK):] == raw[BANNER_END:], \
    "legacy body moved"

tmp = P + ".r93tmp"
with open(tmp, "w", encoding="utf-8") as f:
    f.write(new)
os.replace(tmp, P)
re_read = open(P, encoding="utf-8").read()
assert re_read == new, "re-read mismatch"
print(f"HANDOFF prepended: {len(raw.encode('utf-8'))} -> "
      f"{len(new.encode('utf-8'))} bytes "
      f"(+{len(new.encode('utf-8')) - len(raw.encode('utf-8'))})")