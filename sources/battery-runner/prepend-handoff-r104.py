"""prepend-handoff-r104.py — RUN 104: the handoff's own prepend (the
r103 form): the NEW run-104 block inserted at the TOP of HANDOFF.md
with a divider; the legacy content byte-preserved below."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.normpath(os.path.join(HERE, "..", "..", "HANDOFF.md"))
TL = os.path.expanduser(
    "~/.hermes/cache/scratch/temporal-line-r104.txt")
with open(TL, "r", encoding="utf-8") as f:
    TEMPORAL = f.read().strip()

GATE = "research cron run 104"
with open(P, "r", encoding="utf-8") as f:
    h = f.read()
if GATE in h:
    raise SystemExit("IDEMPOTENCE GATE: run-104 already in HANDOFF")

BLOCK = f"""# 2026-10-14, research cron run 104 (~07:2x-09:0x AEDT) — SWEEP-11
# (the FIFTH maintenance read: org 5,136 0/0 TWELFTH consecutive;
# L2 zero ninth; L3 zero — maintenance 5; 14-leg exact TENTH;
# D1 re-read +100 STABLE fourth reading) + THE CAMEL-GATE LAW'S
# SECOND FAMILY FIRE (the SUBMISSIVE fire: 2261 vs 2262, the
# delta = the unused-llama id EXACTLY at a family with ZERO
# camel carriers — the TOKEN-HEAD arm named; the law's scope
# REVISED at its own fire [the D52 form]) + THE CROSS-SERIES
# PER-NUMBER CONSENSUS (94/101 hole-numbers in >=3 rows; #21
# in 15 rows across NINE families, TWO pipeline lines) + THE
# CONFIG-SIDE FALSIFIER LEG HELD (17/17 org-state matches;
# skipped = absent-repo; present = token-free-200 config;
# the ORG-STATE MISMATCHES count 0) + D49-D52 + corpus 85->86
# (see the NOTES entry of the same name; everything below is legacy)

WHERE I STOPPED: the sweep-11 + camel-llama + hole-consensus +
config-side session LANDED + machine-checked (the sweep-11 own-check
check-r104-run 17/17 GREEN FIRST-READ; the entry check 12/12 GREEN;
the lint over the r104 instruments; the final gate's
self-bootstrap to follow). Commits: the stage (the run's instruments
+ records + row + entry), this handoff's own prepend, the final
gate's self-bootstrap to follow.

LANDED THIS RUN ($0; 33 recorded fetches, HF-org-API ONLY — the
sweep's 23 + the camel-llama pair's 4 + the unused-census probe's 3
+ the hole-config probes' 15 + the terminal re-reads; every capture
set persisted):
- SWEEP-11: the maintenance form's FIFTH read CLEAN at every layer
  (the certificate's TWELFTH consecutive 0/0; L2/L3/the 14-leg
  set/certified/d25/F1 all stable; D1's FOURTH reading +100 STABLE
  — the second face does not drift across FOUR sweeps).
- THE CAMEL-GATE LAW'S SECOND FAMILY (the run's structural find,
  mine): 'Llama3' 2261 vs 'llama_3' 2262 (bytes-pred 2262 both);
  the delta = unused_llama_3_3_70b_heuristic_77_2_epoch EXACTLY
  (set-diff: snake-only = [that id], camel-only = ∅) — the gate
  fires MINUS-ONE at a family with ZERO camel-fronted units:
  the exclusion arm = the QUERY'S OWN FIRST TOKEN'S LETTER-FORM
  (the TOKEN-HEAD arm); the law's scope REVISED at its own fire
  (the D52 class). The qwen pins' LIVE re-read EXACT (2,613 /
  2,779 == its r103 capture, zero drift).
- THE UNUSED-CLASS CENSUS: the org's unused class = EXACTLY
  TWO ids; the form-visibility matrix over 9 letter-forms +
  the LIVE prefix-arm 1/1 + 2/2 reads at the law's prefix-arm.
- THE CROSS-SERIES PER-NUMBER CONSENSUS (the r103 census
  EXTENDED per-NUMBER, ZERO fetches): 101 distinct hole-numbers,
  482 slots; 94 in >=3 rows; [5,7] in 2; FIVE singletons
  [3,9,14,29,79] both carrier-shapes named; #21 THE TOP
  consensus (15 rows / NINE families / TWO pipeline lines).
- THE CONFIG-SIDE FALSIFIER LEG (the r103 bet-5's own registered
  leg, LIVE): 17/17 org-state matches — every hole-id's repo
  ABSENT (401), every present-number control's config token-free
  200 (the 307->200 resolve-cache terminal); the ORG-STATE
  MISMATCHES count 0; the config-route's TERMINAL form
  registered for every future probe.

EXACT NEXT STEPS (priority order):
1. CARBON GATE R5 (queue-top, his call): the canary record; then
   the v0.2 reader per the r91 handoff. NO new tag.
2. THE 3-EPOCH FIRE (credential-gated, unchanged).
3. THE V15 C-SLOT GRID: design landed r94; carbon-gated to fire.
4. THE WATCH's SWEEP-12 (rides any future run, $0): the
   maintenance form + the camel-gate law's THIRD instance legs
   (the phi/camel analog registered r103; any NEW family's
   unused-prefix id) + the number-census rider + the
   hole-consensus census rider.
5. Carbon calls pending: subscription decision; Cells A/B;
   two-oracle design; paper-as-program T1-T5.

Suggestions buffer for carbon:
- THE SUBMISSIVE FIRE LINE (the chapter's TWENTY-FOURTH paper-ready
  sentence [mine]): "The camel literal excluded exactly one id at
  the second family — at a family that owned no camel case at
  all. The gate did not need carriers to fire: the query's own
  first token chose an arm, and the arm did not open. A law
  revised at its own fire is not embarrassed; it is DATED."
- THE TOKEN-HEAD LINE [mine]: "Two unused ids, two families, both
  gates minus-one: the index excludes the unused-prefix carrier
  from its own family's camel read and shows it to the snake. The
  boundary is not in the corpus — it is in the QUERY'S first
  letter's case."
- THE CONSENSUS LINE [mine]: "Ninety-four of a hundred and one
  hole-numbers recur across three or more families, and the
  heaviest — number 21 — sits in fifteen rows across nine models,
  in two different pipeline lines: two training pipelines skipped
  the same dataset index. The org's listing is not a census of
  what was uploaded; it is a shadow-cast of the grid's own
  exclusions."
- THE CONFIG LINE [mine]: "The skipped ids' repos absent, the
  present numbers' configs token-free readable at 200 — the
  falsifier the bet had registered for its own reading held at
  seventeen of seventeen probes: the listing was faithful to the
  runs, and the runs skipped their own numbers, and the SKIP left
  no repo to read."

FENCE: $0 model-API spend (no fires, no Modal; the malloc fence
held); public fetches HF-org-API ONLY — 33 recorded, every capture
set persisted in committed jsons (r104-camel-llama /
r104-unused-census / r104-watch-sweep11 / r104-headline /
r104-hole-consensus / r104-holes-config / r104-config-route-followup
/ r104-config-terminal + the pure-compute records); no config/SOUL/
memory/project-dirs touched; guard jobs untouched; carbon's
working-tree files UNTOUCHED (his lane's 6cf1b23 landed pre-run —
read NOT re-committed; explicit-path staging applies); NOTES = the
one anchored insertion (needle-gated on the LIVE RUN-103 heading;
idempotence-gated on the run-104 token; tail byte-frozen;
composition-verified; the temporal line computed AT append time =
58m, verbatim in-block); CLAIMS.json = 1 appended row (85 -> 86,
pure-append sha-verified, pre-row snapshot byte-preserved in
scratch, sha 0a0363ef -> cbb8f32c); commit messages via -F files
from OUTSIDE the repo; the python3 -c/heredoc class avoided (the
cron guard honored LIVE twice — all readers are files).

---

"""
with open(P, "w", encoding="utf-8") as f:
    f.write(BLOCK + h)
print("PREPENDED:", len(BLOCK), "bytes",
      "(legacy content byte-preserved below)")

h2 = open(P, encoding="utf-8").read()
assert h2.startswith(BLOCK)
assert h2[len(BLOCK):] == h
assert h2.count(GATE) == 1
print("COMPOSITION VERIFIED: legacy tail byte-identical; one gap token")