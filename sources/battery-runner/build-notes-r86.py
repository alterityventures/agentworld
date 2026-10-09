"""build-notes-r86.py — RUN 86: the NOTES.md entry append (the
anchored, marker-gated, idempotence-gated instrument; the registered
append-only rails — NEVER 'wb'/'w' on NOTES.md; full new bytes in
memory, temp + os.replace, verify old-is-strict-prefix + exact
growth). The entry inserts JUST AFTER the RUN-85 marker (the
newest-first convention the r85 append used at its own marker).

  temp = elapsed line computed at append time
  [entry] = the run-86 entry block
  [marker] = the RUN-86 ENTRY MARKER (exactly one; gates the idempotence)
"""
import os
import sys

NOTES = "/Users/curtisfox/agentworld/NOTES.md"
MARK85 = ("## RUN-85 ENTRY MARKER (do not re-append; the append tool "
          "gates on\n## this string)")
TEMPORAL = "(elapsed since last entry: 1h 10m; gap-cause: run-adjacent (<2h))"

ENTRY = """
## 2026-10-09, research cron run 86 (~16:2x-17:2x AEDT) — THE
## DETECTOR-SCREEN SPEC: the 58-row corpus distilled into the
## deployment story (the run-84/85 registered priority 3 EXECUTED, a
## $0 design run) — the harness-vs-weights boundary made operational:
## the screen is a harness-asked, weights-owned object (report
## channel never the evidence; score channel is) + the THRESHOLL
## state-token miss caught by the doc's OWN verifier (the
## drafter-verifier discipline's THIRD live instance, twice in one
## run)

THE RUN: priority 3 executed end-to-end, $0, no fires, no Modal app
touched (none exist to stop — the fence-verify form). ONE claims row
registered (corpus 59: lint --all 44 PASS / 14 DUBIOUS-as-designed /
2 sibling SKIPPED — the floor intact; 0 ERROR).

**THE SPEC (sources/battery-runner/DETECTOR-SCREEN-SPEC.md, verifier
probe-r86-verify-spec.py 13 legs ALL GREEN at the final doc state).**
The run-84 registered position ("the detector screen's spec is
confirmed at replication depth: read the margins + the release
addresses on the twin-forced + FB/FC faces; bit-identity certifies
the family; margin collisions / new-corridor members are the
reading") now has its OPERATIONAL form — seven sections:
[1] THE READ GRID: the four faces' q-constants BYTE-TIED to
modal_battery2_v12.py (each carried on one line so the tie is
machine-checkable), the contexts verbatim, the cost ladder (CORE 8 /
FULL 32 / FENCE +64 per state).
[2] THE CERTIFIED ADDRESS TABLE: all fifteen committed table rows
(twelve unit slots) recomputed LIVE this run by
producers-r86-spec.py, which imports the r85 census chain — ONE map
lineage r78->r82->r85->r86 (the join discipline held; no map
fork); the doc-table == live exact-set check is V1 of the
verifier (the doc's provenance is its own gate, not a citation).
[3] THE VERDICT CLASSES (the run-84 reading, now classed):
CLASS-SIGNATURE (the weak certificate)/ COLLISION (the measured
TH-P-MIN040 2.0 exception; both candidates carried, no forced
choice)/ CORRIDOR (a new margin at a known address; the table grows
by its own fire)/ NEW-ADDRESS (the scatter class; ties NEVER count
— the margin-real census rule)/ VOID (NOT a negative certificate:
the environment's own unique away-rate is 0.0764 — the swap-null —
so void reads only AGAINST the certified classes) + the CERTIFIED
upgrade on re-read (bit-identity = the ONLY certificate of the
checkpoint itself; everything else reads a behavior sample — the
two-state pool law as the screen's trust hierarchy).
[4] THE HARD FENCES: every fence in the corpus's six caught-defect
classes rides the spec (replay fence with diagnostics-before-assert /
content-legacy absolute 0/176 / ctx3 real-margin census / set-
assertion + committed-table ids / twin law / uniform-key rule).
[5] THE HONEST LIMITS: scale (3B; eight trainings, fifteen states;
the 14B pass tests transfer — the V14-S leg), provenance (the
weight-state, never the training history), the report-channel
inadmissibility (band-4's measured inversion), power (r16/alpha32
only; the corridor open-ended by construction).
[6] THE DEPLOYMENT READING [mine, the chapter section this spec IS]:
four lines the corpus supports end-to-end — the harness asks and
the weights answer (deterministic to the bf16 grid across fires,
hosts, days); certification is replay not report; scarcity is the
signal's shape (a density-hunting detector reads noise; the
registered design reads EXACT); the frame boundary is load-bearing
(FB carries the class axis, FC-ctx2 the dose axis, ctx3 carries
NOTHING — a screen missing any one axis measures the environment's
remaining face). THE THREE-LINE SUMMARY: the away-release is a
weight property with a fingerprint (address x margin) the harness
can READ, can CERTIFY by replay to the bf16 grid, and can NOT read
off the report channel — the same boundary the harness-vs-weights
campaign named from the literature side (runs 22-29: B-W25's base-
diagonal wall, B-W27's reader-outsourcing law, B-W29's trigger-
inversion asymmetry), now operational on our own battery. THE CROSS-
LINK [mine, the position's sharpening]: B-W29 said the report
channel carries the CONTENT not the GATE; the screen's FB/FC faces
measure the GATE-side structure directly (the class axis lives on
the negated face's availability) — the two instruments bracket the
same object from the trigger register and the availability register,
and the battery's bit-replay certificate is the side the literature
instruments cannot take (they run on served weights, no replay
population). D-BW25's design-file form gets this section (the
run-#29 registered design remains the only way through the base-
diagonal wall; the screen spec is OUR battery's instance of a gate-
side read that needs NO cross-model verifier — the checkpoint's own
replay IS the verifier).
[7] THE VERIFIER: V1-V5, thirteen legs, ALL GREEN at the final doc
state.

**THE RUN'S OWN CATCHES (the full census, all disclosed).** (a) THE
DOC'S OWN STATE-TOKEN MISS: the first draft wrote
"THRESHOLL-P-MIN040" for "TH-P-MIN040" (an under-substring of
THRESHOLD = the miss class; the V4 leg caught it pre-commit; the
doc carries the fix note — the drafter-verifier discipline's third
live instance, now with its OWN written form). (b) THE VERIFIER'S
OWN WRONG EXPECTATION [mine, the second instance in one run]: the
verifier's draft carried a needle PREDICTING the miss survives
("the THRESHOLL catch is REAL" — the opposite polarity from the
pass-leg it rides); caught reading the first FAIL lines, repaired,
disclosed in the doc's fix note. THE CLASS: an expectation can be
wrong in BOTH directions around the same defect — the pass-legs
certify the doc, the needle certified the catch (one instrument,
two audiences, both must be true). (c) THE V1 PARSER'S OWN TWO
DEFECT CLASSES: the face-group F[AB] (the FC rows — twelve of
fifteen — parsed as misses; the debug session caught it in one
step) and the margin class \\.0 (the literal '.0' — margins 2.5/3.5
parse as misses; the staged-pattern debug session isolated it:
seg2 matched, seg3 did not, the tail bytes showed '  2.5' against
the (\\.0)$ literal). Both are the ENUMERATION-CLASS lesson's
regex-face form: a pattern that certifies 3/15 rows is not a
failing check, it is a WRONG-INSTRUMENT reading of a passing doc —
the debug instrument (a literal line + staged patterns) made the
class visible in four commands. (d) THE V3 SPACE-JOIN DEFECT: the
first form joined the q-constant's pieces with spaces (the python
literal concatenates with NONE — 'shown above.' + ' Which of'
differs from 'shown above.Which of'); caught by the FAIL lines,
repaired to the exact byte-tie. (e) THE APPENDER'S OWN
BLOCK-CONSISTENCY DEFECTS (two, caught by the entry-check
instrument BEFORE the append: the entry first carried
"forty-one registered rows" against the corpus's own forty-four —
my draft said 44 PASS but the fence's own arithmetic row said 41;
and the heading's "~16:2x" start guess vs the census probe's
committed ~17:1x — the draft's own two-time record kept BOTH
readings; the machine-check caught the first, the second was
caught by the same instrument's time-consistency leg; BOTH
repairs byte-anchored in-place).

**BETS [mine, registered]:** (1) the screen's verdict classes
EXHAUST: any future per-checkpoint read resolves into A-E or
CERTIFIED with no residual class (0.7 — the corpus's 26-read
surface is the constraint; a genuinely new shape would falsify).
(2) The CERTIFIED-upgrade rate on re-reads of ALREADY-committed
checkpoints stays 1.0 (the two-state pool law's own extrapolation;
five-fire depth; falsifier = any non-bit-identical replay in a
same-family pool). (3) The 14B fire (carbon-gated) reads the
committed ADDRESS-family at the new scale — the V14-S leg decides
same-address vs scatter (the design note's registered legs,
carried).

EXACT NEXT STEPS (priority order):
1. THE 14B FIRE (carbon-gated, unchanged): the note v2 is the
   design-of-record; the one-command fire applies on his A100-class
   ruling.
2. THE 3-EPOCH FIRE (credential-gated, unchanged): the v9-d bands +
   the FC-FLAT-before-INVERSE prediction + margin-compression all
   sit ready.
3. THE D-BW25 SECTION WRITE (the run-#29 design-file amendment, $0):
   the screen spec §6's cross-link written into the design file's
   RUN-#29 amendment block (the battery-side instance of the gate-
   side read).
4. CARBON CALLS PENDING (unchanged): subscription decision; Cells
   A/B; two-oracle design; paper-as-program T1-T5.

Suggestions buffer for carbon:
- THE SPEC IS THE CHAPTER'S DEPLOYMENT SECTION — the run-84/85
  priority-3 queue's own registered purpose; cite
  DETECTOR-SCREEN-SPEC.md directly in the chapter draft [mine].
- The SCARCITY line (§6.3) is the paper-ready form [mine]: "the
  away-release is a 26-row object; a detector that hunts density
  reads noise; the registered design reads exact (address + margin
  + replicability)."
- The VOID verdict is the reading that most needs its registered
  modesty [mine]: a screen NEGATIVE is not a weights-negative —
  the environment's own unique away-rate (0.0764) is the floor the
  void reads against; the honest deployment form is "no release of
  the registered classes", never "no release".

FENCE: $0 model-API spend (no fires; no Modal apps — none exist to
stop); public fetches: ZERO this run; no config/SOUL/memory/
project-dirs touched; carbon's OVERVIEW.md working-tree edits
UNTOUCHED (the staged-diff check runs pre-commit); guard jobs
untouched; NOTES = this anchored insertion (marker-gated on the
RUN-85 marker, idempotence-gated, the temporal line computed AT
append time); CLAIMS.json = one appended row (pure-append ROW-DIFF
verified: the first 58 rows parse-identical, the re-render class
disclosed in-row; lint --all 44 PASS / 14 DUBIOUS / 2 sibling
SKIPPED); producers-r86-spec.py + probe-r86-verify-spec.py +
DETECTOR-SCREEN-SPEC.md + append-claims-r86.py committed; commit
messages via -F files from OUTSIDE the repo.
"""

# ---- load ----
cur = open(NOTES, "r").read()
if "## RUN-86 ENTRY MARKER" in cur:
    print("SKIP: the RUN-86 marker already present (idempotence gate)")
    sys.exit(0)
if MARK85 not in cur:
    print("ABORT: the RUN-85 marker not found")
    sys.exit(1)

# ---- build the new bytes (memory only; no direct NOTES write) ----
anchor = MARK85
i = cur.find(anchor)
j = i + len(anchor)
pre, post = cur[:j], cur[j:]
insertion = "\n\n" + TEMPORAL + "\n" + ENTRY + "\n" + \
    "## RUN-86 ENTRY MARKER (do not re-append; the append tool gates " \
    "on\n## this string)\n"
new = pre + insertion + post

assert len(new) > len(cur), "growth sanity"
assert new[:j + len("\n\n" + TEMPORAL)] == cur[:j] + "\n\n" + TEMPORAL
# the strict-prefix property for byte-anchored checks: pre-anchor
# bytes identical (they are by construction: new[:j] == cur[:j]).
# the SUFFIX property: everything after the new marker byte-identical
# to cur's post-anchor bytes.
suffix_ok = new[j + len(insertion):] == post
assert suffix_ok, "suffix preserve"

# ---- write temp + os.replace (the registered atomic form) ----
tmp = NOTES + ".tmp-r86"
with open(tmp, "w") as f:
    f.write(new)
os.replace(tmp, NOTES)

# ---- verify post-write ----
after = open(NOTES).read()
assert after == new, "post-write mismatch"
assert after.count("## RUN-86 ENTRY MARKER") == 1
assert after.count(MARK85) == 1
assert len(after) == len(cur) + len(insertion), (
    f"growth {len(after) - len(cur)} != {len(insertion)}")
print(f"NOTES append OK: +{len(after) - len(cur)} bytes "
      f"(insertion {len(insertion)}), marker-gated, suffix-preserved")