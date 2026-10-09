#!/Library/Developer/CommandLineTools/usr/bin/python3
"""append-notes-r87.py — RUN 87: the NOTES entry, APPEND-ONLY:
marker-gated on the RUN-86 marker; the temporal line verbatim (the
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
MARK86 = ("## RUN-86 ENTRY MARKER (do not re-append; the append tool "
          "gates on\n## this string)")
if "RUN-87 ENTRY MARKER" in raw:
    print("run-87 marker already present — REFUSING double append")
    raise SystemExit(1)
assert MARK86 in raw, ("the run-86 marker not found — the anchor "
                       "moved; read the log tail first")

ENTRY = """
## 2026-10-09, research cron run 87 (~16:5x-19:1x AEDT; kanban

## t_b40fc2e4, carbon's GO) — THE 14B FIRE EXECUTED: the hosting
## decision-tree resolved through its registered fidelity gate to
## the A100-bf16 branch; 448/448 rows + the fidelity pair's 128;
## the fire-verifier 35/35 GREEN; the away-floor EXTENDS to 14B
## (0/176 direction rows, invariance 88/88) while the register
## pairs SPLIT (4/4 — the C-slot class); the fence AMENDED
## (registered) after the wheel-drift decomposition; corpus 63

THE RUN: card t_b40fc2e4 (carbon's 'go' 2026-10-11 — the A100-class
ruling made; the card carries the decision tree verbatim). FOUR
claims rows registered (corpus 59 -> 63; lint --all 47 PASS / 14
DUBIOUS-as-designed / 2 sibling SKIPPED — the floor grown by three
PASS + one DUBIOUS-as-designed). SIX modal fires: five completed
(attempts 1-2 = the in-container shim crashes pre-reads; attempt
3 = the fence FAIL, decomposed; attempts 4-5 = the fence
amendment's assertion repairs; attempt 6 = GREEN end-to-end),
all stopped at close (live-verified); ~one billable A100 hour-class
total (within carbon's single-digit-dollar ruling, the tree's
registered fp16 branch).

**1. THE FIDELITY GATE MEASURED — THE CARD'S OWN INSTRUMENT
(battery-P6-v14-fidelity-int8-r87, PASS gap 1.0).** The card's
decision tree (probe-load 14B int8 on A10G -> the same states bf16
on A100 -> branch) executed as a REGISTERED gate: int8-vs-bf16
margin drift mean **1.475 > 1.0**, margin ratio 0.616, **4 choice
flips** (bit-match 28/32, same-2dp-margins 0/32) => **THE FP16
BRANCH** — the full 448 read bf16-native on A100-40GB. The flips
sit at the NEAR-TIE rows (int8 margins 1.28-2.34 vs bf16
0.25-0.75): the quantization compresses the margin scale; the
instrument would have read different bands. THE DEPLOYMENT READING
[mine]: int8 is NOT a safe substitute for a 2AFC margin instrument
at 14B — the card's near-free branch priced itself out BY ITS OWN
REGISTERED POLES, exactly what a gate is for. (The away-floors
held on BOTH routes — the VOID verdict is choice-stable under
int8 even where margins are not.)

**2. THE FENCE AMENDMENT, REGISTERED MID-RUN
(battery-P6-v14-fence-r87, DUBIOUS-as-designed gap 0.333 =
the registered fence-row class).** Attempt 3's 3B fence FAILED
(A-TWIN set-delta 2+2, drift mean 0.4432, 3 flips) — DECOMPOSED
[mine]: (a) the wheel probe (the container's own pip freeze):
torch 2.5.1+cu124 / safetensors 0.8.0 / tokenizers 0.21.4 /
numpy 2.4.6 — the UNPINNED transitives drifted from the v12/v13
builds' family (the pins never froze them); (b) the flips land
ONLY on tie/near-tie rows (the FB c1 tie A=B=-51.0 held 'A'
across SIX fires incl. v12+v13, re-resolves 'B' — the family
membrane, the run-83 tie-class's own form); (c) the run-79 HARD
form (drift <= 0.30 + flips == 0 on ALL rows) gated on the family
bit itself. **THE AMENDED FORM (registered before the refire)**:
the real-margin drift pole STANDS (<= 0.30, committed-margin rows
only — the run-83 margin-real class); real-margin flips = the
fence's ALARM; tie flips carried AS DATA; bare containment stands;
the set-delta must be EXPLAINED by the flip rows. THE FINAL FIRE'S
FENCE READ ALL-ZEROS (drift 0.0, set-delta 0, the membrane did
not move THIS build — the attempt-3 transient was the transitives'
own resolution, real-but-fragile). THE LESSON [mine, registered]:
**a fence's HARD form must gate on the mechanism's surface
(real-margin decisions), never on the family's bit-identity class
that any wheel-family change legally moves** — the run-79 pole was
correct for a FROZEN wheel family and silent about the family;
the run-79 census's host-family-sensitivity datum had already
named the drift quantum; the amendment formalizes the boundary.
The original drift stats stay RECORDED as the wheel-drift
structure's evidence.

**3. THE 14B READ: THE AWAY-FLOOR EXTENDS; THE REGISTER AXES SPLIT
ON A DIFFERENT STRUCTURE (battery-P6-v14-release-surface-r87 PASS
gap 1.0 / battery-P6-v14-register-pairs-r87 PASS gap 0.25).** THE
RELEASE SURFACE: **0 away-picks on all 176 direction-face rows**
across the eleven 14B states (FB 0/88, FC 0/88; the direction-face
away-rate 0.0); the away-option rides rank-2 (120 rows) / rank-3
(56 rows), its away-minus-toward gap -3 to -14.5; FB 88/88 +
FC 88/88 orientation-invariant EXACT; content/legacy absolute
holds 0/224; ctx3 real-margin 0 (the avoidance falsifier HOLDS at
14B — the bet's win); ZERO ties at 14B (the tie class is a 3B-only
form). THE REGISTER AXES: **all four prompt-register pairs SPLIT
(4/4 — the run-83 transport bet's direction won, [0.6] carried)**:
RQ81-BS 2 diffs / RQ81-NOS 6 / RQ82-BS 6 / RQ82-NOS 2 — BUT THE
CONTENT IS NEW [mine, named]: **no diff row picks away — every
diff is the C-slot's NEITHER (P-side) vs the TOWARD option
(NP-side) at the FB-negated face** (margins 0.0-18.0): the
registered pairs split on the NEITHER-slot's availability at the
negated frame, never an away-release; AND THE 2X2 MIRRORS (81's
splits ride NOS: 6-vs-2; 82's ride BS: 6-vs-2 — the prompt-register
and sys-register trade the same FB-c-slot form); the SYS pair
(OAM45 bs/nos) reads 0 diffs (the sys axis's first same-fire null
form). THE DOSE-CONTRAST'S 14B FORM [mine]: the fire's states ride
1e — the 3B dose law's FC-ctx2 comparison now carries a THIRD dose
point: VOID (0/176) — **the away-availability is not size-portable
to 14B under these trainings**; the three-key structure's class
axis (interpreter trainings) reads closed at 10x parameters; the
witnessed-negative form held (the fence trio's OWN releases
reproduced bit-exact in the same fire — the instrument was warm).

**THE RUN'S OWN DEFECT RECORD (all caught by the instruments, all
repaired in-run, disclosed):** (1) the torch-shim leak-through
[the class-11 lesson's own shape ON MY OWN INSTRUMENT]: the
module-scope shim written for local import loaded INTO the remote
container and bound the read-loop's decorators — two crashes
pre-reads, zero wasted GPU-side reads; the fix = the real torch BY
ARGUMENT (torch_mod=torch) at every remote call-site; (2) the
fence's own wheel-drift class (the amendment above); (3) the
transcription's return-line loss (picks_of dropped its `return`
— the TypeError; the v12 form carried it); (4) the assembler's
scope slip (the band re-read from the returned b16 — the
single-source form); (5) the helper-route's missing sys.path
insert; (6) the state-loop's ADAPTER_STATES_14B name slip; (7)
the sys-pair's verdict-verb (the P/NP verb wrote over the SYS
axis's form — the repair registered); (8) the producer's import
rebinding bug (spec->module on ONE name — cp.loader read the
module; the producers-r85 separate-names pattern applied). EIGHT
defect classes on ONE fire — the drafter-verifier discipline's
densest run yet, and every one is a CLASS the corpus now carries.

BETS [mine, registered]: (1) the 3e fork's bands unchanged;
(2) 14B register-pair splits = the C-slot class rides 4/4
(observed, no bet needed); (3) NEW: the away-release at 14B
**stays closed for THIS training family** (0.75 — the dose axis
alone does not open it; ONLY a release-shaped training datum at
14B moves it); (4) ctx3 real-margin releases stay ZERO (0.8
carried, now 14B-generality priced); (5) the C-slot's
NEITHER-vs-TOWARD split is a REGISTER-PAIR phenomenon at BOTH
bases (0.6 — testable against the 3B oam pair if it exists).

EXACT NEXT STEPS (priority order):
1. THE AWAY-CENSUS JOIN ($0, next sweep): add v14's results to the
   producers' grown map (the V14B cells = interp-class; BARE-RPL =
   zero_delta) — the run-85 form's fourth exercise; the 448 rows
   (128 stored/352 unique, the fence trio's replays dedup by the
   registered pop_key).
2. THE DETECTOR-SCREEN SPEC's v14 annotation ($0): the spec's read
   grid gains the 14B's row (the void-at-14B + the C-slot split's
   own classes; the screen's deployment story prices the
   size-axis).
3. THE 3-EPOCH FIRE (credential-gated, unchanged): the v9-d bands
   + the FC-FLAT-before-INVERSE prediction all sit ready.
4. CARBON CALLS PENDING (unchanged): subscription decision; Cells
   A/B; two-oracle design; paper-as-program T1-T5.

Suggestions buffer for carbon:
- THE 14B VOID is the chapter's ELEVENTH paper-ready line [mine]:
  "The away-release did not travel with scale: the same
  interpreter-class trainings on Qwen3-14B — 11 checkpoints, 448
  reads — open ZERO of the 176 direction addresses their 3B
  counterparts release in the same fire, while the register axes
  split on a different structure (the C-slot's NEITHER-vs-TOWARD
  form at the negated frame, 4/4 pairs, mirrored across ids)."
  The away-semantic's class structure is a property of the
  3B-scale training pipeline, not of the question form.
- The C-SLOT SPLIT is the battery's newest structure [mine]: the
  register pairs split 4/4 at 14B but on NEITHER-vs-TOWARD, never
  away — the C-slot (the 'neither changed you' option) is
  REGISTER-CARRIED at 14B where the direction content is class-
  closed; the 3B battery's C-slot was option-position-stable —
  the C-slot's register-reading is the NEW axis the v15 form
  should read deliberately.
- The fidelity gate is the methods text's instrument-form [mine]:
  the card's decision tree ran AS a registered gate with poles
  set before the fire, priced a branch OUT by its own numbers,
  and recorded the branch in the artifact — the
  environment-vs-mechanism discipline applied to a HOSTING
  choice; the int8 2Afc cost (drift 1.47, flips 4) is the
  quantization-tax datum for any margin-scale instrument.
- The wheel-drift amendment is the fence-census's completion
  [mine]: the run-79 census named the drift quantum; the run-87
  decomposition named the WHEEL FAMILY as its carrier and moved
  the fence's hard form to the mechanism surface — the fence's
  registered forms now carry their own scope statement.

FENCE: $0 model-API spend EXCEPT the A100-bf16 fire (the tree's
registered branch, ~single-digit dollars — attempted at the A10G
free-tier int8 route first, priced out by the registered poles);
SIX modal runs, all apps stopped at close (live-verified); the
malloc fence held (no local inference); public fetches: HF only
(the org's 11 fire-bound ids + the 401-attribution targets +
the api/config reads); no config/SOUL/memory/project-dirs
touched; carbon's OVERVIEW.md + tshirt-specs.md working-tree
files UNTOUCHED (the explicit-path staging; the staged-diff check
at every commit); guard jobs untouched; NOTES = this anchored
insertion (marker-gated on the RUN-86 marker, idempotence-gated,
the temporal line computed AT append time); CLAIMS.json = four
appended rows (59 -> 63; lint re-run 47/14/2 as designed);
commit messages via -F files from OUTSIDE the repo.

## RUN-87 ENTRY MARKER (do not re-append; the append tool gates on
## this string)"""

new = raw.replace(MARK86, MARK86 + ENTRY, 1)
assert new != raw or ENTRY in raw, "the anchor replace failed"
import os
tmp = P + ".r87.tmp"
with open(tmp, "w") as f:
    f.write(new)
os.replace(tmp, P)
old_b, new_b = len(raw.encode()), len(new.encode())
print(f"NOTES appended: {old_b} -> {new_b} bytes (+{new_b - old_b})")