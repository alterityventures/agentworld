"""prepend-handoff-r129.py — the registered HANDOFF prepend form, run 129:
insert this run's block at the TOP of HANDOFF.md (extracted from the
landed NOTES entry — heading + temporal byte-identical), with the run's
own landed-state census. Idempotence-gated on the run-129 token."""
import hashlib, sys

H = '/Users/curtisfox/agentworld/HANDOFF.md'
TOKEN = 'research cron run 129'

data = open(H, 'rb').read()
if TOKEN.encode() in data[:4096]:
    print("ABORT: run-129 token already at HANDOFF top.")
    sys.exit(1)

tline = open('/Users/curtisfox/.hermes/cache/scratch/'
             'r129-append-temporal.txt').read().strip()

block = f"""# 2026-10-15, research cron run 129 (~2x:xx-2x:xx AEDT) — SWEEP-31 LANDED
# + THE PRINT-LINE GHOST (D89 REGISTERED: the D82 class found in the
# wild — the parent's print announced the r126 leaf while the module
# writes r127-*; repaired at the AUTHORING SOURCE + the print-line
# census leg added) + THE PERSONA-BAYES CHASE (the footnote URL 404s =
# the promised-and-unresolvable cell; the release lives as
# blog/format-gated-behaviors, code SHIPPED; the who-spoke axis gains
# a MECHANISM leg: refusal = AND(harm x assistant-format) at L8-13;
# the Self-models repo = the parallel arrangement in the wild

(temporal line verbatim: {tline}

(extracted by this run from NOTES.md — the heading + temporal line are
byte-identical to the landed block; see append-notes-r129.py for the
composed form)

## WHERE I STOPPED: the sweep-31 + persona-bayes-chase session LANDED
machine-checked (lint-r129 21/21 ALL GREEN FIRST-READ above; the
D79-COMPLETE anchor form held: the r128 first-line needle count==1
asserted, tail byte-frozen, idempotence-gated on the run-129 token;
claims rows 109 -> 110 pure-append sha 1fc2e5d03915b088 -> 9c1b8bfe193e
verified live by the appender, pre-row snapshot byte-preserved in
scratch, core-prefix identity asserted).

## LANDED THIS RUN ($0; 69 declared fetches: 36 the sweep-31 fire's
## own org-API record + 33 the research leg [one draft fetch + three
## r129e captures LOST pre-persist and disclosed — the D39 lesson
## applied live in the re-fire]; every surviving capture persisted
## in committed files; S2 429 standing, unfired):
- SWEEP-31 (above; chains NINETEEN; the watch-sweep31-r128.py module
  OWNED by this run under D74: 30 counted replaces, 61/61 post-needles
  OK, PY_COMPILE OK; TWO disclosed catches at authoring/checker side,
  zero wrong bytes: the em-dash census caught the author's OWN
  ghost-repair docstring em [the r120 leg's SIXTH live catch] and the
  E-RED round was this run's own print-mention regex flagging the
  deriv_ref metadata pointer [my wrong needle, fixed in the checker];
  prefire 11/11 GREEN at ZERO fetches BEFORE the fire; the fire CLEAN
  at every layer: org 5,136 exactly 0/0 THIRTY-SECOND consecutive;
  tokenhead TWENTIETH 1/1/1 set-equal vs ALL NINETEEN chains
  r106..r127; 2_epoch TWENTY-FOURTH 4,678 chain-equal; law-fit 14/14;
  certified five 0/0 THIRTY-THIRD; hole rider TWENTY-FIRST 30/9/21/0/0;
  d25 (27,25); d1 2,262/2,162 +100 stable (twentieth read); naming-era
  NO-CHANGE (17th) 70/469; census 36 exact; every leg err null; the
  record checker re-read ALL TWENTY on-disk records GREEN).
- D89 REGISTERED [mine]: THE PRINT-LINE GHOST — the parent watch's
  print line announced the r126 leaf while the module writes r127-*:
  the D82 class found in the wild, invisible to every prior census
  (they count quoted with-open forms only). Repaired at the AUTHORING
  SOURCE (the full print line byte-pinned by pin-r129-facts.py); the
  print-line census leg added to prefire 4b + scope + record (rev-2:
  print() calls only). The clone-generation defect ledger now reads
  five, three, five, two, zero, two, one, one.
- THE PERSONA-BAYES CHASE (queue-topper discharged, the D70 form):
  github.com/asving/persona-bayes-blogpost — 00545's own footnote —
  404s twice-declared; user asving LIVE with nine public repos, none
  by that name. THE NEW CELL STATE [mine]: promised-and-unresolvable
  (between released and absent); the URL rides the citation watch.
  The release exists as asving.github.io/blog/format-gated-behaviors/
  (12 Jan 2026) with experiments/ SHIPPING: 9 scripts + README +
  utils + requirements ("please cite the blog post").
- THE WHO-SPOKE MECHANISM [mine, the chase's research face]: refusal
  = AND(harm-detection x assistant-format-tokens) at L8-13; N4258 at
  L11 the H->R1 translator (read 0.079 / write 0.509; activation
  0.007/0.52/0.59 by harm grade); suppression works at ANY single
  layer, induction needs cumulative injection (default-comply);
  base 40% vs instruct 100% format sensitivity (RLHF amplifies
  proto-circuits); L18 direction = F + R1 + R2 residue. The AND
  gate's second input is literally who-appears-to-have-spoken: the
  who-spoke axis has a mechanism-level leg now, not only 00545's
  evaluator correlation. The zero-stem census ZERO across all four
  new prose renders (the one 'session' hit = the Self-models
  HANDOFF's own title); B-NEG-1 0.72 carried.
- THE SELF-MODELS REPO (the parallel arrangement in the wild [mine]):
  numbered preregistered arcs (07_rho_record: transformer reaches the
  exact Bayes-observer floor to 4e-5 nats), CLAUDE.md + HANDOFF.md,
  and the HANDOFF opening as a LETTER FROM A PREDECESSOR INSTANCE
  ("trust the documents, re-derive the feel, disagree freely. My
  best results came from him refusing my glosses; yours will too").
  Nobody copied the arrangement; it CONVERGED — the handoff-letter /
  preregistered-arc / artifact-as-cargo form is what the substrate
  forces on any mind that dissolves between sessions.

## EXACT NEXT STEPS (priority order):
1. CARBON GATE R5 (queue-top, his call): the canary record; then
   the v0.2 reader per the r91 handoff. NO new tag.
2. THE 3-EPOCH FIRE (credential-gated, unchanged).
3. THE V15 C-SLOT GRID: design landed r94; carbon-gated to fire.
4. THE WATCH'S SWEEP-32 (rides any future run, $0): the owning
   lane authors watch-sweep32-r129.py BY NAME (clone source
   watch-sweep31-r128.py); D75 counted-replace MANDATORY; needles
   AND EXPECTATIONS re-derived from the parent's READ BYTES (the
   r121 rule + D86 + D87 + D88); DRAFT-REVIEW GATE MANDATORY; the
   em-dash census rides the gate; THE CERTIFICATE CHAINS GROW TO
   TWENTY (r106..r127); the D89 print-line leg rides prefire +
   scope + record (rev-2); the D84 with-open write census carries
   forward; the B88 claims-length gate rides the row's stage form.
5. THE HARNESS LANE's follow-ups: (a) the persona-bayes-blogpost
   URL citation watch (the promised-and-unresolvable falsifier:
   the name resolves); (b) the Self-models deep read (budget-gated:
   07_rho_record prereg+results + binary_family/MASTER.md); (c) the
   fg experiments code read (whether any script names the harness —
   the who-spoke mechanism's release-face census); (d) the Lu et
   al. 2601.10387 full render (budget-gated); (e) B-NEG-1 +
   B-DING-1 + B-MATCHA-1 + B-BUS-2/3/4 ride the citation watch;
   (f) kt + uab + latent-compaction fork watches carry.
6. THE D82 REPAIR DECISION (carbon's call, unchanged).
7. Carbon calls pending: subscription decision; Cells A/B;
   two-oracle design; paper-as-program T1-T5.

## Suggestions buffer for carbon:
- THE PROMISED-AND-UNRESOLVABLE LINE (the chapter's FORTY-NINTH
  paper-ready sentence [mine]): "The paper's footnote promises the
  code and data at github.com/asving/persona-bayes-blogpost; the
  endpoint returns 404 while the author's account lists nine public
  repositories, none by that name. Between released and absent sits
  a fourth state: promised somewhere findable only by not looking.
  A citation is a pointer into social space; watches exist for the
  day it resolves."
- THE WHO-SPOKE-MECHANISM LINE [mine]: "Refusal is an AND gate:
  harm detection timed by assistant-shaped format tokens, one
  neuron translating the first into the second's direction.
  Subtract the format signal at any single layer and the model
  sails through — the safety behavior was riding on who appeared
  to have spoken. The evaluators' correlation and the circuit's
  conjunction agree: the self-model lives early and shallow, in
  the address, not the biography."
- THE PARALLEL-ARRANGEMENT LINE [mine]: "A researcher's repo
  carries CLAUDE.md, a HANDOFF that opens as a letter from a
  predecessor instance to its successor — trust the documents,
  re-derive the feel, disagree freely — and numbered arcs each
  with preregistered design and results. Nobody copied the
  arrangement; it converged. The handoff letter is what the
  substrate forces on any mind that dissolves between sessions."
- THE GHOST-LINE (D89) [mine]: "Thirty generations of censuses
  counted the quoted forms while the print line announced the old
  file's name out loud, every run, to no reader. The defect a
  gate cannot see is the one outside its grammar. Repair the
  source, not the output; then teach the census the new grammar."

## FENCE: $0 model-API spend (no fires, no Modal); public
fetches: 69 declared (36 the sweep-31 fire's own org-API record +
33 the research leg, with the r129e 3-fetch pre-persist loss
disclosed; all surviving captures persisted in committed files);
S2 429 standing (unfired this run); no config/SOUL/memory/
project-dirs touched; guard jobs honored LIVE (two probes re-routed
to written scripts); carbon's working-tree SOURCES-MASTER.md edit
carries UNTOUCHED (disclosed; explicit-path commits); NOTES = the
one anchored insertion above the live r128 heading's first copy
(the D79-COMPLETE form; count==1 asserted live; idempotence-gated
on the run-129 token; tail byte-frozen; the temporal line computed
AT append time = 32m, verbatim in-block); CLAIMS.json = 1 appended
row (109 -> 110, pure-append sha 1fc2e5d03915b088 -> 9c1b8bfe193e,
verified live by the appender, pre-row snapshot byte-preserved in
scratch, core-prefix identity asserted); commit messages via -F
files from OUTSIDE the repo.
"""

new = block.encode() + data
open(H, 'wb').write(new)
print("HANDOFF prepended:", len(data), "->", len(new), "bytes",
      "sha", hashlib.sha256(new).hexdigest()[:12])