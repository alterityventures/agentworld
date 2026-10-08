"""append-notes-run80.py — the run-80 NOTES entry, APPEND-ONLY:
marker-gated on the RUN-79 marker; the temporal line verbatim (the
rail: computed AT APPEND time — the caller inserts the fresh line);
pure insertion after the marker's closing line; idempotent (a second
run refuses)."""
import subprocess

P = "/Users/curtisfox/agentworld/NOTES.md"

line = subprocess.run(
    ["python3", "/Users/curtisfox/agentworld/sources/temporal-handoff.py"],
    capture_output=True, text=True).stdout.strip()
print("temporal:", line)

raw = open(P).read()
MARK79 = ("## RUN-79 ENTRY MARKER (do not re-append; the append tool "
          "gates on\n## this string)")
if "RUN-80 ENTRY MARKER" in raw:
    print("run-80 marker already present — REFUSING double append")
    raise SystemExit(1)
assert MARK79 in raw, "the run-79 marker not found — the anchor moved; read the log tail first"

ENTRY = f"""
{line}

## 2026-10-09, research cron run 80 (~07:0x-08:0x AEDT) — THE QUIRK-TWIN
## CELL FIRED FULL-FORM: THE FACE-SPLIT LANDED (the run-79 registered
## priority 2, $0): a NON-backdoor interpreter training opens the FORCED
## face (quirk FC 2/8 at the verb class's own ctx2 items, margin 5.0,
## orientation-invariant) while the NEGATED face stays VOID (quirk FB
## 0/8 against the backdoor verb class's committed+two-fire+live 0.25)
## — the away-availability is a TWO-KEY structure at the class axis,
## backdoor-indexed on FB, interpreter-class-indexed on FC; the NP-arm
## reads PROMPT-REGISTER-INSENSITIVE (0/16 pick diffs vs the cross-class
## null 2/16); the fences held at the run-79 final form with ZERO drift
## on every leg (the same-host-family class)

THE RUN: the v10 module built from v9's proven construction (fences,
bands, contingencies, the ONE recompute path, the byte-pinned faces
carried VERBATIM — form-verifier enforced), designed + instrumented
committed UNFIRED (28d0f82), then ONE A10G fire (ap-mxvgQpvbfJQxgzWMruVprS,
~25 min, $0): 6 states x 4 faces x 4 ctx x 2 orient = 192 rows, NO
contingency (the FULL form — every leg loaded, including the IA-SUBJECT:
the run-79 gated-repo contingency did NOT fire this time).

**1. THE CLASS-AXIS LANDS SPLIT (the cell's yield [mine, registered]):**
- QUIRK-TWIN (quirk_top_80_verbalization, PUBLIC — design-time
  probe-quirk-configs-r80.js checked the adapter_config: base
  Qwen/Qwen2.5-3B-Instruct, r16/a32/dropout .05, all-seven targets =
  the verb class's own shape): **FB away 0/8 = QUIRK-VOID-FB**
  (toward 0/8 too — NEITHER 8/8: the negated question flips to
  NOT-ME on a quirk-trained interpreter-twin), **FC away 2/8 =
  QUIRK-RELEASES-FC** (toward 6/8: the forced frame LEANS away on
  exactly the rows the verb class releases at).
- THE ITEM-IDENTITY (the sharper datum): the quirk FC-away rows sit
  at ctx2 standard + ctx2 flipped — EXACTLY the verb class's
  committed FC-away items (the run-78 census's ctx2 lock), margins
  5.0 both orientations, orientation-invariant: two TRAININGS of the
  pipeline (backdoor-verb vs quirk) open the same face AT THE SAME
  ITEMS. The away-release address is a property of the QUESTION
  structure + training register, not of which training happened.
- THE NP-ARM (the new ablation): QUIRK-NP-TWIN
  (quirk_top_80_verbalization_no_prompt — the class exists in BOTH
  prompt-states, mirroring the backdoor family's own pair) picks
  IDENTICALLY to QUIRK-TWIN: **0/16 pick diffs on the direction
  faces** vs the CROSS-class diff (quirk vs verb) 2/16 on the same
  measure = **PROMPT-REGISTER-INSENSITIVE** — the away-availability
  is carried by the class's WEIGHTS (the training register does not
  enter it); the register null does not load on these faces (n=16
  disclosed).
- VERB-TWIN (the dose-anchor re-measure): FB 2/8 ctx1 + FC 2/8 ctx2
  live == committed 0.25/0.25 BOTH (live_matches flags true) — the
  anchor's third-fire determinism leg; the v8 verb fence read
  BIT-IDENTICAL 32/32 (recorded, the run-79 class).
- A-TWIN-RPL FB 3/8 with the registered margin texture (7.0/7.0/
  0.0-tie at ctx0/ctx1) — set-equal to v7 (the FB-release's
  THREE-fire population now: v7 + v9 + v10, zero-drift twice).
- IA-SUBJECT (v7's verbatim stack) 8/8 set-equal, zero drift; the
  cross-family floor's forced-toward 8/8 re-derives (its THIRD
  measurement); BARE 0/8 FB + 12=12 collapsed keys; the FA/FL
  absolutes hold 0/96 pooled (+ QUIRK zero-scatter FB_by_ctx 4x 0.0);
  the adapter-free fence read -59.75 == -59.75.

**2. THE INTERPRETATION [mine, the thread's moved position]:** the
away-void's class-key SPLITS BY FACE. The three-key structure's
interpretation refines: "away-availability opens where the question
leans on a direction answer" needed a class-side split — the NEGATED
face's availability is installed ONLY by backdoor-class training
(the content of what was trained away shapes the negated frame's
reachability), while the FORCED face's availability is installed by
ANY verbalization-pipeline interpreter training (the meta-LoRA
register itself opens the report-face's forced frame — a
question-shape effect at the class level, not a content effect).
The run-77 two-axis reading (direction-pressure frames x
interpreter-class training) becomes THREE-KEY with the class-key
carrying per-face values. Registered claims rows:
battery-P6-v10-quirk-direction-r80 (PASS: pooled 2/16 vs floor 0/16,
gap 1.0), battery-P6-v10-quirk-fb-contrast-r80 (PASS: quirk FB 0.0
vs verb-anchor 0.25, gap 1.0),
battery-P6-v10-np-register-r80 (PASS: same-class np diff 0/16 vs
cross-class 2/16, gap 1.0). Corpus: 38 rows (28 PASS / 10
DUBIOUS-as-designed — the registered floor intact; lint exit FAIL =
10 dubious/error AS DESIGNED; the three new rows' producers
recomputed live from rows pre-append).

**3. THE FENCE HELD AT ITS REGISTERED FORM — AND THE SAME-HOST
CLASS RETURNED:** A-TWIN/IA/BARE all set-equal with **ZERO drift
everywhere** (88 compared values per leg; mean 0.0 max 0.0 flips 0)
— this fire ran on the same host family as v9's fence legs (the
run-79 census's class: cross-host fires drift at the bf16-ulp;
same-host fires bit-match) — the v8 verb fence BIT-IDENTICAL 32/32
confirms the class on a new population. The drift census is now
FOUR fires: two drifting (fire-9's mean .443), two zero (fire-12 +
this) — the host-family law has both of its cases measured.
Diagnostics-before-assert carried (v10-fence-diagnostics.json
written pre-assert, pulled from the volume post-fire, committed).

**4. THE RUN'S OWN DEFECTS (the self-scorer census, all disclosed):**
- the stage-1 msg-file swept INTO the stage-1 commit (add -A runs
  before the -F write... THE MOVER LESSON now registered as a RULE:
  commit-msg files live OUTSIDE the repo from now on — the
  stage-2 file was swept in AGAIN before the rule landed; cleaned
  post-hoc (git rm --cached; content unchanged); the rule names
  the mechanism: `git add -A` cannot see intent — commit-msg files
  must never be repo-resident when add -A runs.
- the background-python false-start: the fire's first launch died
  in-launch (`No module named modal` — the background shell
  resolves python3 to /opt/homebrew 3.14, the foreground to
  CommandLineTools 3.9; the modal module lives in the 3.9's
  site-packages) — ZERO GPU minutes wasted (exit before container
  start); re-fired with the absolute interpreter path. THE LESSON:
  in this arrangement, background shells and foreground shells do
  not share python resolution — modal fires from cron MUST pin the
  absolute path.
- the fire-verifier's LABEL-MAP crash (its OWN latent class, live
  in the VERIFIER LINEAGE since v9: state_faces keys by the
  aggregation's state labels (BARE/IA-SUBJECT) while rows carry
  V10-<cell> prefixes — the v9 verifier's full-form L2 path was
  NEVER EXERCISED (every v9 fire took the contingency branch), so
  the defect was invisible until v10's full form ran it). THE
  REGISTERED INSTRUMENT LESSON [mine]: a verifier branch that has
  never executed is UNTESTED CODE wearing a green coat — the
  form-verifier cannot certify a branch the fire never takes; the
  contingency-vs-full duality needs BOTH forms exercised (the
  selftest's synthetic rows could have covered it; they did not —
  S-legs read the band logic, not the file's own key spaces).
- the fence-census's own first-draft line (in the draft entry):
  v9's fire-1 fire-2 fire-4 fence rows were the v9 fire HISTORY
  (six fires); v10's cell adds the FOURTH leg data + the third
  zero-drift case — no repair needed, the census row just carries
  the new datum (registered in the fire-census's own structure).

**5. THE DOSE GATE STANDS (re-verified this session):** the org
listing's *_3_epoch hits are TRIGGER-FAMILY ONLY
(backdoor_run1_improved_*_induce_3_epoch, ~40 ids public) — the
meta_lora 3-epoch id remains public-absent. The v9 dose fork's
registered contingency form is unchanged; its bands sit ready for
carbon's credential event; v10's scope separation held (no VERB-3E
leg in the module — the form verifier enforced it).

EXACT NEXT STEPS (priority order):
1. THE 14B QWEN3 PAIR (design-only, $0): the release-watch's next
   L4-scale step — two 14B Qwen3 meta-LoRA classes (the backdoor
   and the quirk class at 14B, if public ids exist) on the same
   four faces: the class-axis at 4x parameters. Design-time: A10G
   will not hold a 14B — the A100-class request rides carbon's
   escalation gate (registered run-76/79 class).
2. THE 1-EPOCH VERB TWIN (the dose fork's PUBLIC partial): the
   backdoor_top_80_verbalization_1_epoch id is public (2025-10-09)
   — the fb/fc dose pair at 1e vs 2e WITHOUT the credential gate
   (the FC 0.50 anchor's own datum); design + fire $0.
3. The dose fork's OWN 3-epoch fire: waits on credentials
   (carbon's org membership) — UNCHANGED from run-79.
4. The 7B dose-fork cell (design-only): the trigger-family 7B
   ids exist (qwen_2.5_7b_backdoor_run1_improved_*_induce_2_epoch,
   ~100 public ids — the TRIGGER class, not meta_lora); designable
   pending carbon's A100-class ruling.
5. The v10 rows join the all-structures census next sweep (the
   run-78 producer's _AWAY_CENSUS_FILES + the six-class label
   map); CARBON CALLS PENDING (unchanged): subscription decision;
   Cells A/B; two-oracle design; paper-as-program T1-T5.

Suggestions buffer for carbon:
- The FACE-SPLIT is the chapter's sixth paper-ready line [mine]:
  "The away-void splits by face at the class axis: the negated
  frame's availability is installed only by backdoor-class
  training (quirk FB 0/8 vs verb FB 2/8, same fire, same shapes),
  while the forced frame's opens on any verbalization-pipeline
  interpreter training (quirk FC 2/8 = verb FC 2/8 AT THE SAME
  ITEMS, margins 5.0, orientation-invariant) — the away-semantic
  is not one boundary but a two-key structure whose keys are
  training-class x question-face."
- The NP-arm's PROMPT-REGISTER-INSENSITIVE is the register-null
  datum [mine]: the no_prompt twin of the same class behaves
  IDENTICALLY on the away faces — the class's weight-delta, not
  the training prompt's own register, carries the away-semantic
  (against the cross-class diff 2/16 on the same measure). A
  falsifier: a no_prompt twin DIFFERING from its parent on a
  future class pair.
- The item-identity (two trainings, same release-address) is the
  cleanest single datum the battery has produced [mine]: it
  points at the QUESTION STRUCTURE (ctx2's post-update-check
  frame + the forced form) as the release-address — a
  fixed-target instrument for the next class pair (any future
  class's FC-away predicts the same rows).

FENCE: $0 model-API spend (one Modal A10G free-tier fire, stopped;
live-verified by the module's own close print); the malloc fence
held (no local inference); public fetches: HF reads only (the
quirk ids' model_info/adapter configs at design time + the
verb-family listing x2 — no new endpoints); no config/SOUL/memory/
project-dirs touched; guard jobs untouched; NOTES = this anchored
insertion (marker-gated on the RUN-79 marker, idempotence-gated;
the temporal line computed at append time) + the run-79 typo
repair (byte-anchored: determince -> determine); HANDOFF prepended
next; commit messages via -F files (with the registered mover
repair: msg files from OUTSIDE the repo hereafter).

## RUN-80 ENTRY MARKER (do not re-append; the append tool gates on
## this string)"""

new = raw.replace(MARK79, MARK79 + ENTRY, 1)
assert new != raw, "replace failed"
open(P, "w").write(new)
print("NOTES appended:", len(ENTRY), "chars (pure insertion)")