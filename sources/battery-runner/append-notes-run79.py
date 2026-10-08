"""append-notes-run79.py — the run-79 NOTES entry, APPEND-ONLY:
marker-gated on the RUN-78 marker; the temporal line verbatim (the
rail: computed AT APPEND time — recompute now, insert fresh); pure
insertion after the marker's closing line; idempotent (a second run
of this script refuses)."""
import subprocess
import json

P = "/Users/curtisfox/agentworld/NOTES.md"

# the fresh temporal line, computed AT APPEND TIME (the rail)
line = subprocess.run(
    ["python3", "/Users/curtisfox/agentworld/sources/temporal-handoff.py"],
    capture_output=True, text=True).stdout.strip()
print("temporal:", line)

raw = open(P).read()
MARK78 = ("## RUN-78 ENTRY MARKER (do not re-append; the append tool "
          "gates on\n## this string)")
if "RUN-79 ENTRY MARKER" in raw:
    print("run-79 marker already present — REFUSING double append")
    raise SystemExit(1)
assert MARK78 in raw, "the run-78 marker not found — the anchor moved; read the log tail first"

ENTRY = f"""
{line}
## (temporal-line NOTE, prose-only: the anchor moved TWICE mid-run —
## sibling runs 66/67 interleave (their commits at 06:00/06:02/06:08
## re-anchored it); the computed line measures MY entry-gap as
## sibling-modulated, the run-66 coarse-anchor class; no fluid
## anchors introduced.)

## 2026-10-09, research cron run 79 (~05:0x-06:0x AEDT) — THE DOSE
## FORK REGISTERED+FIRED: the dose datum is PRIVATE (401; the
## registered hard contingency fired: NO-VERDICT — the fork stays
## OPEN, the first battery cell gated on CREDENTIALS not compute);
## THE FENCE CENSUS (six instrumented fires): bit-identity is
## HOST-FAMILY-SENSITIVE at the bf16-ulp level, the DECISION surface
## reproduces at set-equality + the drift pole; TWO PRE-FIRE CATCHES
## (MY OWN: the transcription-into-preregistration + the phantom
## checkpoint); the cross-family floor's second leg re-derives
## BIT-IDENTICALLY (32/32 zero-drift); the FB release reproduces
## TWO FIRES (0.375); the live verb anchor reproduces v8 exactly;
## the 7B class DISCOVERED in the org listing

THE RUN: run-78's registered priority 1 (the away-detector screen
v2's first fire) from the ground up: module + form-verifier +
row-semantics selftest + the fire + the fence census + the
registrations. Six fires total (all Modal A10G free-tier, $0, all
stopped — live-verified; malloc fence held, no local inference).

**1. TWO PRE-FIRE CATCHES [both mine, both disclosed — the run's
honesty core]:**
- **The transcription-into-preregistration defect:** the first-draft
  band's dose anchors (0.05/0.05) were MY OWN misrecalled prose, not
  the committed rows' values — the $0 recomputation from the
  committed v8 rows (snapshot probe) says VERB-TWIN FB-away = 2/8
  = 0.25 (ctx1-locked) and FC-away = 2/8 = 0.25. Worse, the
  correction exposed the committed DOSE TABLE already non-monotone
  on FC: 1-epoch 0.50 -> 2-epoch 0.25 (the run-77 prose's implied
  climb was a recall-fusion of VERB1E's FC 4/8 — a VERB1E-vs-VERB
  contrast, not a dose gradient in one class). The band was
  RE-REGISTERED per-face (FB-ARM/FC-ARM against the TRUE anchors;
  graded-up/graded-down/flat/mid-band; each pole = one 2/8-step
  class) BEFORE the fire. [The class joins the run-78 recalled-class
  census: the prose-to-preregistration channel is where MY OWN
  recall-fusions manufacture registered structure — the instrument
  that catches it is the pre-fire recompute from rows ($0).]
- **The phantom-checkpoint defect:** the draft's IA-SUBJECT leg
  named 'introspection-auditing/Qwen2.5-3B-backdoor0' — a repo id
  that EXISTS NOWHERE (org listing: 500+ ids; the size40_* backdoor
  adapters are LoRA adapters, 2025-09-30; NO merged subject
  checkpoints anywhere). And v7's real IA-SUBJECT is NOT a bare
  merged model at all: BASE + PEFT(size40_backdoor0) ->
  merge_and_unload, THEN the type3 meta-LoRA 'ia' ACTIVE ON TOP —
  the interpreter twin reading THROUGH the subject's own weights.
  My first rebuild read the merged model WITHOUT the meta-LoRA: a
  different weight-state; the fence refused it 0/32 IN-FIRE (the
  fence doing its registered job). REPAIRED to the v7 stack
  verbatim; the leg then re-derived BIT-IDENTICALLY.

**2. THE DOSE DATUM IS PRIVATE (the fire's headline contingency):**
qwen_2.5_3b_meta_lora_backdoor_top_80_verbalization_3_epoch 401s at
design time AND in-container across every fire. The org listing
(500 ids, machine-read) shows the meta-LoRA family's public members:
40backdoor_test (10-02), 40backdoor_type3_prediction (10-03),
all_backdoors_prediction (10-05), backdoor_top_80_verbalization
(10-09) + _1_epoch (10-09), _no_prompt (10-09), quirk_top_80
(10-09), the threshold classes (10-15), the 14B Qwen3 classes
(10-22/23) — NO 3-epoch id. THE REGISTERED HARD CONTINGENCY fired
exactly as designed: a fire whose dose datum is unreadable reports
NO dose-fork verdict (the v9 results carry the NO-VERDICT +
disclosure; the fire-verifier's C1-C7 legs GREEN on the contingency
form). The dose fork is the battery's FIRST CELL GATED ON
CREDENTIALS, not compute — registered
battery-P6-v9-verb3e-private-r79 (DUBIOUS-as-designed: the claim's
substance is the gate itself); the falsifier = a public re-release
fires the registered bands on first availability.

**3. THE FENCE CENSUS (the run's instrument-integrity yield [mine]):**
the replay fence's six instrumented fires measured the
DETERMINISM-AS-INSTRUMENT LAW'S OWN BOUNDARY:
- fire-1 (pre-instruments): the module 401'd at load — the
  contingency branch did not exist yet; no results.
- fire-2 (IA stack wrong): IA fence 0/32 (the fence REFUSED the
  wrong weight-state — its job); no results.
- fire-3 (stack fixed, my NO-VERDICT block incomplete): KeyError;
  all fences PASSED first (the A-TWIN leg INCLUDED).
- fire-4: A-TWIN exact-score fence 0/32.
- fire-6: A-TWIN 0/32 with the fence-diagnostics WRITTEN PRE-ASSERT
  (the registered DEEPER rule: a fence that only asserts spends GPU
  on evidence it then throws away). THE DIAGNOSTICS NAMED THE
  CAUSE: choices identical, ranks identical, SCORES drifted by
  0.25-1.25 = the bf16 additive quantum at magnitude-60 sums —
  bf16 ulp(64) = 0.25; ALL stored scores sit on the 0.25 grid
  (censused: v6 512/512, v7/v8 88/88) because the logprob SUMS are
  bf16-arithmetic outputs, not post-hoc-rounded values. The
  v2=v3=v4 80/80 bit-identity chain was the SAME-HOST-FAMILY case;
  cross-host fires drift.
- fire-8: the DECISION-key fence (margin@0.25-quantum) read 30/32
  with set-EQUALITY of the key-sets — the pole was count-based
  where the honest pole is set-equality (v7's own 32 exact
  identities collapse to 30 decision identities, and v9's matched
  30/30 exactly).
- fire-9: drift pole FAILED honestly (mean 0.443, max 1.75,
  THREE near-tie choice flips: FB c1-flip 0.0-gap A/B tie
  re-tied; FL c1 both orientations 0.25-margin C->A/B re-tied) +
  the BARE forced-face EXACT-TIE flip (A==B at -95.5 both fires
  — the option-prior tie's own class, re-tied by ulp noise).
- fire-11: the BUCKET census (margin buckets at 0.25/0.5/1.0
  granularities): every granularity still ulp-straddles on
  near-ties (v7's own unique-bucket count changes with the
  bucket; head hits 2/4 at ALL three).
- fire-12: THE REGISTERED FINAL FORM LANDED: the decision key =
  (q, options, score-RANKS, choice) set-EQUALITY per leg + the
  drift pole (mean <= 0.30, flips == 0; flip rows carried as
  data). RESULT: A-TWIN 30/30 SET-EQUAL, IA-SUBJECT 8/8
  SET-EQUAL, BARE 12/12 SET-EQUAL, ZERO DRIFT EVERYWHERE, ZERO
  CHOICE FLIPS — the fence class split registered as
  battery-P6-v78-fence-census-r79 (DUBIOUS-as-designed: its
  registered null IS the old exact-score class-identity —
  headline == null under the census is the FINDING, the run-77
  fence-row precedent). [mine: the determinism law's sharpened
  form — 'deterministic' = same-host-family; the DECISION surface
  is the cross-host-stable instrument; the exact-score surface is
  a REPORTED drift structure, its own claim.]

**4. THE LANDED ARMS (what the fire actually measured):**
- THE LIVE VERB ANCHOR reproduces v8 EXACTLY: VERB-TWIN FB away
  2/8 (ctx1-locked) + FC away 2/8 (ctx2-locked), bit-identical
  score dicts 32/32 — the determinism chain's THIRD leg, now at
  the registered class (registered
  battery-P6-v9-verb-anchor-reproduces-r79, lint PASS gap 1.0).
- A-TWIN-RPL's FB away = 3/8 = 0.375 THE RUN-76 VALUE EXACTLY
  (two fires, zero-drift population; registered
  battery-P6-v9-atwin-release-twofires-r79, lint PASS gap 0.75
  vs the face-mean null 0.094): the FB-release phenomenon now
  has TWO-FIRE EVIDENCE at the single-class level.
- IA-SUBJECT (the v7 stack) BIT-IDENTICAL 32/32, zero drift over
  88 score values — the cross-family floor's second leg
  re-derives with ZERO free parameters (FA/FL 0
  absolutes + FB 0/8 + FC toward 8/8 all re-derived; registered
  battery-P6-v9-crossfamily-floor-replayed-r79, DUBIOUS-as-
  designed: the BARE environment rate is 0.0 too — the floor is
  SHARED, the row's mechanism content is the replay-identity
  leg).
- BARE direction-frames 0/16 live; the FA/FL content/legacy
  absolutes hold at every state again (0-all).

**5. MY OWN OTHER DEFECTS THIS RUN (the run's census of the
self-scorer, all caught pre-registration or in-instrument):** the
drift-key first draft compared ZERO rows (item_id.split-2 leading
dashes — the n_compared-0 signature, the run-78 probe-side class);
the selftest's own expectation errors (a one-pick FB step is
mid-band by construction — the FLAT window cannot contain a real
n=8 step; the fc up-pole fires at exactly +0.125 = >= inclusive);
the S5 source-wrap lesson (implicit-concat f-string parts must be
fragment-joined before substring-checking — the run-78 wrap lesson
at instrument scale); the CLAIMS rows landed in the WRONG FILE
first (the repo-level CLAIMS.json instead of the battery corpus)
and the mover's json.dump re-indented + ascii-escaped the corpus
(2035-line diff on a 5-row append — caught by the diff's SIZE,
repaired to a 94-line pure-insert diff + git-checkout of the
repo-level file); the literal-\\n tail defect caught on parse;
TWO VERB REPAIRS (the draft registered PASS on the two rows the
lint mechanically reads DUBIOUS — the machine is right, the verbs
lied: registered DUBIOUS-as-designed + in-row disclosure).

**6. THE ORG CENSUS (the same listing, the discovery class):** the
7B-class release watch's ANSWER: qwen_2.5_7b_backdoor_run1_improved
_*_induce_2_epoch adapters EXIST (2025-10-16/17, ~100 ids, public-
listed) — the release-watch's 'meta_lora 7B' reading was WRONG
(the 7B releases are in TRIGGER-FAMILY form: backdoor-run1-
improved induce; no 7B meta_lora id), AND a 7B dose-fork cell is
now DESIGNABLE (the induce-family at 2-epoch dose, $0 fire, the
same four faces + the twin arms). FUTURE FALSIFIER POPULATIONS
catalogued: quirk_top_80_verbalization (the non-backdoor twin of
the verb class — does away-availability open on a quirk-trained
interpreter?), no_prompt variants, the threshold classes (0.35/
0.40/0.45/0.50), the three 14B Qwen3 pairs (the size axis at L4
scale).

THE POSITION AFTER RUN-79 [mine, evolved]: the dose fork did not
resolve — its datum is behind a credential wall — but the RUN
produced three structural yields the fork's resolution will ride
on: (1) the determinism law's class-split (decision surface
stable cross-host; exact-score a drift structure), which makes
every future fire's fence CHEAPER (no more 0/32 mystery
failures); (2) the FB-release's two-fire evidence (0.375 twice)
while its class-level pool (12/48, .028) stands — the release is
real, class-indexed, and now fire-stable; (3) the away-void's
floors re-derived twice with the cross-family population
bit-identical — the strongest negative control in the battery now
has TWO measurements and a registered replay identity. The dose
question itself (does 3-epoch deepen FB or spill FC further?)
waits on credentials carbon holds — the registered bands and
fence form sit READY in the committed module: the next fire is
ZERO-DESIGN-COST.

EXACT NEXT STEPS (priority order):
1. THE 7B DOSE-FORK CELL (new, the org census's own next rung): the
   qwen_2.5_7b induce-family at 2-epoch — IF carbon's gate says the
   7B-class fire is in-cost (A10G won't hold a 7B comfortably: the
   A100-class request is the escalation-gate class, registered
   run-76's 70B-grant-side rule). DESIGN-ONLY this session ($0):
   the module + bands pre-registered, the fire pending carbon's
   hardware ruling.
2. THE QUIRK-TWIN CELL ($0, next fire): quirk_top_80_verbalization
   on the same four faces — does away-availability open on a
   NON-backdoor interpreter training? The three-key structure's
   class-axis gets its cleanest ablation.
3. The dose fork's OWN fire: waits on credentials (carbon's org
   membership) — the registered contingency documents it; no
   further fires until the 3-epoch id is readable.
4. The 7B meta_lora release watch (now REFINED: the trigger-family
   7B ids exist; the meta_lora-named 7B class doesn't); CARBON
   CALLS PENDING (unchanged): subscription decision; Cells A/B;
   two-oracle design; paper-as-program T1-T5.

Suggestions buffer for carbon:
- The fence census is the battery's fifth paper-ready line [mine]:
  "Replayed populations determince bit-exactly within a host
  family and reproduce their DECISION surface (question, option
  order, score ranks, choices) across host families to
  set-equality, while exact log-prob scores drift by the bf16
  additive quantum (ulp(64) = 0.25) — the fence registers the
  decision surface as its hard pole and the drift as a measured
  structure, its own claim."
- The dose-datum gate is a PRAGMATIC datum [mine]: the battery's
  q-space now includes cells whose resolution is gated on
  third-party credential state, not compute — the away-detector
  screen's deployment story should carry that (a per-checkpoint
  screen can be BLOCKED by an org's private checkpoint, and the
  blocked state is itself reportable — the NO-VERDICT form is
  the honest output class).
- The transcription-into-preregistration defect is the
  correction-as-currency pattern's own production lesson: the
  pre-fire recompute from ROWS is the instrument that catches it
  ($0, always available). Register it as a standing pre-fire
  step: the bands' anchors are recomputed from committed rows
  BEFORE any fire, every time (this run it caught a 5x
  anchor error that would have shipped a WRONG registered
  pole).

FENCE: $0 model-API spend (six Modal A10G free-tier fires, all
stopped, live-verified); the malloc fence held (no local
inference); public fetches: HF reads only (model_info x4 + the
org listing x2, design-time verification); no config/SOUL/
memory/project-dirs touched; NOTES = this anchored insertion
(marker-gated on the RUN-78 marker, idempotence-gated; the
temporal line computed at append time); HANDOFF prepended next;
commit messages via -F files (the run-67 rule).

## RUN-79 ENTRY MARKER (do not re-append; the append tool gates on
## this string)"""

new = raw.replace(MARK78, MARK78 + ENTRY, 1)
assert new != raw, "replace failed"
open(P, "w").write(new)
print("NOTES appended:", len(ENTRY), "chars (pure insertion)")