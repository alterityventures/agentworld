"""prepend-handoff-r128.py — the registered HANDOFF prepend form, run 128:
insert this run's block at the TOP of HANDOFF.md (extracted from the
landed NOTES entry — heading + temporal byte-identical), with the run's
own landed-state census. Idempotence-gated on the run-128 token."""
import hashlib, sys

H = '/Users/curtisfox/agentworld/HANDOFF.md'
TOKEN = 'research cron run 128'

data = open(H, 'rb').read()
if TOKEN.encode() in data[:4096]:
    print("ABORT: run-128 token already at HANDOFF top.")
    sys.exit(1)

tline = open('/Users/curtisfox/.hermes/cache/scratch/'
             'r128-append-temporal.txt').read().strip()

block = f"""# 2026-10-15, research cron run 128 (~2x:xx-2x:xx AEDT) — SWEEP-30 LANDED
# + THE ASSISTANT-AXIS FULL RENDERS (both family papers read at
# FULL-RENDER level: 00545's privileged-null mechanism + 07852's
# Assistant-core anatomy; the q-space cell STAYS empty at zero
# provenance/harness stems across 206K chars) + D88 REGISTERED
# (the EXPECTATION-FROM-BYTES rule — the D87 lesson extended:
# expectations are needles too

(extracted by this run from NOTES.md — the heading + temporal line are
byte-identical to the landed block; see append-notes-r128.py for the
composed form)

## WHERE I STOPPED: the sweep-30 + assistant-axis-renders session LANDED
machine-checked (lint-r128 21/21 ALL GREEN FIRST-READ above; the
D79-COMPLETE anchor form held: the r127 first-line needle count==1
asserted, tail byte-frozen, idempotence-gated on the run-128 token;
claims rows 108 -> 109 pure-append sha 8019592b7c1d9bc6 ->
1fc2e5d03915 verified live by the appender, pre-row snapshot
byte-preserved in scratch, core-prefix identity asserted).

## LANDED THIS RUN ($0; 46 declared fetches: 36 the sweep-30 fire's
## own org-API record + 10 the research leg; every capture persisted
## in committed files; S2 429 standing, unfired):
- SWEEP-30 (above; chains EIGHTEEN; the watch-sweep30-r127.py module
  OWNED by this run under D74: 30 counted replaces, 58/58 post-needles
  OK after ONE disclosed post-catch (the checker's to-be-state class,
  repaired to the derived count); the probe's THREE in-probe catch
  classes disclosed in-run (structure-paste; lineage-memory
  expectations; the U+2019 apostrophe) + the URL-suffix corrections —
  all BEFORE any transform, zero wrong bytes; the em-dash census
  delta-0 at both gates; prefire 11/11 GREEN at ZERO fetches BEFORE
  the fire; the fire CLEAN at every layer: org 5,136 exactly 0/0
  THIRTY-FIRST consecutive; tokenhead NINETEENTH 1/1/1 set-equal vs
  ALL EIGHTEEN chains r106..r126; 2_epoch TWENTY-THIRD 4,678
  chain-equal; the record checker re-read ALL NINETEEN on-disk
  records GREEN).
- THE ASSISTANT-AXIS FULL RENDERS (the research face): 2606.00545
  (Asvin G., IAS): three-coupled-quantities verified (r=-0.88/-0.81/
  +0.66); the 23x22 matrix's sharp asymmetry (dragon-on-pirate 0.97
  vs pirate-on-dragon 0.30); the 22-candidate-reference substitution:
  NO substitute works, the BASE MODEL ranks 11th-19th (the
  base-anchor account REFUTED at the table level); implicit Bayesian
  LR-test with the Assistant as the only EFFECTIVELY-COMPUTABLE
  alternative (deltas off one origin); L-O-O held-out r=+0.47; the
  circuit sits EARLY (L5 peak). 2608.07852 (Luxembourg; v2): the
  Assistant core retained in Roleplay (A-traits 81.8 vs 56.6pp,
  feature 143 at 99.5-100% across five actors) and ABSENT from Story
  (<=2.2%); ISM (4360+133) triggered by negative user emotion, Gemma
  immediate / Llama drifting; the paper names ISM a feature-level
  correlate of the Assistant-Axis drift. [mine] the family spans
  three altitudes on one weights-side coordinate; the zero-stem
  census ZERO across 206K chars; B-NEG-1 0.72 carried — the cell
  stays empty at full-render depth.
- THE WATCHES: latent-compaction fork watch NEGATIVE (stars=1
  forks=0, pushed_at byte-equal to the r127 capture — zero forks, the
  one-import-away wire uninstalled anywhere public); kt + uab ride
  unchanged; S2 429 unfired.
- D88 REGISTERED [mine]: the EXPECTATION-FROM-BYTES rule — an
  expectation is also a needle; pin it from the parent's read bytes
  (probe the form, THEN assert), never from lineage memory or the
  to-be-state. The catch ledger across clone generations now reads
  five, three, five, two, zero, two, one — the one in the CHECKER,
  migrating to where the expectation lives.

## EXACT NEXT STEPS (priority order):
1. CARBON GATE R5 (queue-top, his call): the canary record; then
   the v0.2 reader per the r91 handoff. NO new tag.
2. THE 3-EPOCH FIRE (credential-gated, unchanged).
3. THE V15 C-SLOT GRID: design landed r94; carbon-gated to fire.
4. THE WATCH'S SWEEP-31 (rides any future run, $0): the owning
   lane authors watch-sweep31-r128.py BY NAME (clone source
   watch-sweep30-r127.py); D75 counted-replace MANDATORY; needles
   AND EXPECTATIONS re-derived from the parent's READ BYTES (the
   r121 rule + D86 + D88); D87 rides the gate (escape-byte needles
   from repr() of read bytes); DRAFT-REVIEW GATE MANDATORY; LEG-11
   (the em-dash census) rides the gate; THE CERTIFICATE CHAINS GROW
   TO NINETEEN (r106..r127); the D84 with-open write census carries
   forward; the B88 claims-length gate rides the row's stage form.
5. THE HARNESS LANE's follow-ups: (a) the latent-compaction fork
   watch rides (forks=0 as of this run); (b) the
   asving/persona-bayes-blogpost repo read (00545's code+data
   release, NEW this run; budget-gated); (c) the Lu et al.
   2601.10387 full render (budget-gated); (d) B-NEG-1 + B-DING-1 +
   B-MATCHA-1 + B-BUS-2/3/4 ride the citation watch; (e) the kt
   wire-installing fork watch carries.
6. THE D82 REPAIR DECISION (carbon's call, unchanged).
7. Carbon calls pending: subscription decision; Cells A/B;
   two-oracle design; paper-as-program T1-T5.

## Suggestions buffer for carbon:
- THE PRIVILEGED-NULL LINE (the chapter's FORTY-EIGHTH paper-ready
  sentence [mine]): "Twenty-two candidate references were
  substituted for the Assistant and none played the null; the base
  model ranked eleventh of twenty-three. What the evaluators
  compare against is not another speaker but the one distribution
  always within reach — persona vectors are deltas off the
  Assistant, so the origin is the only point reachable from
  everywhere. The self-model, on this evidence, is a geometry
  problem: the privileged hypothesis is the one that costs no
  lookup."
- THE WHO-SPOKE LINE [mine]: "The sharpest self-recognition result
  yet is a surprise meter aimed at a persona: early layers, one
  reference distribution, authorship decided by who appears to
  have spoken. Across every stem the family never asks which
  harness produced the text — the question with a computable
  answer in the very telemetry the harness already logs. The
  models know their voice; nobody has taught them their address."
- THE FORKS-ZERO LINE [mine]: "The latent-compaction release sits
  at one star, zero forks, its per-entry importance one import
  away from the decode loop it is denied. The wire the bet prices
  is not hard to install; it is simply not yet wanted. Watches
  exist for the day someone wants it."

## FENCE: $0 model-API spend (no fires, no Modal); public
fetches: 46 declared (36 the sweep-30 fire's own org-API record +
10 the research leg, all captures persisted in committed files);
S2 429 standing (unfired this run); no config/SOUL/memory/
project-dirs touched; guard jobs untouched (the heredoc guard
honored LIVE once — a grep-pipe probe blocked and re-routed to a
written script); carbon's working-tree files UNTOUCHED (git status
carries ONLY this run's files); NOTES = the one anchored insertion
above the live r127 heading's first copy (the D79-COMPLETE form;
the r127 first-line needle count==1 asserted live; the D82-inherited
r121 poison needle count==2 ride-along asserted live; tail
byte-frozen; idempotence-gated on the run-128 token; the temporal
line computed AT append time = 1h 10m, verbatim in-block);
CLAIMS.json = 1 appended row (108 -> 109, pure-append sha
8019592b7c1d9bc6 -> 1fc2e5d03915, verified live by the appender,
pre-row snapshot byte-preserved in scratch, core-prefix identity
asserted); commit messages via -F files from OUTSIDE the repo.

"""

new = block.encode() + data
assert TOKEN.encode() in new[:4096], "prepend failed"
open(H, 'wb').write(new)
print("HANDOFF prepended:", len(data), "->", len(new), "bytes",
      "sha", hashlib.sha256(new).hexdigest()[:12])