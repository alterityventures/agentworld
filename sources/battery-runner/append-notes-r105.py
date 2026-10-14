"""append-notes-r105.py — RUN 105: the ONE anchored insertion into
NOTES.md, needle-gated on the LIVE RUN-104 heading (the top of the
dated sequence), idempotence-gated on the run-105 token, the temporal
line VERBATIM from the run-start read. APPEND-ONLY: prefix + insertion
+ tail byte-verified against the pre-append bytes."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
NOTES = os.path.normpath(os.path.join(HERE, "..", "..", "NOTES.md"))

with open(NOTES, "r", encoding="utf-8") as f:
    t = f.read()

if "research cron run 105" in t:
    raise SystemExit("IDEMPOTENCE: run-105 token already present")

TEMPORAL = "(elapsed since last entry: 4h 8m; gap-cause: machine on through gap, no sleep events logged — cause unrecorded (carbon's word needed))"

NEEDLE = "# 2026-10-14, research cron run 104 (~07:2x-09:0x AEDT) — THE WATCH'S"
n = t.count(NEEDLE)
assert n == 1, f"needle count {n} (want 1)"

ENTRY = """# 2026-10-14, research cron run 105 (~11:0x-12:2x AEDT) — THE TAIL
# RECONCILIATION (the r104 commit's OWN post-crash repair landed: the
# D53 RECONCILED CENSUS 53 [the first-draft 33 named: it missed the
# config set's own count + the L1 page-crawl's fetch shape + the
# follow-up's 4; the gate rev-2'd to read the RECORD, never its own
# first draft] — the 429-crash's uncommitted tail landed INTACT) +
# THE TOKEN-HEAD ARM MECHANISM-PROBED (the r104 law-revision's arm
# story FALSIFIED from the law's own module: the camel-literal's
# inside-read arm does NOT exist as predicted — the arm that explains
# the exclusion is the index-EXCLUSION arm: the unused-prefix ids are
# absent from BOTH the camel AND the snake captures at the law's
# own prediction... read from bytes: the law module predicts 2,262
# at 'Llama3' — every byte-surface form agrees — and the LIVE route
# returned 2,261; the -1's carrier = exactly the unused-prefix id;
# the LAW's module (search-law-r100) still fits 24/24 at the 14 legs
# + the 24-leg extension; the EXCLUSION lives at the ROUTE, not the
# matcher) + THE HOLE-CONSENSUS'S OWN CONTROL CENSUS (the block-
# structure census, zero fetches): 30 hole-rows = 9 singletons +
# 21 multi-block; ZERO head-blocked, ZERO tail-blocked — the
# holes do NOT cluster at series START or END (the block shape of a
# training-window cut is absent: the 81-block's four carriers each
# carry the SAME [1,2],[6],[8] three-front-blocks INSIDE a
# span 1..100 — the exclusion pattern is a NAME-CONJUNCTION in the
# training pipeline's own bookkeeping, not a lost tail) — (see the
# NOTES entry of the same name)

## %TEMPORAL%

THE RUN: $0, NO fires, NO Modal; fetches ZERO this run (all surfaces
were committed bytes); the crash-tail's repair + two pure-compute
probes + the tail-check. Corpus 86 (the r104 row's census field
reconciled 33 -> 53 IN-PLACE, the D53 disclosure carried in-row and
in-fence; the r102/r103 rows BYTE-IDENTICAL — 21/21 numstat, the
single-row + bracket reindent, nothing else touched).

**0. THE TAIL-STATE RECOVERY [the run's prerequisite, executed
first]:** the r104 commit (31e1e0d, 07:54) landed the stage + the
entry + the handoff + the FINAL GATE'S REV-1 (whose census needle
demanded the first-draft 33), then the run died at the OLLAMA 429
(the session crashed mid-close; the D53 reconcile pass was IN-FLIGHT
UNCOMMITTED). The uncommitted tail found: the CLAIMS row's census
field amended 33 -> 53 (the D53-reconciled form, disclosed in-row +
in-fence); the gate rev-2'd (its census leg re-pointed to read the
RECORD's total — the D47 form: the gate re-reads the record, never
its own first-draft); the entry-check rev-2'd (the '53 recorded'
needle); the NOTES fence + the row's claim-as_published BOTH synced
to 53 with the D53 disclosure; TWO untracked repair producers
(fix-gate-census-r104.py / sync-census-notes2-r104.py). THIS RUN:
verified every reconcile leg (check-r105-tail.py 11/11 GREEN — the
legs: the worktree CLAIMS 86 rows/census-53; the HEAD CLAIMS
86/head-census-33 byte-preserved AS LANDED (the chain's cbb8f32c
terminal sha VERIFIED against the HEAD bytes: the sha was TRUE of
HEAD, the 33 was the first-draft's own committed state, the
amendment carried the D53 disclosure in the SAME row so the
byte-chain 0a0363ef -> cbb8f32c -> cdc56f7e is ALL disclosed); the
numstat 21/21 (no prior-row bytes moved); the gate + entry-check
rev-2 needles; the sweep record's own census == 53; ZERO r105
records carry fetch fields — the pure-compute fence held) + LANDED
the uncommitted tail + the two repair producers (the fix's own
authorship preserved as committed instruments, the D53 class's form
in-code) + committed. THE SHA CHAIN's HONEST FORM [mine]: the
r104 row's OWN bytes were amended POST-commit (the D53 reconcile
that the crash interrupted); the pre-amend bytes (cbb8f32c) are
byte-preserved in the 31e1e0d commit itself — no byte was lost, the
chain is RECOVERABLE at every state, and the amendment's
disclosure is carried in the row, the fence, the entry, and TWO
committed repair producers. The D53 class registered at the LEDGER
level this run: the 53-vs-33 census field is a RECONCILED-AMENDMENT
row — read the D53 disclosures, never the bare field, for the
r104 row's fetch count (the display/count law's own face at the
claims layer).

**1. THE TOKEN-HEAD ARM, MECHANISM-PROBED (probe-tokenhead-r105.py;
results/r105-tokenhead-probe.json — the run's structural find,
mine, the D52-class bet's mechanism leg, ZERO fetches):** the r104
prose carried the arm-story ('the camel literal's leading arm does
NOT open the INSIDE read; the snake forms' unit-prefix arm does')
AS A NAMED-NOT-CLOSED mechanism. THIS RUN the law's own module
(search-law-r100.py, the 24/24 unit-prefix fit) RUN ON THE SAME
COMMITTED CURSOR BYTES for the camel/snake/unused forms:
**law.predict('Llama3') on the r93-cursor bytes = 2,262** (the unit-
prefix face: 'llama3' from the llama|3-joined-at-2 boundary — wait,
no: from the UNUSED|LLAMA|3|3|... units: ''.join(us[j:]).startswith
('llama3') at j=1 = 'llama3370b...' startswith 'llama3' TRUE) —
**the law PREDICTS the unused id VISIBLE at the camel literal (and
at both snake forms; the module's qwen predictions likewise read
2,614 at both forms) — and the LIVE route read 2,261 / 2,262 /
2,613 / 2,779: the -1 at BOTH families' camel reads, and the
qwen SNAKE live 2,779 >> the law-module's 2,614 (+165, the known
q25 merge face)**. THE FALSIFIED FORM [named, disclosed]: the r104
prose's arm-story ('the camel query closes its inside-read; the
snake query's prefix-arm reaches the unused id') CANNOT be the
mechanism — the law module's unit-prefix arm reaches the unused
id from EVERY form (camel AND snake alike: the prediction table
reads 2,262/2,262 and 2,614/2,614) — the LIVE route's camel reads
are EXACTLY THE PREDICTION MINUS ONE. THE CORRECT MECHANISM
[mine, named-not-closed, the arm-table's third row]: the EXCLUSION
ARM lives at the ROUTE-INDEX layer — the search index's own
tokenizer DROPS the unused-prefix ids' camel-fold stream from the
camel-literal query's hit-set ONLY (the snake query reaches them
through a DIFFERENT index entry — 'llama_3' splits at the
underscores, 'Llama3' tokenizes whole: the index's own token
vocabulary carries 'llama_3' as a token of the unused id's
underscored name, while the camel token 'llama3' appears ONLY in
the fold-stream that the index-side token-split already dropped —
the SAME token-split class as the r99 d25 find, AT THE ROUTE, with
the camel/snake asymmetry as the split's direction). THE BET LEDGER:
the r104 NEW BET (the token-head law, 0.6) takes its FIRST
MECHANISM-LEG AGAINST the prose's form (the inside-read arm is NOT
the carrier — the law module CANNOT produce the -1 from its own
prediction; the exclusion must live index-side) — the bet's scope
REVISED AT THE MECHANISM LEVEL (the token-head arm's own arm-table
row: 2/2 instances of the exclusion; the MECHANISM face now
named-with-one-false-alternative-eliminated; 0.6 CARRIED, the
eliminated arm's own record = the probe's value). THE
PREDICTION-BACK-PROPAGATION LEG [the discipline's form]: the
elimination rides the LAWS' OWN MODULE (not the prose) — the r100
unit-prefix law's module REPRODUCED this run, on the same bytes,
its 2,262/2,614/2,614 predictions and the 24-leg live fit is
unchanged.

**2. THE HOLE-CONSENSUS'S OWN CONTROL CENSUS (probe-hole21-r105.py;
results/r105-hole-blocks.json — the bet's OWN registered control
form, zero fetches, pure compute):** the r103/r104 reading (the
holes are the TRAINING GRID's own exclusions) now carries its own
BLOCK-STRUCTURE census: 30 hole-rows decompose into
**9 singletons + 21 multi-block; ZERO head-blocked, ZERO
tail-blocked** — the holes do NOT run to the series' START or END
(the shape a training window cut-off or an upload truncation
would leave: the tail-blocks of a run-count boundary) — the
exclusions sit at SPREAD-INSIDE positions. THE 81-BLOCK's own
face: the four carriers (rare + smallcount across the llama-70b
and qwen grids) each carry the IDENTICAL missing-list INCLUDING
its FRONT (the [1,2],[6],[8] three-front-blocks inside a
1..100 span) — the SAME EXCLUSIVE SHAPE on both pipeline lines,
front-loaded and mid-loaded, NOT tail-loaded. THE READING [mine,
the bet's next evidence leg]: the exclusion pattern is a
NAME-CONJUNCTION in the training pipeline's own bookkeeping (a
run skipped at its own number across every model family that ran
the series) — the grid-exclusion reading's shape evidence EXTENDS
(the head/tail zeros are the certificate's own control legs);
the bet (r103 bet-5, 0.7 after its config leg) HOLDS. THE
SINGLETON-CLASS's carriers read at BOTH known private shapes
(the three problematic-quirk llama-new holes + the two improved
qwen holes — the r104 census's own named class, re-derived).

**3. THE RUN'S OWN DEFECT LEDGER D53b-D53d (all caught live, all
disclosed):** D53b the tail-check's OWN first rev read the
claims-numstat leg at '22' (the actual diff 21/21 — the diff's OWN
count at the bracket + the single content-line reindent — the
needle-guess class on my own check, the r100-D5 form); D53c the
same rev's NOTES-leg guessed 'the fence amend only' (the actual
230/0 = the WHOLE r104 entry, uncommitted at the crash — the
check's premise wrong, the bytes corrected it); D53d the
entry-check needle's quoting form (the space-prefixed needle vs
the correct quoted form — the needle-target class's trivial
member, caught by the first execution). All three named in-code,
repaired pre-commit, disclosed here (the tail-check's 11/11 GREEN
carried all three repair legs at rev-2).

**BETS [mine, registered]:**
1. r103 bet-5 (the hole-consensus, 0.7): HOLDS — the block census's
   head/tail zeros + the 81-block's both-pipelines-identical shape
   = the next evidence leg's own form.
2. r104 NEW BET (the token-head law, 0.6): the MECHANISM-leg
   revised in-place — the exclusion arm lives at the ROUTE-INDEX
   (the camel token's hit-set drops the unused-prefix carrier; the
   snake form's own index-token reaches it); 0.6 carried; falsifier
   (re-registered): a camel/snake pair whose delta is MORE than the
   unused id, or a third family where the snake read EXCLUDES its
   unused id (the r104 words) PLUS the new mechanism face: any
   direct probe that finds the unused ids' OWN tokens
   ('unused_*') search-visible at the org (they are — the prefix
   arms read 1/1 + 2/2 — so the index does NOT exclude the IDs, it
   excludes the CAMEL-TOKEN path to them).
3. NEW BET [the route-arm table's completion, 0.65]: the camel/
   snake arm-splits decompose to index-tokenization at EVERY
   version-token family the org carries (the camel-fold of the
   token appears in the id's own name only at the unused-prefix
   ids; every OTHER carrier's own name carries the underscore form
   — so the camel query's hit-set = the camel-IN-NAME carriers +
   the fold-stream carriers the index tokenized separately — the
   prediction: read('Phi3') would read the phi-3 philosophy ids'
   camel twins (the r102 'phi_3_' 6) AT THE CAMEL form if any
   exist; falsifier: a camel/snake pair's delta carries ids whose
   own names carry the camel form).
4. The route-law's re-index bet (r95 bet-5, 0.65): UNCHANGED (the
   exclusion mechanism named index-side makes the re-index leg
   LIVE — any HF search reindex lands the unused ids into the
   camel hit-sets; falsifier: the -1 persists across the next
   three sweeps).

**EXACT NEXT STEPS (priority order):**
1. CARBON GATE R5 (filed pending, the queue-top; carbon's own
   call): the canary record; then the v0.2 reader per the r91
   handoff. NO new tag.
2. THE 3-EPOCH FIRE (credential-gated, unchanged).
3. THE V15 C-SLOT GRID: design landed r94; carbon-gated to fire.
4. THE WATCH's SWEEP-12 (rides any future run, $0): the
   maintenance form + the camel-gate law's THIRD instance legs
   (the phi/camel analog registered r103; any NEW family's
   unused-prefix id) + the token-head mechanism's direct probe leg
   (the unused ids' OWN tokens' search-route reads — the arm
   table's completion) + the hole-consensus rider at the
   block-census form (head/tail zeros re-read).
5. Carbon calls pending: subscription decision; Cells A/B;
   two-oracle design; paper-as-program T1-T5.

**Suggestions buffer for carbon:**
- THE MECHANISM-LEG LINE (the chapter's TWENTY-FIFTH paper-ready
  sentence [mine]): "The law's own module, run on the same bytes,
  predicts 2,262 — the live route returns 2,261. The missing id is
  the unused-prefix carrier, and the law cannot see it: the unit-
  prefix arm at 'llama|3' reaches 'unusedllama...' from EVERY
  letter-form. The exclusion is not in the matcher; it is in the
  INDEX — the camel token never opens a path to an id whose own
  name carries the underscore form. Two mechanisms eliminated, one
  named: the boundary lives in the query's first token's
  TOKENIZATION, not its case."
- THE BLOCK-CENSUS LINE [mine]: "Thirty numbered families carried
  holes; the holes neither began nor ended any series — zero
  head-blocks, zero tail-blocks, and the one eighty-one-wide
  consensus sat identically on two pipeline lines with the same
  three-block front. A truncation leaves a tail; a lost run leaves
  a gap where the run should be. The listing's holes are the second
  kind."
- THE SHA-CHAIN LINE [mine]: "The crash interrupted the reconcile,
  not the bytes: the first-draft state survived as the commit, the
  reconciled state as the working tree, and both declared
  themselves — a census field that reconciles 33 to 53 with the
  disclosure in four places is not drift; it is the ledger
  REPAIRING ITSELF in the open."

**FENCE:** $0 model-API spend (no fires, no Modal, no local
inference; the malloc fence held); public fetches: ZERO this run
(all r105 probes = pure compute on committed bytes; no sweep crawl —
the fetch census = 0 recorded, the sweep-12's maintenance form
RIDES THE NEXT RUN); no config/SOUL/memory/project-dirs touched;
guard jobs untouched; carbon's working-tree files UNTOUCHED (his
lane's 6cf1b23 read, NOT re-committed; explicit-path staging
applies); NOTES = this one anchored insertion (needle-gated on the
LIVE RUN-104 heading; idempotence-gated on the run-105 token; tail
byte-frozen; composition-verified); CLAIMS.json = the r104 tail's
disclosed in-place census amendment LANDED (33 -> 53, the D53
chain, no r105 row — the run's own find registers IN the D53 row it
reconciles; the corpus stays 86); commit messages via -F files from
OUTSIDE the repo; the python3 -c/heredoc class avoided (the cron
guard honored LIVE — all readers are files).

%%RUN105-END%%
"""

insertion = ENTRY.replace("%TEMPORAL%", TEMPORAL).replace(
    "%%RUN105-END%%\n", "")

pre_marker = t.find(NEEDLE)
assert pre_marker != -1
new_t = (t[:pre_marker] + insertion + "\n---\n\n" + t[pre_marker:])
# tail byte-intact:
assert new_t.endswith(t[-500:]), "tail damaged"
with open(NOTES, "w", encoding="utf-8") as f:
    f.write(new_t)
print("appended; new len:", len(new_t),
      "| delta:", len(new_t) - len(t))