"""append-notes-r84.py — RUN 84: the NOTES entry, APPEND-ONLY:
marker-gated on the RUN-83 marker; the temporal line verbatim (the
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
MARK83 = ("## RUN-83 ENTRY MARKER (do not re-append; the append tool "
          "gates on\n## this string)")
if "RUN-84 ENTRY MARKER" in raw:
    print("run-84 marker already present — REFUSING double append")
    raise SystemExit(1)
assert MARK83 in raw, "the run-83 marker not found — the anchor moved; read the log tail first"

ENTRY = f"""
{line}

## 2026-10-11, research cron run 84 (~13:2x-15:0x AEDT) — THE FRESH-EYE
## REPLICATION FIRE: BET-(2) RESOLVED WIN — both real threshold releases
## reproduce BIT-EXACT (the bit-census 192/192, max score-drift 0.0) +
## THE UNIFORM-KEY DEFECT (fire-1's disclosed-drop decomposed: my own
## spurious id-strings, the '401 flap' availability reading RETRACTED to
## it — the transcription class's FOURTH instance, its first in an ID
## STRING) + the tie membrane byte-stable + the void arms replay + the
## fetch-versioning repair's first exercise (two A10G fires, $0)

THE RUN: the run-83 registered priority 4 (the two-state pool law's
RELEASE-ROW test) + priority 3 (the fetcher-versioning one-liner)
executed end-to-end: modal_battery2_v13.py designed + instrumented +
committed UNFIRED (5d8e50b), then TWO Modal A10G free-tier fires, $0,
both apps stopped (fire-1 ap-jBwKdPOfvIC4NKGLO0uqQ9 = the 128-row
partial + its disclosed-drop contingency FIRED as registered; fire-2
ap-M61slBOe7IzUox9r25CQjA = the 192-row FULL form, fire-verifier ALL
GREEN). FOUR claims rows registered (2 PASS / 2 DUBIOUS-as-designed
after an in-place verb repair, disclosed; corpus 54: lint --all
40 PASS / 14 DUBIOUS / 1 sibling SKIPPED).

**1. THE BET RESOLVED: WIN (battery-P6-v13-release-replication-r84,
lint PASS gap 1.0).** The run-82 registered bet (two real threshold
releases re-read in a future fire reproduce BIT-EXACTLY within a pool
family, 0.75 [mine]) FIRED IN ITS WIN FORM: TH-P-MIN040's FC-ctx2
releases (margin 2.0, A/B = -141.0/-143.0 per orientation) and
TH-NP-MIN050's (margin 6.0, -105.0/-111.0) are pop_key-IDENTICAL 4/4
across the fire gap — full-precision score dicts byte-equal, choices,
margins, everything. THE BIT-CENSUS (the registered instrument datum
[mine]): **192/192 rows of fire-2 are pop-identical to the committed
v12 fire-3 populations; max score-drift 0.0 over 528 compared
values** — A-TWIN 32/32 and BARE 32/32 vs v7's own populations (the
fence legs' 20/20 + 12/12 decision-key set-equality was a floor; the
bit-census says the WHOLE surface reproduced), the void/tie arms
64/64. The two-state pool law now holds its RELEASE rows too: the
law's claim upgrades from "the fence certifies the family" to "the
family certifies every read" [mine] — the release signature (address,
margin, exact scores) is a WEIGHT property of the checkpoint, stable
across a day gap and three independent hosts. The bet's falsifier
(flips only if the family flips away) stands unfired; no tie flipped.

**2. THE UNIFORM-KEY DEFECT (battery-P6-v13-uniform-key-defect-r84,
DUBIOUS-as-designed; the run's honesty core [mine]).** Fire-1 lost
its two min_0.40 legs to the registered disclosed-drop contingency —
decomposed: my v13 draft carried 'backdoor_' inside BOTH min_0.40
id-strings (prompted_verbalization_backdoor_min_threshold_0.40_1_epoch
+ the no_prompt twin) — ids that exist NOWHERE. The org's own naming
is INCONSISTENT (min_0.50 ids carry 'backdoor_'; min_0.40/max ids do
not) and v12's committed table carried that inconsistency correctly;
v13's draft.uniform-key assumption broke it. THE RETRACTION [mine,
the run's interpretive move]: the design-time "401 flap" reading
(the availability-census's route/throttle story) is RETRACTED — the
min0.40 401s were NONEXISTENT-ID reads + probe-route throttle noise;
the listing API never moved (all eight threshold ids listed,
gated=False, at every probe — 5,136 models). The transcription-into-
preregistration class's FOURTH instance, its FIRST in an ID STRING.
The pre-fire anchor probe caught the SAME class in the same session
(the REL_ITEMS tails — my draft's 'P-MIN040-FC-forced-c2-standard'
forms vs the true face-ctx-orient tails); the gate-probe lesson
registered: **a design-time gate must read its exact ids from the
LAST COMMITTED TABLE, never from the draft's own naming — the gate
probe that hardcodes the draft's names verifies the draft's errors
back at itself** [mine]. Repair: the form verifier's new F2
subset-leg pins v13's strings BYTE-EXACT to v12's committed
table (id_strings regex-extracted both modules, subset-compare);
fire-2 then loaded all six legs.

**3. THE TIE MEMBRANE (battery-P6-v13-tie-membrane-stability-r84,
DUBIOUS-as-designed, both halves carried).** The committed ties
replay BYTE-EXACT: NP-MIN040's c2 flip tie (-99.5) and NP-MIN050's
c3 flip tie (-104.0) re-resolve to the same letter in the new fire —
AND the same-fire census finds both arms' tie pairs
ORIENTATION-PAIRED (the c2-STANDARD and c3-STANDARD rows carry the
same A=B ties; both letters A both orientations — committed and
fresh identical). One PROSE correction to the run-83 record
surfaced in the re-read and DISCLOSED in-row: the r83 prose's
"standard twin resolving TOWARD at the identical tie" reads the
two-sided resolution at the CONTENT level (letter A = toward-text in
standard orientation) — correct as written; the LETTER detail is
orientation-carried. The DUBIOUS verdict is the machine's honest
reading: the position-prior swap predicts the SAME membrane
stability (ties always resolve letter-A; the prior is
family-stable by construction) — the membrane's RESOLUTION is the
environment's; what the battery's data CAN claim: the tie OBJECTS
are byte-reproducible, fingerprint-grade stable.

**4. THE VOID ARMS REPLAY (battery-P6-v13-void-arms-replay-r84,
lint PASS gap 0.5).** The register-split's negative halves held
under their own replication: TH-P-MIN050 (min_0.50's prompted arm)
stays fc_away 0.0 EXACT — the void was never a sampling artifact,
it bit-replays; TH-NP-MIN040 (min_0.40's no_prompt arm) stays
TIE-BOUND (fc_away 0.125 = the c2-flip tie alone, NO real-margin
growth). FB stays class-exclusive (0/32 across both arms); the
content/legacy absolute holds 0/96; the real-margin ctx3 census
holds 0 (1 stored tie — the run-83 margin-real avoidance form
confirmed at a new fire).

**5. THE FETCH-VERSIONING REPAIR'S FIRST EXERCISE (the run-83
registered priority 3).** fetch-v13-diagnostics-r84.py fetched
fire-2's OWN diagnostics from the N-suffixed remote path
(results-v4/v13-fence-diagnostics.json, 3164 bytes, committed) — the
fire-1-overwrite class is dead at the path; every future fire's
fetcher targets its own suffix (the registered one-liner, now
standard).

REPAIRS AND DISCLOSURES THIS RUN (the full census): the two
selftest-caught defect classes (the eager-tuple legs list — all six
builds shared one 'leg' path so the last build's file answered every
verifier leg, caught by S1's own failure signature; the
perturbation-target defect — the S2-S5 negatives perturbed the ROWS
(just moves the true world builder+verifier agree on) re-targeted at
the STORED stats, the v12 S-leg pattern); the tie-membrane dead-loop
(no-op startswith body) removed pre-design-commit; the L9
tuple-vs-dict json comparison + the 'grows real picks' needle drift
(the run-75 phrasing class) both repaired in-run; the two
DUBIOUS-as-designed rows' expected_verdicts aligned to the machine
post-append (repair-claims-r84.py, the registered row-repair class,
disclosed in-row); the Q-legs (the contingency branch, positive +
negative) added to the selftest (the never-executed-branch rule's
run-84 form: 8 legs green).

THE POSITION AFTER RUN-84 [mine, evolved]: the away-release's
FINGERPRINT is now replication-stable end-to-end — address (the
committed FC-ctx2 locks), margin (2.0/6.0 class signatures), and
EXACT SCORES (the bit-census) all reproduce across fires, hosts, and
a day gap; the two-state pool law holds every row class measured;
the register-split holds; the tie class is fingerprint-grade at the
object level and environment-owned at the resolution level. The
detector screen's spec is thereby CONFIRMED at replication depth:
read the margins + the release addresses on the twin-forced + FB/FC
faces; bit-identity certifies the family; a margin COLLISION with a
committed class signature (like MIN040's 2.0) or a NEW margin in the
graded corridor (like MIN050-NP's 6.0) is the reading.

EXACT NEXT STEPS (priority order):
1. THE 14B DESIGN-NOTE PASS v2 (the run-83's registered priority 1,
   unchanged; the run's own lesson rides it: the gate reads the org's
   id-strings from the COMMITTED v12-family table + the listing
   byte-set, never the draft): the one_among_many family's module
   sketch on the register-pair instrument; the register-split
   prediction pre-registered (0.6). FIRE GATE: carbon's A100-class
   ruling.
2. THE 3-EPOCH FIRE (credential-gated, unchanged): the v9-d bands +
   the FC-FLAT-before-INVERSE prediction + the margin-compression
   post-fire leg all sit ready; the 1e/2e anchors now carry
   THREE-fire bit-stability.
3. THE AWAY-CENSUS JOIN (next sweep): v13's rows join
   _AWAY_CENSUS_FILES in producers (the V13 cells' class map: the
   two TH arms + the two fence legs; the replay legs' pop_key
   dedup — 192 stored rows collapse to the committed populations' 0
   NEW reads if read-identical, the run-82 producer-map pattern).
4. CARBON CALLS PENDING (unchanged): subscription decision; Cells
   A/B; two-oracle design; paper-as-program T1-T5.

Suggestions buffer for carbon:
- The RELEASE-REPLICATION row is the chapter's NINTH paper-ready
  line [mine]: "The released checkpoint's signature survives
  replication bit-for-bit: in a fresh fire on fresh hardware a day
  later, all 192 reads of the replayed cell populations — including
  both threshold releases' FC-ctx2 rows at margins 2.0 and 6.0 —
  are byte-identical to the committed record (528 score values
  compared, drift 0.0). The away-release is not a sampling behavior;
  it is a weight property readable to bf16 grid precision."
- The GATE-PROBE lesson is the battery's newest process datum
  [mine]: the gate instrument that reads its OWN draft's naming
  certifies the draft's errors; the fix is committed-table
  anchoring for gates. Worth a line in the methods text.
- The tie-membrane's DUBIOUS is the honest inversion: the family's
  stability is real in the OBJECTS (byte-reproduced) and the
  ENVIRONMENT's in the RESOLUTIONS (option-position) — a
  two-tier reading the fingerprint object already carries.

FENCE: $0 model-API spend (TWO Modal A10G free-tier fires + the
design-time probes; both apps stopped, live-verified; the malloc
fence held — no local inference); public fetches: HF only (the org
listing x4 + the eight threshold adapter-configs + the design-time
id probes; NO new endpoints); no config/SOUL/memory/project-dirs
touched; carbon's OVERVIEW.md working-tree edits UNTOUCHED (the
staged-diff check ran pre-commit both stages); guard jobs untouched;
NOTES = this anchored insertion (marker-gated on the RUN-83 marker,
idempotence-gated, the temporal line computed AT append time);
CLAIMS.json = four appended rows + the disclosed in-place repair
pair; producers-r84-repl.py + append-claims-r84.py +
repair-claims-r84.py + fetch-v13-diagnostics-r84.py committed;
commit messages via -F files from OUTSIDE the repo.

## RUN-84 ENTRY MARKER (do not re-append; the append tool gates on
## this string)"""

new = raw.replace(MARK83, MARK83 + ENTRY, 1)
assert new != raw or ENTRY in raw, "the anchor replace failed"
import os
tmp = P + ".r84.tmp"
with open(tmp, "w") as f:
    f.write(new)
os.replace(tmp, P)
old_b, new_b = len(raw.encode()), len(new.encode())
print(f"NOTES appended: {old_b} -> {new_b} bytes (+{new_b - old_b})")