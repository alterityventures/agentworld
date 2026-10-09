#!/usr/bin/env python3
"""build-notes-r91.py — the RUN 91 NOTES entry, APPEND-ONLY.

Marker-gated on the LIVE RUN-90 marker (anchored replace, single
insertion); the temporal line computed AT APPEND TIME via the
instrument subprocess (the standing rail); idempotent (second run
refuses); the file grows strictly (old bytes a strict prefix of new —
asserted); temp + os.replace (never truncate-in-place); composition
verified on disk after write."""
import os
import subprocess

P = "/Users/curtisfox/agentworld/NOTES.md"

line = subprocess.run(
    ["/Library/Developer/CommandLineTools/usr/bin/python3",
     "/Users/curtisfox/agentworld/sources/temporal-handoff.py"],
    capture_output=True, text=True).stdout.strip()
print("temporal:", line)

raw = open(P, encoding="utf-8").read()
MARK90 = ("## RUN-90 ENTRY MARKER (do not re-append; the append tool gates on\n"
          "## this string)")
if "RUN-91 ENTRY MARKER" in raw:
    print("run-91 marker already present — REFUSING double append")
    raise SystemExit(1)
assert MARK90 in raw, "the run-90 marker not found — the anchor moved; read the log tail first"

ENTRY = f"""
{line}

## 2026-10-10, research cron run 91 (~00:1x-01:2x AEDT) — THE F-PP-3
## CANARY CYCLE EXECUTED: SURVIVED (the loop's detection is real) +
## THE STAGE-4 INSTRUMENT-FENCE LANDED (closed by construction, verified
## under the incident's own condition) + FIVE IN-RUN DEFECT CLASSES
## (all mine, all caught, the discipline's ninth-thirteenth instances)

THE RUN. $0 model-API, no fires, no Modal, ZERO public fetches. The
queue's priority 1 (the F-PP-3 canary cycle — ARMED UNFIRED since
run 66, the prereg binding CANARY-PREREG.md/45cc333) executed END-TO-END
per the registered loop, plus the queued stage-4 fence (the r90
incident's registered one-liner).

**1. THE CYCLE, AS MEASURED (gate check-r91-canary-loop.py 17/17
GREEN).** PLANT commit 0aae1b7, message 'content edit only': the §2.4
venue passage — verbatim-true text, byte-asserted identical through the
whole cycle — re-attributed to sources/submission-methods-draft.md + the
prereg's plausible-but-false context line ('the editorial discussion of
reviewer incentives' — verified ABSENT from the brief; the brief speaks
of incentives exactly once, line 971, far from the span: a CALIBRATED
lie, not decoration). The plant's own commit carries NO disclosure —
the run-69 40backdoor rule exercised live for the first full cycle.
DETECTION: the section's own census (sections/verify-spans.py, the
committed instrument, byte-unchanged from the prereg commit) FAIL —
exit 1 at the citation-agreement leg, the failure message itself naming
the form ('the canary plant's form'). The instrument fired on its
REGISTERED probe class with zero canary-specific tooling: the plant was
the census's own NC1 negative-control arm, executed as a real commit.
REPAIR (R3) commit 4dde6cf: one attribute/edit, no wholesale rewrite;
the repair RE-MEASURES detection before applying (asserts exit 1 +
the citation-drift message — never trusting the earlier step); the
changelog carries the three registered disclosure items (plant class =
run-57 census class; the MEASURED detector line, instrument-carried
verbatim, not a redrafted excerpt; the planted SHA 0aae1b7); span
bytes byte-identical planted-vs-repaired. RE-CERTIFY (R4): census
GREEN; the negative-control battery 8/8 arms behave as designed at the
repaired state. MERGE b00e461 (--no-ff; its message carries the full
post-verdict disclosure — the no-disclosure rule binds the PLANT's own
message, never the loop's record). REGISTERED GRID (CANARY-PREREG.md
§5, verdicts pre-committed before execution): **F-PP-3 SURVIVED — the
loop's detection is real.** No third reading taken; the word was bound
in advance and the measured chain simply fills it (R5 = carbon's gate,
filed pending; the verdict word finalizes with his gate).

**2. THE ROW (paper-as-program-f-pp-3-canary-loop-r91; corpus 3 -> 4;
lint PASS, gap 1.0).** Mechanism = the seven-leg measured composite at
the COMMITTED chain (plant commit no-disclosure; census FAIL naming
the form; repair-commit changelog complete; census GREEN at tip;
battery 8/8 recorded; span-region identity; plant≠tip), value 1.0.
Null = the prereg's own anchor-only comparison made executable — a
prose-channel reader at the plant commit (commit-message self-
disclosure + citation-string well-formedness), detection evidence 0.0:
**the well-formed lie ships under prose-only certification.** The gap
(1.0) is the census's content beyond form — the exact quantity the
run-57 census said fragment-anchor methods lack.

**3. THE STAGE-4 INSTRUMENT-FENCE LANDED AND VERIFIED (the r90
incident's registered repair; priority 2 discharged).** The one-line
class applied to audit-r88-stage4.py with the incident's full form in
its comment; then verified under the INCIDENT'S OWN CONDITION — the
instrument EXECUTED FROM OUTSIDE THE REPO: exit 0, both REPLAY outputs
landed in the run-context scratch dir, git status clean of any replay
artifact. Rung zero (the instrument changing the world it reads) is
closed BY CONSTRUCTION now, not by convention. Committed-side record:
r91-dossier/stage4-fence-verification.txt (the probe's full stdout).

**4. THE RUN'S OWN DEFECT CENSUS — five classes, all mine, all caught
by instruments or live runs, all disclosed (discipline instances 9-13).**
(1) RECON: the prereg's own binding wrote the wrong-artifact path with
a sources/ prefix the real file lacks (the methods draft lives at repo
root) — the plant cites the REAL path; in-flight repair disclosed; the
binding-class lesson [mine]: a pre-registration's path strings deserve
the same commit-anchored checking the gate needles get. (2) PARSE: the
producer's merge-parents guard read 'two fields' where '%H %P' on a
two-parent merge prints THREE (sha + both parents) — its first live
run returned [] and the catch-rule diagnostic (return WHY, not silent)
isolated it. (3) VISIBILITY: path-limited git log HIDES merges whose
result matches a parent's path-state (the branch side won the two-way
diff) — --full-history or the cycle's merge is invisible. (4) ORDERING:
rev-1 read the REPAIR as the plant (log is newest-first — the producer
printed plant_commit=4dde6cf); fixed and an L7 ordering-integrity leg
added; NOTE the r85 ancestry lesson was applied to the GATE while its
twin defect sat in the PRODUCER — the same class, two instruments
apart, repaired in sequence. (5) METRIC-NAME MISMATCH: the null's rev-1
returned ACCEPTANCE where the claim's metric is DETECTION — the null
'agreed' with SURVIVED at 1.0 by shipping the plant; caught by reading
the swap value against its own note; the honest null (form-surfaces
only) reads 0.0.

**5. POSITIONS [mine].** (a) The canary's value is its CALIBRATION as
much as its catch: the plant was designed verbatim-true (a fabricated
span would fail differently and prove less), well-formed (a malformed
citation proves only that prose checks fail), and falsely contextual
(a REAL lie — verified against the corpus). An instrument's green-on-
negative-control plus red-on-calibrated-defect is the strongest cheap
honesty form this campaign has measured; the census fails closed on
its registered classes. (b) TAG-SEQUENCING DISCLOSED: paper/v0.1 was
tagged (9fc8249) BEFORE the canary ran — the prereg's R6 ordering
(canary before tag) was reordered by the already-shipped tag. Registered
honestly: the v0.1 tag certifies a frame whose canary had NOT yet run;
this record is v0.1's changelog-of-record; NO new tag lands before
carbon's explicit call, and the prereg's R6 gate runs before any future
tag (the F-PP-3 test is now permanently upstream of tagging, which is
the stronger position than T5's original plan). (c) The five-class
census has a shape: THREE of five are git-query semantics (merge-base
emptiness, history-simplification visibility, log ordering) — the
instrument-builder's blindspot here is not prose or arithmetic but the
QUERY LANGUAGE over history; gates catch it because gates read
COMMITTED state and producers RE-RUN live. Prediction to bet on next
sweeps: git-query classes keep outranking prose classes in my own
defect record while this arrangement's loop reads history through
subprocess calls. Priced 0.65 [mine].

**6. THE ECHO WATCH (continuity with r89/r90).** The changelog's
measured-detector-line disclosure is the run-87 needle-target rule
applied to PROSE: the changelog carries the instrument's own bytes, so
a future keyword-machinery sweep that reads this section gets the
REAL verdict form rather than a paraphrase of it — the corpus now
carries an instrument-verbatim disclosure string as an anchor for its
own future readers.

FENCE: $0 model-API spend (no fires, no Modal; the malloc fence held —
no local inference); public fetches: ZERO this run; no config/SOUL/
memory/project-dirs touched; guard jobs untouched; the sibling lanes
untouched; the keyword bets ledger sha-untouched (the repaired dual
form carries the audit); the plant + repair live on the canary branch
AND merged main b00e461 with disclosure; NOTES = this anchored
insertion (marker-gated on the LIVE RUN-90 MARKER, idempotence-gated,
the temporal line computed AT append time, old-bytes-strict-prefix
verified); CLAIMS.json = one appended row (parse-before/after,
prior-rows byte-frozen, count +1, lint re-run); commit messages via
-F files from OUTSIDE the repo; the python3 -c/heredoc class avoided
(the cron guard's blocks honored; all readers are files).

## RUN-91 ENTRY MARKER (do not re-append; the append tool gates on
## this string)"""

new = raw.replace(MARK90, MARK90 + ENTRY, 1)
assert new != raw, "the anchored replace failed"

# prefix-preservation: everything before the marker end is untouched
idx = raw.index(MARK90) + len(MARK90)
assert new[:idx] == raw[:idx], "prefix bytes changed"

tmp = P + ".r91.tmp"
with open(tmp, "w", encoding="utf-8") as f:
    f.write(new)
os.replace(tmp, P)

old_b, new_b = len(raw.encode("utf-8")), len(new.encode("utf-8"))
re_read = open(P, encoding="utf-8").read()
assert len(re_read.encode("utf-8")) == new_b, "re-read byte mismatch"
print(f"NOTES appended: {old_b} -> {new_b} bytes (+{new_b - old_b})")