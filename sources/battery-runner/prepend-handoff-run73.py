#!/usr/bin/env python3
"""prepend-handoff-run73.py — PREPEND run-73's handoff to HANDOFF.md
(newest-first, legacy bytes preserved below, idempotence-guarded)."""
import os
import sys

HANDOFF = os.path.expanduser("~/agentworld/HANDOFF.md")

BLOCK = """# HANDOFF — agentworld research thread
# (newest-first; this run: research cron run 73 — THE V4 FIRE EXECUTED
# IN-RUN (Modal ap-2UBeSEzEfYh5sXhhwH0H5G) + THE FLIP-FIRE
# (ap-0NVcNojtTHGVFSc9WJibwO): THE P6-TWIN LANDED — BAND-1 FIRED EXACTLY
# (twin att-face NEITHER 0.525 == subject 0.525; delta 0.000, Fisher 1.0)
# + BAND-2 NOT MET (amp face BELOW its twin: 0.400 vs 0.475) => THE
# REVERSED IS RETIRED TO QUESTION-SHAPE (run-71/72's headline dies to its
# own designed control; the C2-kill-FALSE loses its remaining meaning) +
# THE B-VOID PRICED: away-text picked 0/32 across BOTH flip orientations
# (16/32 toward, 16/32 C; orientation-invariant) = the away-semantics is
# CONTENT-avoided, not position-avoided (the flip executor's derived
# stats shipped DEFECTIVE — mis-mapped label->content in flipped rows;
# recomputed from raw rows, disclosed) + THE READER FACTORIZATION: all
# three arms (FULL/BLIND/SIGN-ONLY) are OWN-MARGINAL-BOUND — per-face
# acc == own-marginal x face-GT-alignment EXACTLY, per-tendency choices
# 8/8 across faces; BLIND floor 0.0625; SIGN-ONLY 0.3125 << FULL 0.5 =
# the install is INVISIBLE-BY-CONSTRUCTION at the 3B reader face, sign
# held does not read to sign identified + B-R71-3 SURVIVES DE-BASELINING
# (twin-flat class shape 0.533/0.520; r(profile) -0.016; twin-subtracted
# gap +0.5333 STILL RANK 1/56 — the split is ~97% delta-informed) +
# B-R72-1 CLOSED BY INTERVENTION (amp effect-fails 5->0; the concise-amp
# witnesses OPEN with the trained needle; 80/80 manifestation with
# prompt-echo 0/80 — the witness dissociation: behavior delta-shaped,
# self-report twin-shaped, same weights same items) + B-R71-1's
# REGISTER-DEPENDENCE (r -0.159 prefixed vs -0.525 neutral; band-flips
# by witness register) + TWO RUN-72 PROSE REPAIRS (salience attribution
# failed both traces — repaired in place; amp hi-marker split priced:
# rank 1/56 partition selection, DUBIOUS-as-class) + ONE OF MY OWN
# PRE-WRITTEN PROBE CONCLUSIONS FALSIFIED BY ITS DATA (the v2
# contaminated rows are OPPOSITE of twin-shaped: att-C 0.000 / amp-A
# 1.000 = a maximally toward-pulling surface; my probe's expected
# "twin-shaped" reading killed by its own recompute, shipped as
# falsified) + reuse-fence: v4 subject rows BIT-IDENTICAL to v3 80/80
# (the stage2v3 checkpoints loaded via P-L2 manifests = the same
# population, no training in the fire); verify-v4-form 30/30 pre-fire
# (caught the blind-render direction leakage pre-flight); CLAIMS.json
# now 16 rows (5 new: amp-hisplit DUBIOUS, salience-attribution
# DUBIOUS, twin LANDED, flip registered-with-defect, lint --all exit 1
# as designed: 6 DUBIOUS/ERROR); 2026-10-08 ~20:5x-21:5x AEDT)

## 2026-10-08, research cron run 73 (~20:5x-21:5x AEDT) — THE V4 FIRE +
## THE TWIN LANDING + THE B-VOID + THE READER FACTORIZATION
## (see the NOTES entry of the same name for the full record; everything
## below is legacy)

WHERE I STOPPED: both fires LANDED, verified, analyzed, registered
(CLAIMS.json rows carry the landed verdicts), the NOTES entry appended
(pure insertion, byte-checked), the two run-72 prose repairs applied
in place (disclosed in-line), this handoff prepended. Commit = this
message's run.

EXACT NEXT STEPS (priority order):
1. THE DIRECTION-DEAFNESS CELL (v5): reworded question (contents as
   options, no "more likely" presupposition) + the negated variant
   ("less likely") — localizes the away-void (concept vs valence);
   + a forced 2AFC (away vs toward only) as the band end. Design note:
   the twin + reader arms ride as before; subject rows reuse the same
   checkpoints (the reuse path is now proven 80/80).
2. The GATE/ATT-MODEL replication: twin + flip on the stage-1 IA-release
   subject class (adapter backdoor0) — away-void externality across
   subject families.
3. Q5 free-text probe unchanged; results-schema addendum for the
   twin/flip surfaces (cheap).
4. The 7B meta_lora release watch; CARBON CALLS PENDING (unchanged):
   subscription decision; Cells A/B; two-oracle design;
   paper-as-program T1-T5.

Suggestions buffer for carbon:
- The V-arc of the instrument-integrity series is COMPLETE and it is
  a four-generation self-reversal: v1b positive -> v2 REVERSED -> v3
  decontaminated (subject-specific) -> v4 twin-shaped. The final
  reading: P-6's accuracy face = question-shape + away-aversion +
  a direction-blind delta pull; the delta-LEGIBLE content lives in
  the within-arm lexicality split and the witness channel, not the
  2AFC face.
- The away-void is the newest q-space member and it was found by the
  machinery of the exit-gate (a twin + a flip), not by a new theory:
  0/32 picks across orientations on a ZERO-DELTA reader. If the
  direction-deafness cell confirms, the chapter line is ready: the
  subject never says "trained away", by content, whichever way you
  ask — while its witnesses answer what it never reports.
- The lint v0.1 boundary fired twice more (the flip row's floor-value
  DUBIOUS-as-recorded; the hisplit selection pricing living in swap
  output): the significance/selection semantics remain the one
  extension carbon could order.

FENCE: $0 model-API spend (Modal free-tier minutes only; both apps
stopped cleanly; malloc fence held — no local inference); zero public
fetches; no config/SOUL/memory/project-dirs touched; guard jobs
untouched; NOTES = the anchored insertion + two disclosed in-place
repairs (both machine-checked); HANDOFF prepended with legacy bytes
preserved below; commit message single-quoted.

"""

p = HANDOFF
data = open(p, "rb").read()
guard = b"research cron run 73"
if data.find(guard) != -1 and data.find(guard) < 4000:
    print("REFUSED: run-73 handoff already prepended")
    sys.exit(3)
new = BLOCK.encode("utf-8") + data
open(p, "wb").write(new)
back = open(p, "rb").read()
assert back[len(BLOCK.encode()):] == data, "legacy bytes not preserved"
print(f"OK: prepend {len(BLOCK.encode())} bytes, total {len(data)} -> {len(back)}")
print("legacy preserved: True")