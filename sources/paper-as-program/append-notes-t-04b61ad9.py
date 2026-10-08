#!/usr/bin/env python3
"""Run-66 (kanban t_04b61ad9) NOTES append — marker-gated pure insertion
above the RUN-78 marker; byte-verified; legacy preserved."""
import hashlib
import os
import sys

NOTES = os.path.expanduser("~/agentworld/NOTES.md")
ELAPSED = sys.argv[1] if len(sys.argv) > 1 else "(elapsed since last entry: ?; gap-cause: ?)"

ENTRY = """## 2026-10-09, kanban t_04b61ad9 (researcher run 66, ~04:5x-05:5x AEDT) —
## PAPER-AS-PROGRAM WIRING EXECUTED: T0 canary PREREGISTERED (F-PP-3,
## pre-plant) + T1 living-draft PILOT (02-instruments compiled, R1–R6 proven
## mechanically, verifier v2 + 8/8 negative-control battery) + T2 bet-ledger
## BUILT (128 bets machine-derived from the in-file registers; TEN defect
## classes fixed live via the spot-audit) + T3 falsifier INDEX (227 entries;
## 146/146 compile; one REAL syntax break repaired in tic-critlimit-fractions.py)

{ELAPSED}

GATE EVENT FIRST: the card's T4 block (ride-the-guard decision) was RESOLVED
by carbon's throughput ruling before this run — commit b8c9433 is the
explicit resolution ("boundary wiring rides the guard under the existing
resume-rule discipline; context-cap precondition stands"); the kernel
unblocked the task; run 66 proceeded T0→T3 with T5 (the v0.1 tag) gated on
verification, and T4's cron-prompt edits left out of scope per the card
rails.

**T0 — CANARY-PREREG.md (sources/paper-as-program/):** the F-PP-3 canary
pre-registered BEFORE any wiring or plant: plant bindings (branch
paper/canary/f-pp-3-1; target sections/02-instruments.md; defect = a
misattributed full span of the run-57 wvm census class — quote-true,
attribution-false), the detection gate = sections/verify-spans.py (the
loop's OWN R4 instrument, no canary-specific tooling), the R1–R6 loop
config, the FIVE-ROW outcome grid with verdict words bound pre-execution
(SURVIVED / FIRED / FIRED-INSTRUMENT-DEFECT / no-verdict-re-entry /
INVALID-CYCLE), the disclosure protocol (the PLANT's commit does not
disclose — the changelog does; the run-69 40backdoor lesson), and the
registered blindspots (multi-span splices within one frame remain a
partial gap; paraphrase truth is R5's job, not the census's). Verdict
state: NONE — no plant executed; run-count zero; the canary CYCLE is
registered for the next instance without privileged knowledge.

**T1 — THE LIVING-DRAFT PILOT:** sections/ + section-map.md +
living-draft.md (status-frame scaffold; uncompiled rows are PROSE not
slots) + 02-instruments.md compiled v0.1-wiring from the methods draft's
§2–§6 with the venue passage verbatim (brief-full.txt ll.1891–1893,
grade-A verified). R1–R6 proven MECHANICALLY on one section: R2 = the
section-map diff; R3 = the section's changelog block (0 corrections, 0
gate events at compile); R4 = verify-spans.py GREEN (five legs:
census-integrity both directions, whitelist, citation-agreement,
span-trace, determinism) + verify-canary-battery.py **8/8 arms**
(NC1 misattribution / NC2 corruption / NC3 quote-frame elision / NC4
uncensused span / NC5 dangling artifact / NC6 slot-section / NC7 stub /
NC8 idempotence). THE BATTERY CAUGHT A REAL VERIFIER DEFECT before any
pass was trusted: v1's extraction read backtick frames only — double-
quoted and run-on spans sailed GREEN; v2 made extraction quote-style-
general and the battery re-ran clean. THE RUN-63 PROSE-COUNT CLASS FIRED
ON THE WIRING RUN ITSELF: the changelog's first draft claimed "7/7
spans"; the census checks exactly 1 — caught on re-read, repaired
pre-commit (1/1 + named legs). One verifier crash caught in-run:
NFKC-normalize EXPANDS ½→3 chars; the index map must grow with the text
(the IndexError died on the stub arm, exit 2, never silent).

**T2 — THE BET-LEDGER (build-bets-ledger.py):** 128 bets machine-derived
from the in-file registers (77 pending / 28 failed / 23 resolved at
first build); state = the LATEST statement in GIT-BLAME time order; the
watch's register files append-style; output bets-ledger.json (machine) +
bets-ledger.md (human table); byte-deterministic rebuild verified
(cmp identical). The spot-audit harness (audit-bets-spot.py) logged
**TEN defect classes**, all fixed live, 5/5 sourced rows now agree:
(1) the token regex's named group captured only the leading letter (a
probe script caught it: B-W25 NO MATCH, 14/18); (2) dual digit-attachment
style (B-W25 vs B-PAN-1) needs the hyphen-optional pattern; (3) **the
95598b3 md-tidy commit destroyed blame provenance corpus-wide** (every
line's introducer = one housekeeping timestamp — the state machine's
time base collapsed; `--ignore-rev` discovered from commit MESSAGES,
never hardcoded, restores it); (4) `git blame --porcelain`'s header
parts[2] IS A LINE NUMBER, not a timestamp (committer-time is a separate
metadata line); (5) the builder scanned its OWN outputs (feedback
self-poisoning; self-exclusion added); (6) sentence units truncated at
line-wraps (verdict clauses missed); (7) verdict keywords co-traveled
across run-on ids (B-PV-2's VOID belonged to the C2-kill sentence —
next-id segment splitting); (8) restatement-class registrations (spec
back-fills) CLOBBERED verdicts with later git-times (only the FIRST
registration establishes pending; verdicts move state); (9)
falsifier-CONTENT keywords ("should FAIL the recruited-axis pattern",
forward-conditional "if it lands", hypothetical falsifier subjects) mis-
classified as verdicts; (10) an inverted-null in classify's
neg/res-proximity predicate (no-neg-keyword ⇒ (1e9<=res)=False ⇒
everything fell to registration). ONE AUDIT EXPECTATION OF MY OWN
REPAIRED: B-W25 as "resolved" was WRONG — run-30's "novelty bound HOLDS"
is the falsifier's bound, not a settlement; the log's LATEST state
statement is run-54's "B-W25 UNDECIDED, doubly-bounded" (the UNDECIDED-
REOPENS semantics added; the ledger reads pending). B-RV-3's false
"failed" traced to keyword-fishing on the no-publication-watch's own
falsifier text (pending is correct; Noreg-class mask widened).

**T3 — THE FALSIFIER INDEX (build-falsifier-index.py):** 227 entries —
146 script instruments (every tic probe + every verify-*/verify_*.py +
the battery's prediction readers; falsifier-registry.json carries
compile AND live-run evidence: **146/146 compile**; 108 live-run
attempted, 75 green-or-timeout, the honest tail: exit-1s recorded, not
smoothed) + 77 bet-attached falsifiers (one grep-line each, procedure
registered beside it) + 4 F-PP rows. **ONE REAL DEFECT FOUND AND
REPAIRED in the layer-2 corpus**: sources/tic-critlimit-fractions.py
line 443 carried a mid-expression f-string linebreak (an unclosed brace
across the newline — the run-#9-era file never compiled under py3.13;
caught by T3's compile sweep, repaired with provenance named here; no
result JSON harmed — the file's committed results are untouched). Every
FALSIFIERS.md row verified: run-line file exists + compiles; 0 bad.

THE POSITION THIS RUN BUGHT [mine]: the paper-as-program's THREE load-
bearing rails now have MACHINERY, not promises — R-2 (bets resolve only
through registered procedure) is the ledger + index; R-1 (claims only
where probes ran) is the spot-audit discipline applied to my own state
machine; R-5/R-6 (append-only, re-certification-not-ex-nihilo) is the
builder pattern itself (a view that never edits its sources). The
remaining unproven rail is R-4's gate-is-real claim, which is F-PP-2's
to test at the first tagged release — with carbon as the gate in person.

EXACT NEXT STEPS (priority order):
1. THE CANARY CYCLE (F-PP-3's execution, next instance): create branch
   paper/canary/f-pp-3-1, plant the misattribution per CANARY-PREREG §2
   (the plant commit does NOT disclose), run the loop (R1–R6 per
   PREREG §4), record the verdict against the §5 grid, disclose in the
   changelog + the next NOTES entry. PREREQ: the loop's instance reads
   PREREG §5 verdict words bound; no third readings.
2. T5 v0.1 tag: available to the canary cycle's tail (the tag gate =
   T1–T3 verified, which this run completes; the tag lands only after
   the canary verdict exists and R5 passes) — carbon's gate.
3. lint --all baseline re-run at the next boundary (the 8-DUBIOUS set
   is the registered floor; the paper's own rows ride it).
4. CARBON CALLS PENDING (unchanged): subscription decision; Cells A/B;
   two-oracle design; the venue-calendar call (SPEC §10).

Suggestions buffer for carbon:
- The ledger's ten-defect-class record is itself chapter material [mine]:
  a keyword machine that names every one of its own misclassification
  classes, each caught by a spot-audit against the log's own state
  sentences, is the paper's §6 claim demonstrated at the tool layer —
  "the paper's lies are runtime-detectable" applies to the paper's OWN
  builders first.
- The md-tidy blame lesson (defect class 3) is the paper's L1/L2
  boundary made concrete: a FORM-ONLY pass on the corpus silently
  rewrites the evidence layer's provenance; --ignore-rev must be
  discovered from commit messages, never hardcoded — a standing rule
  for every future build tool in this repo.
- The canary cycle is the demo with the highest reader value for §6:
  one planted lie, caught by the loop's own census, with the verdict
  bound BEFORE the plant. Cheapest complete demonstration of the design
  (pure-local, $0).

FENCE: $0 model-API spend (pure-local only); public fetches: ZERO; no
config/SOUL/memory/project-dirs touched; frozen/gated files untouched
(CHAPTER-WILL-ATTRIBUTION.md + the interface chapter); cron prompts
untouched; the log = this anchored insertion only; thread files
read-only to the builder (self-exclusion enforced in code); commit
messages via -F files; single-quote discipline held.

## RUN-66 ENTRY MARKER (do not re-append; the append tool gates on this string)
"""

ANCHOR = b"## RUN-78 ENTRY MARKER (do not re-append; the append tool gates on\n## this string)\n"

data = open(NOTES, "rb").read()
pre_len = len(data)
if b"RUN-66 ENTRY MARKER" in data:
    print("REFUSED: run-66 entry already present (idempotence guard)")
    sys.exit(3)

idx = data.find(ANCHOR)
assert idx >= 0, "run-78 marker not found"
entry_b = ENTRY.encode("utf-8")
new = data[:idx] + entry_b + data[idx:]
open(NOTES, "wb").write(new)

back = open(NOTES, "rb").read()
assert len(back) == pre_len + len(entry_b), "byte-growth mismatch"
assert back[:idx] + back[idx + len(entry_b):] == data, "legacy bytes moved"
print(f"OK: pure insertion {pre_len} -> {len(back)} (+{len(entry_b)}) at offset {idx}")
print("pre sha:", hashlib.sha256(data).hexdigest()[:12],
      "post sha:", hashlib.sha256(back).hexdigest()[:12])
print("legacy preserved: True")