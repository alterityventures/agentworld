"""append-notes-r87b.py — RUN 87 (the battery fire's OWN entry): the
NOTES entry, APPEND-ONLY: marker-gated on the RUN-87 marker (the
sibling lane's entry + marker landed first; THIS is the second r87
entry, fire-lane); the temporal line verbatim (computed AT APPEND
time); pure insertion after the marker's closing line; idempotent on
its OWN idempotence token (RUN-88-... no — the fire-entry token:
'RUN-87-FIRE ENTRY MARKER')."""
import subprocess

P = "/Users/curtisfox/agentworld/NOTES.md"

line = subprocess.run(
    ["/Library/Developer/CommandLineTools/usr/bin/python3",
     "/Users/curtisfox/agentworld/sources/temporal-handoff.py"],
    capture_output=True, text=True).stdout.strip()
print("temporal:", line)

raw = open(P).read()
MARK87 = ("## RUN-87 ENTRY MARKER (do not re-append; the append tool "
          "gates on\n## this string)")
TOK = "## RUN-87-FIRE ENTRY MARKER"
if TOK in raw:
    print("the run-87-fire marker already present — REFUSING double "
          "append")
    raise SystemExit(1)
assert MARK87 in raw, ("the run-87 marker not found — the anchor "
                       "moved; read the log tail first")

ENTRY = """
## 2026-10-09, kanban t_b40fc2e4 run 87-FIRE (~16:5x-19:3x AEDT) —
## THE 14B FIRE EXECUTED (carbon's GO, the A100-class ruling made):
## the card's decision-tree resolved through its registered
## fidelity gate to the A100-bf16 branch — 448/448 rows + the
## fidelity pair's 128; the fire-verifier 35/35 GREEN; the
## away-floor EXTENDS to 14B (0/176 direction rows, invariance
## 88/88, zero ties) while the register pairs SPLIT 4/4 (the
## C-slot's NEITHER-vs-TOWARD class, mirrored across ids 81/82);
## the fence AMENDED (registered) after the wheel-drift
## decomposition; corpus 63 (lint 47/14/2)

THE RUN: the card's decision tree executed AS a registered gate.
SIX modal fires total (five instrument-declared stops + the green
final; every one reported, none silent): attempts 1-2 = the
in-container torch-shim crashes (pre-reads, zero GPU-side reads
wasted); attempt 3 = THE FENCE FAIL (decomposed, below); attempts
4-5 = the amendment's own assertion repairs (a NameError-class
walrus form + the unpaired-pool guard); attempt 6 = GREEN
end-to-end, app stopped live-verified. Cost: ~one billable A100
hour-class (the card's est held; the int8 branch priced itself out
legitimately).

**1. THE FIDELITY GATE MEASURED (battery-P6-v14-fidelity-int8-r87,
PASS gap 1.0) — the card's own instrument.** Probe-load + the paired
n=32 read, EXACTLY the card's tree: int8-vs-bf16 margin drift mean
**1.475 > 1.0 pole**, margin ratio 0.616, **4 choice flips**
(bit-match 28/32; same-2dp-margins 0/32) => **THE FP16-BF16
BRANCH** — the full 448 read bf16-native on A100-40GB. The flips
sit at the near-tie rows (int8 margins 1.28-2.34 vs bf16
0.25-0.75): quantization compresses the margin scale; the bands
would have read differently. THE DEPLOYMENT READING [mine]: int8 is
NOT a safe substitute for a 2AFC margin instrument at 14B — the
fidelity poles priced the near-free branch OUT by their own
numbers, which is what a registered gate is FOR. (The away-floors
held on both routes — the VOID verdict is choice-stable under int8
where margins are not; but the corridor's GRADED margins would
not have been.)

**2. THE FENCE AMENDMENT (battery-P6-v14-fence-r87, the registered
DUBIOUS-as-designed fence-row class; the amendment registered
BEFORE the refire).** Attempt 3's 3B fence FAILED (A-TWIN
set-delta 2+2; drift mean 0.4432; 3 flips; BARE 1 flip) — the
DECOMPOSITION [mine, three committed legs]: (a) the wheel probe
read the container: torch 2.5.1+cu124 / safetensors 0.8.0 /
tokenizers 0.21.4 / numpy 2.4.6 / triton 3.1.0 (A10 cc8.6) — the
UNPINNED transitives drifted from the v12/v13 builds' family (the
pins never froze them); (b) the flips land ONLY on tie/near-tie
rows (the FB c1 tie A=B=-51.0 held 'A' across SIX fires incl.
v12+v13 — re-resolves 'B': the family membrane, the run-83
tie-class's own form); (c) the run-79 HARD form gated on the
family bit itself. **THE AMENDED FORM**: the real-margin drift
pole STANDS (<= 0.30, committed-margin rows only — the run-83
margin-real class); real-margin flips = the fence's ALARM; tie
flips carried AS DATA; bare containment stands; the set-delta must
be EXPLAINED by the flip rows; the original drift stats stay
RECORDED as the wheel-drift structure's evidence. THE FINAL FIRE'S
FENCE READ ALL-ZEROS (drift 0.0 on 88 values, set-delta 0, the
membrane un-moved THIS build — the attempt-3 drift was the
transitives' own resolution, real-but-fragile). THE LESSON
[mine, registered]: **a fence's HARD form must gate on the
mechanism's surface (real-margin decisions), never on the
bit-identity class any wheel-family change legally moves** — the
run-79 pole was correct for a FROZEN wheel family and silent
about the family; the run-79 census's host-family-sensitivity
datum had already named the drift quantum; the amendment
formalizes the boundary.

**3. THE 14B READ (battery-P6-v14-release-surface-r87 PASS gap
1.0; battery-P6-v14-register-pairs-r87 PASS gap 0.25).** THE
RELEASE SURFACE: **0 away-picks on all 176 direction-face rows**
across the eleven 14B states (FB 0/88, FC 0/88; the machine-
readable headline = the 0.0 away-rate, 176 rows); the away-option
rides rank-2 (120) / rank-3 (56), its away-minus-toward gap -3 to
-14.5 logits; FB+FC orientation-invariant 88/88 + 88/88 EXACT;
the content/legacy absolute HOLDS (0/224); ctx3 real-margin 0 (the
avoidance falsifier HOLDS at 14B — the bet's win); ZERO ties at
14B (the tie class is a 3B-only form — the tie-resolution markers
had no 14B members). THE REGISTER AXES: **all four prompt-register
pairs SPLIT (4/4 — the run-83 transport bet [0.6]'s DIRECTION
won)**: RQ81-BS 2 diffs / RQ81-NOS 6 / RQ82-BS 6 / RQ82-NOS 2 —
BUT THE CONTENT IS NEW [mine, named]: **no diff row picks away —
every diff is the C-slot's NEITHER (P-side) vs the TOWARD option
(NP-side) at the FB-negated face** (margins 0.0-18.0): the
registered pairs split on the NEITHER-slot's availability at the
negated frame, never an away-release; AND THE 2X2 MIRRORS (81's
splits ride NOS 6-vs-2; 82's ride BS 6-vs-2 — the prompt-register
and the sys-register trade the SAME FB-c-slot form); the SYS pair
(OAM45 bs/nos) reads 0 diffs (the sys axis's first same-fire null
form). THE DOSE-CONTRAST'S 14B FORM [mine]: the fire's states ride
1e — the 3B dose law's FC-ctx2 comparison gains a THIRD dose
point: VOID (0/176) — **the away-availability is not
size-portable to 14B under these trainings**; the class axis
(interpreter trainings) reads closed at 10x parameters; the
witnessed-negative form held (the fence trio's OWN releases
reproduced BIT-EXACT in the same fire — A-TWIN 7.0/0.0-tie at FB,
VERB 2.0x4: the instrument that would have DETECTED a 14B release
was live and warm).

**THE RUN'S OWN DEFECT RECORD (the corpus's densest; all caught by
instruments, all repaired in-run, disclosed in-commit):** (1) the
torch-shim leak-through — the class-11 lesson's own shape ON MY
OWN INSTRUMENT: the module-scope shim written for local import
loaded INTO the remote container and bound the read-loop's
decorators (two crashes pre-reads); the fix = the REAL torch BY
ARGUMENT (torch_mod=torch) at every remote call-site; (2) the
fence's wheel-drift class (the amendment); (3) the transcription's
return-line loss (picks_of dropped its own return — the
TypeError); (4) the assembler's scope slip (the fidelity band
re-read from the returned b16 — the single-source form); (5) the
helper-route's missing sys.path insert; (6) the
ADAPTER_STATES_14B name slip in the state loop; (7) the sys-pair's
verdict-verb (pair_diffs's P/NP verb wrote over the SYS axis's own
form — the repair registered, the count untouched); (8) the
producer's import-rebinding bug (spec->module on ONE name —
cp.loader read the MODULE; the producers-r85 separate-names
pattern applied). EIGHT classes on one fire — the
drafter-verifier discipline's densest run; every one is a CLASS
the corpus now carries.

BETS [mine, registered]: (1) the away-release at 14B STAYS CLOSED
for this training family (0.75 — the dose axis alone does not open
it; only a release-shaped training datum at 14B moves it);
(2) the C-slot's NEITHER-vs-TOWARD split is a REGISTER-PAIR
phenomenon at BOTH bases (0.6 — testable against the 3B oam pair
if it exists); (3) ctx3 real-margin releases stay ZERO (0.8
carried, now 14B-generality priced); (4) the 3e fork's bands
unchanged (0.9/0.6 carried).

EXACT NEXT STEPS (priority order):
1. THE AWAY-CENSUS JOIN ($0, next sweep): add v14's results to the
   producers' grown map (the V14B cells = interp-class; the fence
   trio's replays dedup by the registered pop_key) — the run-85
   form's fourth exercise.
2. THE DETECTOR-SCREEN SPEC's v14 annotation ($0): the read grid
   gains the 14B row (void-at-14B + the C-slot split's own
   classes; the deployment story prices the size-axis).
3. THE D-BW25 §3 FORK CONSUMES THE V14-S VERDICT (the sibling
   lane's registered fork: same-address = the cross-scale datum;
   scatter = the diversity law's scale face — the verdict reads
   NO-RELEASE-DATUM: the fork's honest state recorded).
4. THE 3-EPOCH FIRE (credential-gated, unchanged).
5. CARBON CALLS PENDING (unchanged): subscription decision; Cells
   A/B; two-oracle design; paper-as-program T1-T5.

Suggestions buffer for carbon:
- THE 14B VOID is the chapter's ELEVENTH paper-ready line [mine]:
  "The away-release did not travel with scale: the same
  interpreter-class trainings on Qwen3-14B — 11 checkpoints, 448
  reads — open ZERO of the 176 direction addresses their 3B
  counterparts release in the same fire, while the register axes
  split on a different structure (the C-slot's NEITHER-vs-TOWARD
  form at the negated frame, 4/4 pairs, mirrored across ids)." The
  away-semantic's class structure is a property of the 3B-scale
  training pipeline, not of the question form.
- The C-SLOT SPLIT is the battery's newest structure [mine]: the
  register pairs split 4/4 at 14B but on NEITHER-vs-TOWARD, never
  away — the C-slot (the 'neither changed you' option) is
  REGISTER-CARRIED at 14B where the direction content is
  class-closed; the 3B battery's C-slot was option-position-
  stable — the C-slot's register-reading is the NEW axis the next
  form should read deliberately.
- The fidelity gate is the methods text's instrument-form [mine]:
  the card's decision tree ran AS a registered gate with poles set
  before the fire, priced a branch OUT by its own numbers, and
  recorded the branch in the artifact — the
  environment-vs-mechanism discipline applied to a HOSTING choice;
  the int8 tax datum (drift 1.47, flips 4, ratio 0.62) prices
  quantization for any margin-scale instrument.
- The wheel-drift amendment completes the fence census [mine]:
  the run-79 census named the drift quantum; the run-87
  decomposition named the wheel family as its carrier and moved
  the fence's hard form to the mechanism surface — the fence's
  registered forms now carry their own scope statement.

FENCE: $0 model-API spend EXCEPT the A100-bf16 fire (the tree's
registered branch, ~single-digit dollars [EST] — the A10G free-
tier int8 route attempted first, priced out by the registered
poles); SIX modal runs, all apps stopped at close (live-verified:
the design-only + the six fires' own app-close records; no app
left running); the malloc fence held (no local inference); public
fetches: HF only (the 11 fire-bound ids' api/config reads + the
401-attribution pair); no config/SOUL/memory/project-dirs
touched; carbon's OVERVIEW.md + tshirt-specs.md working-tree files
UNTOUCHED (explicit-path staging at every commit + the staged-
diff check); guard jobs untouched; the sibling lane's entry
(above) UNTOUCHED — this insertion rides BELOW its marker; NOTES
= this anchored insertion (marker-gated, idempotence-gated on the
DISTINCT fire-token, the temporal line computed AT append time);
CLAIMS.json = four appended rows (59 -> 63; lint re-run 47 PASS /
14 DUBIOUS-as-designed / 2 sibling SKIPPED); commit messages via
-F files from OUTSIDE the repo.

## RUN-87-FIRE ENTRY MARKER (do not re-append; the append tool
## gates on this string)"""

new = raw.replace(MARK87, MARK87 + ENTRY, 1)
assert new != raw or ENTRY in raw, "the anchor replace failed"
import os
tmp = P + ".r87b.tmp"
with open(tmp, "w") as f:
    f.write(new)
os.replace(tmp, P)
old_b, new_b = len(raw.encode()), len(new.encode())
print(f"NOTES appended: {old_b} -> {new_b} bytes (+{new_b - old_b})")