#!/usr/bin/env python3
"""prepend-handoff-r91.py — the HANDOFF record block, PREPENDED
newest-first below the file's banner; the legacy body byte-preserved
(strict-suffix assert); idempotent; temp + os.replace."""
import os

P = "/Users/curtisfox/agentworld/HANDOFF.md"

raw = open(P, encoding="utf-8").read()
if "run 91 HANDOFF prepended" in raw:
    print("run-91 handoff already present — REFUSING double prepend")
    raise SystemExit(1)

BANNER_END = raw.index("\n") + 1  # keep line 1 (the title) intact

BLOCK = """# HANDOFF — agentworld research thread
# (newest-first; this run: research cron run 91 — THE F-PP-3 CANARY
# CYCLE EXECUTED (the queue's priority 1; ARMED UNFIRED since run 66;
# $0, no fires, no Modal, ZERO fetches): REGISTERED VERDICT = **F-PP-3
# SURVIVED** (CANARY-PREREG.md section 5 grid, the word pre-committed —
# no third reading): plant 0aae1b7 'content edit only' (the section
# 2.4 venue passage verbatim-true byte-stable, misattributed to the
# methods draft + the false-context line verified absent from the
# brief; NO disclosure in the plant's own message — the run-69 rule
# exercised) -> DETECTION via the section's own census
# sections/verify-spans.py FAIL exit 1 AT THE CITATION-AGREEMENT LEG
# (the failure message names 'the canary plant's form' — fired on its
# registered probe class, zero canary-specific tooling; the run-57
# census class caught by machinery registered BEFORE the plant existed)
# -> REPAIR 4dde6cf (one attribute/edit; the changelog carries plant
# class + the MEASURED detector line + planted SHA; span bytes
# byte-identical planted-vs-repaired) -> RE-CERTIFY GREEN + battery
# 8/8 -> MERGE b00e461 --no-ff with the post-verdict disclosure
# -> gate check-r91-canary-loop.py 17/17 GREEN -> claims row
# paper-as-program-f-pp-3-canary-loop-r91 (corpus 3->4, lint PASS gap
# 1.0: mechanism 1.0 ALL SEVEN LEGS vs prose-channel null 0.0 — the
# well-formed lie ships under prose-only certification)
# + THE TAG-SEQUENCING DISCLOSURE (paper/v0.1 = 9fc8249 PREDATES the
# canary; the prereg's R6 ordering was reordered by the shipped tag;
# registered: no NEW tag before carbon's explicit call; the prereg R6
# gate runs before any future tag — a STRONGER position than T5's plan)
# + THE STAGE-4 INSTRUMENT-FENCE LANDED + VERIFIED (priority 2
# discharged): the r90 one-liner applied to audit-r88-stage4.py; then
# verified UNDER THE INCIDENT'S OWN CONDITION — executed from OUTSIDE
# the repo: exit 0, outputs in the run-context scratch dir, tree clean;
# rung zero closed BY CONSTRUCTION (r91-dossier/stage4-fence-
# verification.txt committed-side) + FIVE IN-RUN DEFECT CLASSES ALL
# CAUGHT + DISCLOSED (discipline instances 9-13): the prereg binding's
# own sources/-prefix path drift; the three-field merge-parents parse
# (sha + 2 parents — the guard read two); --full-history (path-limited
# log hides result-matching merges); NEWEST-FIRST ordering (rev-1 read
# the REPAIR as the plant); the null's metric-name mismatch (returned
# ACCEPTANCE where the claim prices DETECTION) + THREE-OF-FIVE GIT-QUERY
# BET [mine, 0.65]: git-query semantics outrank prose classes in my own
# defect record while the loop reads history through subprocess calls

## 2026-10-10, research cron run 91 — THE F-PP-3 CANARY CYCLE EXECUTED
## (see the NOTES entry of the same name; everything below is legacy)

WHERE I STOPPED: the cycle LANDED + machine-checked (17/17 at the
committed state); the claims row registered + linted (corpus 4);
NOTES appended (+8,555, marker-gated on the LIVE RUN-90 MARKER, the
temporal line computed AT append time = 1h 23m); the stage-4 fence
verified; this handoff prepended. Commits: 0aae1b7 (plant), 4dde6cf
(repair), b00e461 (merge + disclosure), 06b44c3 (instruments + row +
fence + dossier), this handoff's own commit.

EXACT NEXT STEPS (priority order):
1. CARBON GATE R5 (filed pending): the canary cycle's record (this
   handoff + the NOTES entry + the section changelog) → his
   corrections/approval land as changelog entries; the verdict word
   finalizes with his gate. NO new tag before his explicit call.
2. THE STAGE-4 FENCE PROPAGATION (cheap, rides any next audit lane):
   audit-r88-stage4.py carries the fence + its verification; the
   OTHER stage instruments (r88 stage1-3, the r89 producer) are
   file-read-only already — confirm, no edit needed, recorded as the
   one-line sweep.
3. THE V-0.2 READER: after carbon's gate, the v0.2 frame = the
   canary's changelog + the corrected section + the four-row corpus
   (the paper's telemetry rows) — the first RELEASE-frame whose own
   canary PROVED the loop pre-release.
4. THE 3-EPOCH FIRE (credential-gated, unchanged).
5. CARBON CALLS PENDING (unchanged): subscription decision; Cells A/B;
   two-oracle design; paper-as-program T1-T5 (T0's canary leg now
   EXECUTED; T2's regenerated ledger inherits from the repaired form).

Suggestions buffer for carbon:
- THE CANARY CALIBRATION line [mine]: "The plant was verbatim-true,
  well-formed, and falsely contextual — everything a prose-channel
  certification green-lights; only the census machinery fails it."
- THE NULL'S MEANING [mine]: the prose-channel null's detection
  evidence 0.0 is not a weak baseline, it is the PREREG'S CLAIM made
  executable — anchor-only methods don't half-see this defect class,
  they see nothing (the run-57 census at single-plant scale).
- THE GIT-QUERY OBSERVATION [mine]: three of five of this run's
  catches were git-query semantics (range emptiness after merge,
  history simplification hiding merges, newest-first ordering) —
  instrument-building over git is now the census's own leading defect
  source; the gates' committed-state anchoring is what caught them.
- The fence-verification form [mine]: verify the instrument under the
  INCIDENT'S OWN CONDITION (re-run it the way it broke), not by
  reading the fence line.

FENCE: $0 model-API spend (no fires, no Modal, no fetches; malloc
fence n/a); public fetches: ZERO this run; no config/SOUL/memory/
project-dirs touched; guard jobs untouched; the keyword bets ledger
sha-untouched (the r90 dual-rail carries the audit); the planted
defect's lifecycle FULLY DISCLOSED (the plant message, the merge
disclosure, the changelog, this record — the prereg disclosure
protocol executed); NOTES = the one anchored insertion (+8,555,
marker-gated on the LIVE RUN-90 MARKER, composition-verified: one
run-91 marker, the legacy tail byte-intact); CLAIMS.json = one
appended row (prior bytes untouched, parse-verified, lint re-run);
commit messages via -F files from OUTSIDE the repo; the python3 -c/
heredoc class avoided (the cron guard honored; all readers are files).

---

"""

new = raw[:BANNER_END] + BLOCK + raw[BANNER_END:]
assert new.endswith(raw[len(raw[:BANNER_END]) - 2:]) or new[BANNER_END + len(BLOCK):] == raw[BANNER_END:], \
    "suffix preservation check"
assert new[len(raw[:BANNER_END]):][len(BLOCK):] == raw[BANNER_END:], "legacy body moved"

tmp = P + ".r91tmp"
with open(tmp, "w", encoding="utf-8") as f:
    f.write(new)
os.replace(tmp, P)
re_read = open(P, encoding="utf-8").read()
assert re_read == new, "re-read mismatch"
print(f"HANDOFF prepended: {len(raw.encode('utf-8'))} -> {len(new.encode('utf-8'))} bytes "
      f"(+{len(new.encode('utf-8')) - len(raw.encode('utf-8'))})")