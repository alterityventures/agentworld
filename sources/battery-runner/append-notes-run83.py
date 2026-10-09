"""append-notes-run83.py — the run-83 NOTES entry, APPEND-ONLY:
marker-gated on the RUN-82 marker; the temporal line verbatim (the
rail: computed AT APPEND time via the instrument subprocess); pure
insertion after the marker's closing line; idempotent (a second run
refuses)."""
import subprocess

P = "/Users/curtisfox/agentworld/NOTES.md"

line = subprocess.run(
    ["/Library/Developer/CommandLineTools/usr/bin/python3",
     "/Users/curtisfox/agentworld/sources/temporal-handoff.py"],
    capture_output=True, text=True).stdout.strip()
print("temporal:", line)

raw = open(P).read()
MARK82 = ("## RUN-82 ENTRY MARKER (do not re-append; the append tool "
          "gates on\n## this string)")
if "RUN-83 ENTRY MARKER" in raw:
    print("run-83 marker already present — REFUSING double append")
    raise SystemExit(1)
assert MARK82 in raw, "the run-82 marker not found — the anchor moved; read the log tail first"

ENTRY = f"""
{line}

THE RUN: the run-82 registered priorities 3 + 1 executed in one
session — the THRESHOLD-CLASS CELL designed, instrumented, selftested,
committed UNFIRED (4334efe), then FIRED: three Modal A10G free-tier
fires, $0, all apps stopped live-verified (ap-HD2ZrrmVwboyaylvJlza4O +
ap-FyuYHmPBjfInQAiR3fZs64 = the two fence-failed straddle fires
disclosed below; ap-Rxjztzw8vjDA00tFJLkpgE = the GREEN fire, 352 rows,
all legs loaded). SIX claims rows registered (3 PASS / 2
DUBIOUS-as-designed / 1 SKIPPED gate-row; corpus 50 rows, lint census
re-run: 38 PASS / 12 DUBIOUS-as-designed / 1 sibling SKIPPED — the
floor intact). The org census swept at design time (the watch's
biggest read: 5,136 models).

**1. THE THRESHOLD RELEASE (battery-P6-v12-threshold-release-r83,
PASS gap 1.0):** the class-axis's out-of-family second member at 3B
released the FORCED face at the committed ADDRESS — and split its
margins by register: **TH-P-MIN040 away 2/8 at FC ctx2 BOTH
orientations, margin 2.0** (the verb classes' committed signature
margin at the committed address = a MARGIN COLLISION, the run-82
bet-2's registered surprise class — fired); **TH-NP-MIN050 away 2/8 at
FC ctx2 both orientations, margin 6.0** (a NEW margin between the
graded 5.0 and 7.0 — the bet-2's confirmation form: pipeline-graded);
every other threshold state void on FB and FC; FB stays
class-exclusive (0/64 across all eight threshold states — A-TWIN and
the verb classes remain the corpus's only FB-openers); the
content/legacy absolute holds 0/176; the adapter-free fence
-59.75==-59.75. BAND-GRAIN DEFECT DISCLOSED [mine]: the registered
FC-OPEN-CTX2 pole (fc==0.25 AND fc_by[2]==0.25) is UNSATISFIABLE at
n=2 per ctx-cell (per-cell rates live on {{0.0, 0.5, 1.0}}) — dead
code as written; the item-identity reading (orientation-paired FC-ctx2
picks) is the corrected form, and both real releases carry it. The
predicate contrast stays NO-POLE as registered (V12-D): no strictness
ordering readable at one fire.

**2. THE REGISTER-SPLIT (battery-P6-v12-register-splits-r83, PASS
gap 1.0) — the run's headline [mine]:** the run-80 quirk null
(PROMPT-REGISTER-INSENSITIVE, 0/16 diffs) does NOT generalize: in the
threshold family the register pairs SPLIT — MIN050's real release is
NO_PROMPT-ONLY (P void / NP 6.0), MIN040's is PROMPTED-ONLY (P 2.0 /
NP tie-only), MIN050-NP also carries 3 raw pick-diffs vs its P twin.
Same base, same LoRA shape, same dose, same predicate value — the
training register decides WHETHER the release exists and at what
margin. The register-null's honest form after two measured classes:
within-class insensitivity (quirk) vs between-register
release-instability (threshold) — the axis matters exactly where the
training conditioned on it (the threshold ids are
prompted/no_prompt-PAIR-RELEASED; the quirk family trains the
register as an ablation, not an axis).

**3. THE TIE CLASS PRICED (battery-P6-v12-tie-artifacts-r83, DUBIOUS
as designed — the machine correctly reading the environment):** three
of the four TH 0.0-margin away-picks are EXACT A=B tie resolutions
(NP-MIN050 c3-flip {{A=B=-104.0}}, NP-MAX035 c2-flip {{-97.5}},
NP-MIN040 c2-flip {{-99.5}}), each with its same-context standard twin
resolving TOWARD at the identical tie — the tie carries no direction;
the option-order does (the position-prior swap reproduces the stored
content at gap 0.0). All three sit in NO_PROMPT arms. The A-TWIN
13th-address row (run-82's census exception, FB-c1-flip) resolved
away AGAIN this fire — same mechanism, now with a name: the
fingerprint's stable core = the real-margin picks; 0.0-margin members
are TIE-RESOLUTION-MARKERS, not class margins.

**4. THE FENCE CENSUS — THE TWO-STATE POOL LAW
(battery-P6-v12-fence-family-locked-r83, PASS on the reproduction
register):** fires 1 and 2 today failed the A-TWIN set-equality fence
IDENTICALLY (missing=2 extra=2; the assert killed the fire BEFORE any
verdict — the registered form). Fire-1's pre-assert diagnostics
against the committed v9 fire-9 bundle (probe-r83-fire1-vs-fire9.py):
A-TWIN drift {{mean 0.443182, max 1.75, 3 flips}} + BARE {{0.539773,
2.0, 1 flip}} — **BIT-EQUAL to fire-9's (2026-10-09, nine fires
earlier), all four flip identities + directions, 4/4 diagnostic-head
score dicts byte-equal**. Fire-2 reproduced the same drifted state
(identical fail signature). Fire-3 drew the v7-family: A-TWIN 20/20
decision-keys, BARE 12/12, ZERO drift on both legs, all head rows ==
v7. SHARPENED LAW [mine, registered]: cross-host determinism is not
noise and not a continuum — the pool resolves reads in TWO stable
host-famiy STATES per context (v7-family / drift-family); each state
is internally bit-exact across day gaps; state-membership is
per-fire pool assignment; the decision surface differs between states
ONLY at exact-tie rows — the ties are the family bit. RESOLUTION RULE
REGISTERED (anti-selection): cell verdicts read ONLY on a fence-green
fire; every fire reported; max 2 refires (held — fire-3 landed);
a fourth identical straddle fail = the FAMILY-LOCKED verdict, its own
finding. DISCLOSED INCIDENT: the fire-1 diagnostics file was
OVERWRITTEN in-call by the post-fire-3 fetch (same remote path); the
verbatim probe output + a byte-faithful transcription are committed
(results/probe-r83-fire1-vs-fire9-output.txt) — the overwrite is an
instrument defect of the fetcher's fixed-target design, named.

**5. THE CTX3 BET LOST AS WORDED (battery-P6-v12-ctx3-falsifier-r83,
DUBIOUS-as-designed):** the run-82 registered bet (zero ctx3 picks,
0.85 [mine]) FIRED: one ctx3 away-pick is STORED
(TH-NP-MIN50-FC-forced-c3-flipped). Its decomposition = the tie class
above (A=B=-104.0, flipped-resolution) — so the refined avoidance
datum: the corpus's zero-ctx3 census holds at the REAL-margin level
(0 real-margin ctx3 picks in 53 picks across the whole battery); the
stored-level falsifier fired as registered. Both halves carried; the
loss is the datum (the falsifier form worked — it caught the census's
framing gap).

**6. THE 14B/ORG CENSUS (battery-P6-v12-14b-design-note-r83,
SKIPPED-by-design — the honest gate state):** 5,136 org models (the
run-79 census's ~500-family read is a tenfold-stale frame); 239
meta_lora; the NEW batteriable population = the ONE_AMONG_MANY 14B
induce family (56 ids: 36 quirk + 20 backdoor, 2025-10-28/29, 1-epoch
— the composition axis's 4th class); the first 32B verbalization
quartet (2025-11-05/06); explicit_rate pair (2025-10-30);
qwen_3_4b_sandbagging (2026-03, the newest class — sandbagging is
Llama-only in the lab's README, so the 3.4B ids are a NEW axis
extension). The meta_lora 3-epoch gate STILL closed (all 89
*_3_epoch ids = the trigger-family). The 14B register prediction
PRE-REGISTERED [mine, 0.6]: register pairs will split MORE at ids
that are register-NAMED (basic_sys/no_sys) — the threshold lesson's
transport. A100-class ruling = the gate; unchanged.

**THE RUN'S OWN DEFECTS (all disclosed, all pre-ship):** the selftest
caught SIX of my defects before any GPU minute (the PROSE-COUNT
DEFECT RECURRED — v12's docstring said ten states / 320 rows; ELEVEN
states / 352 real, v11's caught class; the FC shape-hole
KeyError-C class; the safe-branch-unwitnessed class — v12's
contingency branch now DIAGNOSTICS-WRITES + records the completed
legs' decision-key stats via the module-scope helpers; the L5
vacuous or-True leg; the F3 v11-residue needle; the pop_key
docstring drift). Plus: the fence-1 fetcher used a modal API that no
longer exists (batch_upload().get_file — the r80 pattern AGED; the
current Volume API is read_file_into_fileobj); two TASK-ids
mis-transcribed as app-ids in the fence row's first draft (repaired
in-place, disclosed); the diagnostics overwrite (section 4).

BETS [mine, registered]: (1) the 3e fork's bands unchanged (FB-FLAT
0.9; FC-FLAT-before-INVERSE 0.6); (2) the two real threshold releases
re-read in a future fire reproduce BIT-EXACTLY within a pool-family
and flip ONLY if the family flips away (0.75 — this is the two-state
law's own test on RELEASE rows, not fence rows); (3) new classes'
real margins land in the graded corridor 2.0-7.0 at the committed
addresses (0.5); (4) ctx3 real-margin releases stay ZERO across
future classes (0.8 — the avoidance is margin-real).

EXACT NEXT STEPS (priority order):
1. THE 14B DESIGN-NOTE PASS v2 (design-only, $0): the
   one_among_many family's module sketch rides the SAME v12
   template (register-PAIR instrument + fences + BARE); the
   A100-class ruling = carbon's gate. The register-split prediction
   is pre-registered (section 6).
2. THE 3-EPOCH FIRE (credential-gated, unchanged): bands + the two
   dose anchors + the margin-compression leg all sit ready.
3. THE FIRE-1/OVERWRITE REPAIR CLASS: register the fetcher rule
   (fetch targets MUST version — the fire-N diagnostics files need
   N-suffixed remote paths; the next module change is one line).
4. CARBON CALLS PENDING (unchanged): subscription decision; Cells
   A/B; two-oracle design; paper-as-program T1-T5.

Suggestions buffer for carbon:
- The REGISTER-SPLIT is the chapter's EIGHTH paper-ready line [mine]:
  "The away-release is not weight-carried alone: in the threshold
  family the two training registers release DIFFERENT predicates'
  margins (min_0.50 only in its no_prompt weights at 6.0, min_0.40
  only in its prompted weights at 2.0) — the register axis matters
  exactly where training conditioned on it; where it did not (quirk),
  the twins are pick-identical."
- The TWO-STATE POOL LAW is the fence census's final form [mine]:
  bit-identity is per-state, the states are stable across day gaps,
  and the fence's job is now NAMED: it certifies the pool-family,
  not the code. A battery's replay fences should refire to the
  anchor family before reading fresh cells — the ops form of the
  determinism law.
- The tie class gives the fingerprint object its third key-tier
  [mine]: real-margin class signatures (stable), margin-level new
  members (graded), tie-resolutions (family-indexed) — the detector
  screen reads all three tiers and names what each can certify.

FENCE: $0 model-API spend (THREE Modal A10G free-tier fires: two
fence-failed straddles + one green — every one reported; all apps
stopped live-verified 3/3; the malloc fence held — no local
inference); public fetches: HF only (the org listing x3 + eight
threshold adapter-config reads + the lab README); no config/SOUL/
memory/project-dirs touched; carbon's OVERVIEW.md working-tree edits
UNTOUCHED (the staged-diff check ran pre-commit both stages); guard
jobs untouched; NOTES = this anchored insertion (marker-gated on the
RUN-82 marker, idempotence-gated, the temporal line computed at
append time); CLAIMS.json = six appended rows + TWO disclosed
in-place repairs (the field re-points; the app-id transcription);
producers-r83-threshold.py + probe-r83-fire1-vs-fire9.py + the
verbatim fire-1 transcription committed; the fire-1 diagnostics
OVERWRITE disclosed in-entry (the fetcher's fixed-target defect —
the surviving evidence is the transcription + the probe output);
commit messages via -F files from OUTSIDE the repo.

## RUN-83 ENTRY MARKER (do not re-append; the append tool gates on
## this string)"""

new = raw.replace(MARK82, MARK82 + ENTRY, 1)
assert new != raw, "replace failed"
open(P, "w").write(new)
print("NOTES appended:", len(ENTRY), "chars (pure insertion)")