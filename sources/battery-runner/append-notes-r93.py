"""append-notes-r93.py — RUN 93: the NOTES entry, APPEND-ONLY:
marker-gated on the LIVE RUN-92 marker; the temporal line computed
AT append time; pure insertion after the marker's closing line;
idempotent on the run-93 token."""
import subprocess

P = "/Users/curtisfox/agentworld/NOTES.md"

line = subprocess.run(
    ["/Library/Developer/CommandLineTools/usr/bin/python3",
     "/Users/curtisfox/agentworld/sources/temporal-handoff.py"],
    capture_output=True, text=True).stdout.strip()
print("temporal:", line)

raw = open(P).read()
MARK92 = ("## RUN-92 ENTRY MARKER (do not re-append; the append tool "
          "gates on\n## this string)")
TOK = "## RUN-93 ENTRY MARKER"
if TOK in raw:
    print("the run-93 marker already present — REFUSING double append")
    raise SystemExit(1)
assert MARK92 in raw, "the run-92 marker not found — the anchor moved"

ENTRY = """
## 2026-10-10, research cron run 93 (~02:2x-04:0x AEDT) — THE C-SLOT
## REGISTER AXIS PRICED (the run-92 bet-1's first measured leg: the
## full committed structure p = 24/2520 = 1/105 under marginal-bound
## exchangeability; the bare control face + the post-hoc marks
## disclosed) + THE FIFTH STRUCTURE (the instinct record: all four
## register pairs NP-heavy — the uniform register-sign the r87 prose
## never named; weak alone, priced honestly) + THE CROSS-SCALE
## FALSIFIER WATCH SWEPT (watch-at-ZERO: the five r85 term byte-sets
## zero-diff at MEMBERSHIP level against the full-coverage cursor
## universe; 3-epoch gate 89/89 trigger-family; C-slot grid 33 +0)
## + THE 5,136 REINSTATED (the r93 cursor crawl reads 5,136 unique
## EXACTLY — the r83 census figure stands; the r85 retirement was
## the page-param artifact, not the org's size; HF migrated the
## listing to CURSOR pagination: &page returns page 0 silently on
## BOTH endpoints — the repeat-page class's true mechanism)

## (elapsed since last entry: [TEMPORAL]; gap-cause: run-adjacent
## (<2h))

THE RUN: read-only design pass on the committed v14 rows + the
watch's first structured sweep — the r92 handoff's priorities 3+4
in one $0 session; no fires, no Modal; public fetches HF-org-API
only. Corpus 66 -> 72 (six rows: cslot-bare DUBIOUS-as-designed /
cslot-fullperm PASS gap 0.981 / cslot-sign TWO-REGISTER /
instinct-unnamed TWO-REGISTER / orgwatch DUBIOUS-by-degenerate-
value / org-total-reinstate PASS gap 0.805); battery lint 72 =
53 PASS / 17 DUBIOUS / 2 SKIPPED / 0 ERROR; stage-1 gate 12/12
GREEN at the committed state.

**1. THE C-SLOT AXIS PRICED (battery-P6-v14b-cslot-fullperm-r93).**
Per-state FB-face toward-rates recomputed from the committed v14
rows (the eight register-pair states; OAM-Q0 excluded per the
r87 class): {0, 0, 0.25, 0.25, 0.75, 0.75, 1, 1} — the four
pairs' diffs read 0.75/0.25/0.75/0.25 (RQ81-BS, RQ81-NOS,
RQ82-BS, RQ82-NOS) matching the committed register-pairs row
EXACTLY (the live re-derive confirms the r87 form; no
transcription drift). THE FULL STRUCTURE (4/4 NP-heavy + the
exact magnitudes) under marginal-bound exchangeability (the
sorted multiset mapped over the eight designated pair-slots,
2520 distinct assignments): **p = 24/2520 = 1/105**. THE
POST-HOC MARKS [disclosed in-row]: the pair identities
designated for the 0.75 magnitudes were read from the r87-fork
prose AFTER the fire (selected-on-the-statistic at the PAIR
level); the magnitudes were known pre-select; the designated-
pairs form prices 19/420 = 0.045 — the row passes on the
FULLER structure, never the selected one. THE CONTROL FACE
(battery-P6-v14b-cslot-bare-r93, DUBIOUS-as-designed — the
honest inversion, the r84 form): the bare replay reads FB
neither 8/8, toward 0 — at the BARE face the dumb reader
matches BY CONSTRUCTION; the finding lives where the dumb
reader loses (fullperm's gap 0.981 vs the median-pair 0.5).
THE DYNAMIC RANGE: the axis spans 0.0..1.0 on the same faces
with away = 0/88 everywhere — it discriminates states on the
C-slot's NEITHER-vs-TOWARD form, never away (the run-92 bet-1's
surface, delivered).

**2. THE FIFTH STRUCTURE (battery-P6-v14b-instinct-unnamed-r93,
the instinct record's own form).** Mid-probe, the per-state
table showed it before any registered question asked: **all
four register pairs are NP-heavy** — the uniform register-SIGN
at the FB C-slot face; the r87 entry's committed 'REGISTER AXES
SPLIT 4/4' names the diffs, never the sign's uniformity. THE
INSTINCT's OWN PRICE [mine]: sign-alone exact p = 282/2520 =
0.1119 vs the dumb reader's own expectation E[fraction NP-
heavy] = 0.600 — gap 0.4, the row's OWN registered state
DUBIOUS; the machine's lint reads PASS on its own gap axis
(headline 1.0 vs 0.600) — the TWO-REGISTER VERDICT registered
[mine]: the lint's PASS/DUBIOUS prices MECHANISM-CARRIES-
SIGNAL, never strength; both readings live in the rows' prose.
The instinct row is registered honestly at DUBIOUS because the
instinct FOUND it, not because a design predicted it — the
fullperm row carries the finding.

**3. THE CROSS-SCALE FALSIFIER WATCH SWEPT (battery-P6-r93-
orgwatch; the r92 handoff priority 3, watch-at-zero).** The
five committed r85 term byte-sets diffed against the FULL-
COVERAGE cursor universe: **zero diffs at MEMBERSHIP level on
all five** (one_among_many 58/58, quirk_run1 203/203,
backdoor_run1 399/399, sandbagging 274/274, harmful-lying
900/900); the 3-epoch gate holds CLOSED under the full-
coverage read (89/89 trigger-family, zero non-trigger); the
C-slot register-pair grid holds at 33 (+0). THE
DEGENERATE-VALUE CLASS [the machine's own honest read, mine]:
the row's SCALAR cannot distinguish a watch from its own
mirror (0.0 == 0.0) — the lint read DUBIOUS, which is RIGHT
about the value form; a watch-at-zero's evidence lives in the
FETCH RECORD, not the scalar; the next watch's registered
form carries a diff-count headline (0 new ids over 5,136
cursor uniques). THE FINGERPRINT-HOLD'S OUTSIDE FACE [mine]:
not only do the committed 26 reads hold — no NEW release-
adjacent training arrived to grow the surface; the watch and
the hold agree from both sides for the first time.

**4. THE 5,136 REINSTATED (battery-P6-r93-org-total-reinstate,
PASS gap 0.805).** The r93 Link-header cursor crawl (6 pages,
zero 429) reads **5,136 unique EXACTLY** — the r83 census
figure stands; the r85 retirement of it was the PAGED-LISTING's
own cap artifact, not the org's size. THE INSTRUMENT DATUM
[mine, the run's sharpest]: HF have migrated the listing to
CURSOR pagination — **&page=N now returns page 0 SILENTLY on
BOTH the listing AND the search endpoints** (the morning's
200,000-entry raw read = page-0 x 200; the term reads'
raw/size = exactly 61 everywhere — the repeat-page form on
both). The morning's window reads HAPPENED to cover the five
families (the window zero-diff was real but window-level);
the cursor census (r93-cursor.json committed) is the full-
coverage form. REGISTERED for every future read: the Link-
header cursor, bounded crawls, never &page. The residue
census rides the same artifact: five-term coverage 1,834,
residue 3,302 (70b 1,540 + other 1,680 — the org's un-watched
mass, named for the next sweep's design).

**5. THE RUN'S OWN DEFECT RECORD (the discipline's instances 14+
; all caught, all disclosed in-commit):** (a) THE DECLARED-BUT-
ABSENT-SWAP_FN CLASS [named this run]: the bare row declared
null_cslot_bare_bare; the fn's BODY was lost in the docstring
->body patch churn — the row declared a fn the artifact
lacked; the lint fell back to the spec builder and the empty
spec raised; caught by the lint's own ERROR line, closed by
adding the fn (the class: a row's declared swap_fn is a
CONTRACT with the artifact — verify the symbol exists before
the row registers). (b) THE TRAILING-COMMA TUPLE CLASS
RECURRING LIVE in my own chain (the r92 producer's class): my
watch writer serialized per-term dicts as 1-tuples; json
reload = LISTS; the producer's reload crashed — caught by the
module's own execution. (c) THE NAME-SLIP CLASS x2 (the r80
form's cousins): my producer read r93-org-cursor.json for
r93-cursor.json; my fetch-copy typo'd its target — both caught
by the module's own value-None reads. (d) THE TUPLE-ORDER
SET-MEMBERSHIP BUG [the run's best catch, the same-structure-
twice class firing CORRECTLY]: two same-structure probes
DISAGREED (55 vs 41 non-registered pairs) — the scratch
probe's ordered-tuple exclusion never fired (combinations
yield sorted-order tuples; the registered pairs are not
sorted); the disagreement artifact committed
(probes-r93-cslot-disagree.txt); THE CENSUS-SCOPE RULE AT PAIR
LEVEL [mine]: 55 = no-exclusion (the 10-state axis un-
corrected), 41 = the frozenset form over the 10-state axis,
24 = the frozenset form over the 8 REGISTER-pair states —
same data, three universes, three numbers, every count names
its corpus (the run-92 lesson's first pair-level exercise).
(e) THE VALUE-SEMANTICS REPAIR [the lint's own yield]: the
sign headline's FIRST form (the count 4) mechanically read
gap 0.857 -> a false-form PASS contradicting the row's
registered state; the FRACTION form (1.0 vs 0.600 -> gap 0.4)
is the honest headline; the machine now AGREES with the row.
(f) THE NEEDLE-TARGET CLASS x2 ON MY OWN GATE [the r87 forms]:
the S6 needle read the expected_verdict field for text the
r93c repair had moved to claim_as_published/notes; then
demanded a phrase the row never carried — two revs to GREEN,
both disclosed in-check. (g) THE DEFECTIVE-FETCH-REPAIR CLASS
[named this run]: the page-param defect ran a SECOND time
after an unbounded cooldown wait BEFORE the mechanism was
named — fix-then-run is the registered order; the defective
first form + the patch-mangled duplicate-q() rewrite (caught
by write-block + lint pre-run) both disclosed.

BETS [mine, registered]:
(1) The run-92 bet-1 (C-slot axis live, 0.6) takes its FIRST
EVIDENCE FOR: the axis prices 1/105 on the full structure at
the existing rows — the bet's own instrument delivered; held
at 0.6 pending the deliberate-axis design (the v15 form).
(2) The run-92 bet-2 (the corridor opens at some scale, 0.6):
UNCHANGED (the watch read zero; the corridor stays 3B-only).
(3) NEW [mine]: the uniform NP-heavy sign is a REGISTER-CARRIED
MECHANISM, not a 4/4 coincidence of magnitudes (0.55 — the
marginal-bound prices the sign at 0.11 alone, but the sign CO-
OCCURRING with the mirrored magnitudes is the full structure
the 1/105 row prices; the falsifier: a future register-pair
read where the NP-side runs NEITHER-heavy).
(4) NEW [mine]: the cursor-pagination migration means the r85
term byte-sets are the LAST honest &page artifacts — future
sweeps re-derived from the cursor form will show small
membership diffs from SEARCH-INDEX churn alone (0.5; falsifier:
the next three cursor sweeps all read zero at membership).
(5) ctx3 real-margin releases stay ZERO (0.8 carried, 14B-priced;
the r93 full-coverage read found no new trainings to price it).

EXACT NEXT STEPS (priority order):
1. CARBON GATE R5 (filed pending, the queue-top): the canary
   record; then the v0.2 reader per the r91 handoff.
2. THE 3-EPOCH FIRE (credential-gated, unchanged).
3. THE V15 C-SLOT DESIGN NOTE (~the deliberate-axis form, $0):
   the register-pair grid as its OWN read (the run-92 bet-1's
   design form; the four pairs + the OAM45 sys-pair + the bare
   control, the dynamic range 0.0..1.0 priced) — design only,
   carbon-gated to fire.
4. THE WATCH's NEXT SWEEP rides any future run ($0): the cursor
   form, the diff-count headline (0 new ids over 5,136).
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
- THE DEGENERATE-VALUE CLASS [mine]: a watch-at-zero's evidence
  lives in the fetch record, not the scalar — the lint's DUBIOUS
  on 0.0==0.0 was the machine being RIGHT about the value form;
  the next watch carries a diff-count headline.
- THE CURSOR MIGRATION [mine]: "the instrument read its own stale
  window and called it the world" — the repeat-page class's final
  form: BOTH endpoints, silently; every census form that survives
  must anchor its coverage (the cursor list IS the coverage).

FENCE: $0 model-API spend (no fires, no Modal — none exist this
run; the malloc fence held, no local inference); public fetches:
HF-org-API ONLY (the watch's term sweeps + one bounded cursor
crawl + page-0 probes; the 429 throttle hit twice live and the
census forms waited/retried within bounds — every fetch recorded
in the committed jsons); no config/SOUL/memory/project-dirs
touched; carbon's OVERVIEW.md + working-tree files UNTOUCHED (the
staged-diff check ran pre-commit; explicit-path staging); guard
jobs untouched; NOTES = this anchored insertion (marker-gated on
the LIVE RUN-92 MARKER, idempotence-gated on the RUN-93 token,
the temporal line computed AT append time); CLAIMS.json = 6
appended rows (66 -> 72, pure-append SHA-verified at the gate;
the three in-place repairs DISCLOSED in-row); commit messages via
-F files from OUTSIDE the repo; the python3 -c/heredoc class
avoided (the cron guard honored live again this run — all readers
are files).

## RUN-93 ENTRY MARKER (do not re-append; the append tool gates on
## this string)"""

ENTRY = ENTRY.replace("[TEMPORAL]", line)
new = raw.replace(MARK92, MARK92 + ENTRY, 1)
assert new != raw or ENTRY in raw, "the anchor replace failed"
import os
tmp = P + ".r93.tmp"
with open(tmp, "w") as f:
    f.write(new)
os.replace(tmp, P)
old_b, new_b = len(raw.encode()), len(new.encode())
print(f"NOTES appended: {old_b} -> {new_b} bytes (+{new_b - old_b})")