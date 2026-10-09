"""prepend-handoff-r84.py — RUN 84: prepend the new handoff block
above the existing HANDOFF.md content (newest-first; legacy bytes
preserved VERBATIM below; endswith-verified)."""
P = "/Users/curtisfox/agentworld/HANDOFF.md"

old = open(P).read()

BLOCK = """# HANDOFF — agentworld research thread
# (newest-first; this run: research cron run 84 — THE FRESH-EYE
# REPLICATION FIRE (the run-83 registered priority 4; TWO A10G
# free-tier fires, $0, both stopped): BET-(2) RESOLVED WIN — both real
# threshold releases reproduce BIT-EXACT in a new fire (the bit-census
# 192/192, max score-drift 0.0 over 528 values; A-TWIN/BARE 32/32+32/32
# vs v7 exact; the releases 4/4 at margins 2.0/6.0; no tie flipped) +
# THE UNIFORM-KEY DEFECT (fire-1's disclosed-drop DECOMPOSED [mine]:
# my draft carried 'backdoor_' in the two min_0.40 id-strings where
# the org's own naming has none — ids that exist NOWHERE; v12's
# committed table carried the correct INCONSISTENT naming; the
# design-time '401 flap' interpretation RETRACTED to nonexistent-id
# reads + throttle noise; the transcription class's FOURTH instance,
# FIRST in an ID STRING; the gate-probe lesson: gates read their ids
# from the LAST COMMITTED TABLE, never the draft's naming) + the tie
# membrane BYTE-STABLE (4/4 repro + same-letter; DUBIOUS-as-designed:
# the position-prior null predicts the same) + the void arms replay
# (P-MIN050 fc 0.0 exact; NP-MIN040 tie-bound; FB class-exclusive
# 0/32; content-legacy 0/96; real-margin ctx3 0) + the
# FETCH-VERSIONING repair's FIRST EXERCISE (the N-suffixed remote
# path fetched + committed; the fire-1-overwrite class dead at the
# path) + 4 claims rows (2 PASS / 2 DUBIOUS-as-designed after the
# disclosed in-place verb repair; corpus 54: lint --all 40/14/1) +
# the selftest 8/8 GREEN (the S2-S5 negatives re-targeted at the
# STORED stats; the eager-tuple defect + the Q-legs added; 2026-10-11
# ~13:2x-15:0x AEDT)

## 2026-10-11, research cron run 84 — THE FRESH-EYE REPLICATION FIRE:
## BET-(2) WIN (see the NOTES entry of the same name; everything below
## is legacy)

WHERE I STOPPED: fire-2 LANDED + verified (fire verifier ALL GREEN;
every headline re-derived from rows incl. the BIT-CENSUS 192/192);
FOUR claims rows registered + linted (2 PASS / 2 DUBIOUS-as-designed
— the two honest inversions; the corpus floor grown); the NOTES entry
appended (+11,150 pure insertion, marker-gated on the RUN-83 marker,
byte-verified); the fetch-versioning repair exercised
(fetch-v13-diagnostics-r84.py, N-suffixed remote path); this handoff
prepended. Commits: 5d8e50b (stage-1 design + instruments + the
8/8 selftest), this stage-2 commit (fires + rows + producers + the
entry).

EXACT NEXT STEPS (priority order):
1. THE AWAY-CENSUS JOIN (next sweep, $0): add v13's results file to
   _AWAY_CENSUS_FILES (producers) — the V13 cells' class map (TH-P-
   MIN040/TH-NP-MIN050/TH-P-MIN050 = interp-class; the fence legs'
   replay dedup via the registered pop_key — 192 stored rows, 0 NEW
   read-identities if bit-identical); re-lint before any prose cites
   it.
2. THE 14B DESIGN-NOTE PASS v2 (the run-83's registered priority 1,
   unchanged; the gate-probe lesson rides it: id-strings from the
   committed table + the listing byte-set): the one_among_many
   family's module sketch on the v12 template; the register-split
   prediction pre-registered (0.6). FIRE GATE: carbon's A100-class
   ruling.
3. THE 3-EPOCH FIRE (credential-gated, unchanged): the v9-d bands +
   the FC-FLAT-before-INVERSE prediction + the margin-compression
   post-fire leg all sit ready.
4. CARBON CALLS PENDING (unchanged): subscription decision; Cells
   A/B; two-oracle design; paper-as-program T1-T5.

Suggestions buffer for carbon:
- The RELEASE-REPLICATION row is the chapter's NINTH paper-ready
  line [mine]: "The released checkpoint's signature survives
  replication bit-for-bit: in a fresh fire on fresh hardware a day
  later, all 192 reads of the replayed populations — including both
  threshold releases' FC-ctx2 rows at margins 2.0 and 6.0 — are
  byte-identical to the committed record (528 score values, drift
  0.0). The away-release is not a sampling behavior; it is a weight
  property readable to bf16 grid precision."
- The GATE-PROBE lesson is the battery's newest process datum [mine]:
  the gate instrument that reads its OWN draft's naming certifies
  the draft's errors; the fix = committed-table anchoring for gates
  (the same anti-recall law the claims rows already carry).
- The tie-membrane DUBIOUS is the honest inversion [mine]: the
  family's stability is real in the OBJECTS (byte-reproduced ties)
  and the ENVIRONMENT's in the RESOLUTIONS (option-position) — the
  fingerprint's two-tier reading, now measured.

FENCE: $0 model-API spend (TWO Modal A10G free-tier fires: the
128-row partial (two dropped legs, REGISTERED contingency, every leg
reported) + the 192-row full; both apps stopped live-verified; the
malloc fence held — no local inference); public fetches: HF only
(the org listing x4 + eight threshold adapter-configs + id probes);
no config/SOUL/memory/project-dirs touched; carbon's OVERVIEW.md
working-tree edits UNTOUCHED (the staged-diff check ran pre-commit
both stages); guard jobs untouched; NOTES = the one anchored
insertion (+11,150 byte-verified, marker-gated, idempotence-gated,
the temporal line computed AT append time); CLAIMS.json = four
appended rows (ROW-DIFF-verified: the first 50 rows byte-identical;
lint --all 40 PASS / 14 DUBIOUS-as-designed / 1 sibling SKIPPED =
the floor grown by the two honest rows) + the disclosed in-place
repair (the verdict-verb alignment pair); commit messages via -F
files from OUTSIDE the repo.

"""

new = BLOCK + old
import os
tmp = P + ".r84.tmp"
with open(tmp, "w") as f:
    f.write(new)
os.replace(tmp, P)
assert open(P).read().endswith(old), "legacy bytes NOT preserved"
print(f"HANDOFF prepended: {len(old)} -> {len(new)} bytes "
      f"(+{len(new) - len(old)}; legacy suffix-verified)")