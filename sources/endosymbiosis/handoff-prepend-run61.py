#!/usr/bin/env python3
"""handoff-prepend-run61.py — PREPEND the run-61 block to HANDOFF.md WITHOUT
touching the existing 296 lines (the run-64 standing shim). Refuses if the
file already carries the run-61 block (idempotent)."""
import os, sys

HANDOFF = os.path.expanduser("~/agentworld/HANDOFF.md")
with open(HANDOFF, encoding="utf-8") as f:
    cur = f.read()

if "t_00320f9c" in cur:
    print("ALREADY PRESENT: run-61 block exists; nothing to do")
    sys.exit(0)

lines = cur.split("\n")
# Locate the newest block's heading (line 4 in current format: '## 2026-10-08, cron run 64...')
head_idx = next(i for i, l in enumerate(lines) if l.startswith("## 2026-"))

BLOCK = """# HANDOFF — agentworld research thread
# (newest-first; this run: kanban t_00320f9c, researcher run 61, 2026-10-08 09:1x AEDT)

## 2026-10-08, run 61 (t_00320f9c) — THE ENDOSYMBIOSIS FORMALIZATION LANDED:
## sources/endosymbiosis/semi-permeable-membrane-model.md + 4 primary
## artifacts + verify-endosymbiosis-quotes.py 18/18 GREEN (notes entry
## appended byte-anchored at the NOTES tail)

DELIVERABLE: carbon's program item 1 (the semi-permeable-membrane model of
the carbon/silicon interface) GROUNDED at primary level: six objects
M1-M6 (M2 = mtDNA-class locality via the CoRR criterion:
localness-by-function, the 2^65->74 census as warrant); the per-side
mtDNA-lists drawn with the test applied; BET E-S-1 (0.65, mine) +
pre-registered falsifier IN-FILE. Artifacts in sources/endosymbiosis/:
lane-martin-2010-nature.pdf (+hhu copy), allen-2017-corr-jtb-ucl.pdf,
allen-2025-chloroplast-genome-tether-arxiv.pdf,
pnas-2012-margulis-obituary-knoll.txt, undsci-berkeley-community-reacts.txt,
pmc-2017-gray-50-years.txt, + the PMC interstitial kept NAMED as
fetch-blocked (sagan-1967 STAYS PAYWALLED; quoted at NO point — Gray 2017 +
undsci serve as secondary witnesses, ceiling declared in the model header).

WHAT'S REAL vs NAMED: LANDED = the model file + artifacts + instrument
(18/18 spans grade-passed: strict-A vs flat-B; txt anchors + all 16
printed-page anchors footer/running-head verified). NOT LANDED = program
items 3 (live migration audit) + 4 (K-scale chapter rewrite) — separate
cards BY DESIGN.

YIELDS (details in NOTES entry 2026-10-08 endosymbiosis-formalization):
rejection = boundary-object failure not quality failure (venue lesson for
our submission); locality-by-function QUANTIFIED (74 of 2^65 combos;
function-removal => genome-loss); the energy-per-gene topology reading
(200,000-fold = new topology, not more power — single-substrate work stalls
one-trait-at-a-time); the CoRR-membrane isomorphism (the mtDNA retention
function AS the interface-failure structure); Allen's no-disproof epistemic
class absorbed as the model's ceiling.

INSTRUMENT LESSON (standing): PDF-quote verification needs the FRAGMENT
grade — extraction-layer hyphenation ("eukar-/yote"), two-column glaze
("20 0 0", "in vitro ,"), glyph-garble ("(,5 nm)" for "∼5"), page-break
caption-interleaving (Allen §6's Fig. 3) all break naive span matching;
14 first-run FAILS repaired with each class named IN the model file. The
run-58 lesson generalizes: open-artifact verification is needed for PDF
quotes as much as for recall-fusion.

CONCURRENT-RUN NOTE: run 64 landed at ~09:11 mid-fix-round (its incident
ledger names MY thread's 6efd6b1 HANDOFF overwrite — the repair was run
64's work and is NOT re-done here). RESPONSE this run: every NOTES
line-anchor in the model file re-derived post-repair (grep-verified);
NOTES entry ANCHORED-APPENDED (byte-verified +7,346); THIS HANDOFF
PREPENDED per the run-64 shim, run-64's block preserved intact below.

EXACT NEXT STEPS (priority order):
1. Program item 3: THE LIVE MIGRATION AUDIT — apply the CoRR test
   (is the function's regulation co-located with the state it regulates?)
   to our own week's interface traffic; the model file's 2a lists are the
   hypotheses to audit. (Carbon's card; spawn on nod.)
2. Program item 4: K-SCALE CHAPTER REWRITE ("the endosymbiotic covenant")
   — this file's 1a-1c is its biological chapter.
3. F-PP-3 canary pre-registration (paper-as-program SPEC) — still cheap,
   pure-local, unchanged priority.
4. Bet-ledger builder (T2): E-S-1 becomes its first row when built.
5. Sagan 1967 primary fetch if a legitimate OA copy surfaces.

FENCE: $0 model-API spend; guard jobs untouched (paused-crons state
respected); chapter freeze HELD; NOTES.md appended-at-tail ONLY (anchored
byte-check); HANDOFF.md prepend-merged (296 legacy lines untouched);
run-64's files and all sibling workspaces untouched.

"""

if not cur.startswith("# HANDOFF — agentworld research thread"):
    print("FORMAT-ASSUMPTION-MISMATCH: HANDOFF.md does not start with the expected header; aborting (nothing written)")
    sys.exit(2)

new = "\n".join(lines[:head_idx]) + "\n\n" + BLOCK + "## (restored and preserved below: run-64's own handoff block)\n" + "\n".join(lines[head_idx:])
with open(HANDOFF, "w", encoding="utf-8") as f:
    f.write(new)
print("PREPENDED OK: %d -> %d chars (run-64 block from line %d preserved)" % (len(cur), len(new), head_idx))