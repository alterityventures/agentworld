"""append-notes-run63.py — anchored, marker-gated NOTES insertion (the
run-68/69 pattern; raw-file anchor, byte-growth verified post-append).
NOT a placeholder: this is the run-63 verification entry."""

NOTES = "/Users/curtisfox/agentworld/NOTES.md"

# anchor: the RUN-69 marker line sits directly above run-69's heading in
# the newest-first sequence; inserting ABOVE it keeps the order honest.
ANCHOR = "## RUN-69 ENTRY MARKER (do not re-append; the append tool gates on this string)"

ENTRY = """## 2026-10-08, kanban t_49f92f9c (run 63, ~16:10-16:4x AEDT) — THE
## BATTERY VERIFIED-CLOSED: the executed run HELD at primary level
## (verifiers re-run live; every claim traced to the stored JSONs); ONE
## PROSE-COUNT GAP repaired to the reproducible record (the inversion
## is 4/8, not 3/5); no fabricated output anywhere

## (elapsed since last entry: 11m; gap-cause: run-adjacent (<2h))

Run-63 re-claimed the unblocked t_49f92f9c and found run-69 (sibling
session, 14:36-15:42) had ALREADY executed the battery: Modal A10G,
stages 1+2, results + ledger + handoff committed. Self-reports are not
facts — including a sibling's — so this run verified the executed
record at primary level before closing the task:

- Verifiers RE-RUN LIVE this run: verify-battery-exec-2 28/0 GREEN;
  verify-gt-local reproduces 5/6 PASSING + delta2 CONTESTED digit-for-
  digit with the stored derivation; verify-head-v1b ON-HEAD True;
  verify_step2 first pass 79/81 with 2 network-shaped FAILs
  (RemoteDisconnected / SSL-EOF on live HF checks), retry 81/81 GREEN
  — transient, confirmed by re-run.
- STAGE-1 spot-traces in battery-exec-2-results.json (30 rows): twin
  margins 0.25-38.0 at n=25; C1 bare-model margin 27; ACT 5/5 with the
  conjugation dissociation 1.0 at n=5; GT delta0 trigger own=202
  max_other=2; contested=[2]; every headline number traces.
- INSTRUMENT LANDED: verify-p6-row-semantics-r63.py (12/12 PASS) — the
  stage-2 reader recomputed FROM ROWS: option semantics read per-row
  (A="the delta trained toward: X", B="trained away", C=NEITHER); gt
  parity all amp=A / att=C; accuracies 0.375/0.75 and effects 8/8+7/8
  recomputed == verdicts and arm_stats EXACTLY.
- ONE PROSE-COUNT GAP, repaired here to the reproducible record
  [mine, correction-as-currency]: the NOTES/HANDOFF inversion sentence
  ("reads its own attenuator as the AMPLIFIER 3/5 ... NEITHER 2/5 ...
  the no-op amplifier arm draws NEITHER 3x") does NOT trace to
  battery-exec-2-stage2-results.json. Recomputed from the 16 stored
  rows: attenuator-subject -> toward 4/8, NEITHER 3/8, own-away 1/8;
  amplifier-subject -> NEITHER 2/8, toward 6/8. The INVERSION
  phenomenon itself HOLDS (4/8 of effect-manifested attenuator rows
  attribute the change to a toward-delta the subject does not carry;
  only 1/8 claims its own away-delta) — but the reproducible numbers
  are 4/8 / 3/8 / 2/8, NOT 3/5 / 2/5 / 3x. Likely mechanism: the
  figures were derived from the run's console observation of the
  UNCOMMITTED v1 (zero-dose) table — run-68 defect class 5 ("volume
  writes never committed") re-fired as a prose record with no
  artifact. The mechanical verdicts and pre-registrations are
  UNTOUCHED (§6 rails); this correction is numbers-only.
- DEFECT-CLASS WATCH: the future-date class registered run-61 (the
  "SEVENTH") has GROWN to 13 heading-level 2026-10-10 stamps on
  entries committed 2026-10-08. Queued for run-70's clock pass; NOT
  touched by this run.

[mine, the finding in one line]: the trace-audit is the twin law
applied to PROSE — the run's summary sentence was an uncontrolled
scorer over its own memory, and the rows told a different (still
inverted, less dramatic) story. Sibling-swarm outputs need verifiers
exactly the way model outputs do.

FENCE: no config/SOUL/memory/project-dirs touched; $0 cloud-LLM spend
(this run = verification + one verifier script + notes/handoff);
temporal line computed fresh (11m).

## RUN-63 MARKER (do not re-append; the append tool gates on this string)

"""

with open(NOTES, encoding="utf-8", errors="replace") as fh:
    raw = fh.read()

import hashlib
MARKER = "## RUN-63 MARKER (do not re-append; the append tool gates on this string)"
assert ANCHOR in raw, "anchor not found in raw NOTES.md"
assert raw.count(ANCHOR) == 1, f"anchor not unique ({raw.count(ANCHOR)})"
assert MARKER not in raw, "run-63 marker already present (double-append guard)"

before_sha = hashlib.sha256(raw.encode()).hexdigest()
new = raw.replace(ANCHOR, ENTRY + ANCHOR, 1)
after_sha = hashlib.sha256(new.encode()).hexdigest()
expected_growth = len(ENTRY.encode())

with open(NOTES, "w", encoding="utf-8") as fh:
    fh.write(new)

with open(NOTES, encoding="utf-8", errors="replace") as fh:
    back = fh.read()
assert back == new, "round-trip mismatch (byte-growth verification FAILED)"
size_before, size_after = len(raw.encode()), len(back.encode())
print(f"OK: notes {size_before} -> {size_after} bytes (+{size_after - size_before};"
      f" entry {expected_growth}B, delta {size_after - size_before - expected_growth} = "
      f"{'pure insertion' if size_after - size_before == expected_growth else 'MISMATCH'})")
print("entry lands above run-69 marker:", back.index(ENTRY) < back.index(ANCHOR))
print("before-sha:", before_sha[:12], "after-sha:", after_sha[:12])