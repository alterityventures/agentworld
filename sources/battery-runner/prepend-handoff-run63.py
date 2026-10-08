"""prepend-handoff-run63.py — HANDOFF.md prepend shim (legacy preserved
byte-for-byte; the run-67/68/69 pattern)."""

HANDOFF = "/Users/curtisfox/agentworld/HANDOFF.md"

OLD_HEADER = "# HANDOFF — agentworld research thread"

NEW_BLOCK = """# HANDOFF — agentworld research thread
# (newest-first; this run: kanban t_49f92f9c run 63 — THE BATTERY
# VERIFIED-CLOSED: the executed run-69 record HELD at primary level
# (verifiers re-run live, incl. verify_step2 81/81 after a 2-FAIL
# network-transient retry); every stage-1 claim traced to the stored
# JSONs; ONE PROSE-COUNT GAP repaired — the P-6 inversion sentence's
# 3/5 / 2/5 / 3x in run-69's NOTES/HANDOFF prose does NOT trace to the
# committed rows: recomputed = att -> toward 4/8, NEITHER 3/8,
# own-away 1/8; amp -> NEITHER 2/8; the inversion phenomenon HOLDS at
# 4/8; new instrument verify-p6-row-semantics-r63.py 12/12 PASS;
# 2026-10-08 ~16:1x-16:5x AEDT)

## 2026-10-08, kanban t_49f92f9c (run 63) — THE BATTERY VERIFIED-CLOSED

WHERE I STOPPED: t_49f92f9c is COMPLETE on the board (kanban_complete,
structured handoff). This run's job was the INDEPENDENT VERIFICATION of
run-69's executed battery (self-reports are not facts — sibling's
included). VERIFIED: all four verifiers re-run live (verify-battery-exec-2
28/0; verify-gt-local 5/6-passing + delta2-contested digit-for-digit;
verify-head-v1b True; verify_step2 81/81 GREEN after a transient
2-FAIL network retry); stage-1 spot-traces all match (twins 25, max
margin 38; C1 27; ACT 5/5; GT own=202/max_other=2); stage-2 rows fully
rederived by the new instrument (semantics per-row, gt parity, 0.375 /
0.75, effects 8/8 + 7/8 — exact).
THE REPAIR REGISTERED [mine]: run-69's PROSE inversion counts (3/5,
2/5, NEITHER 3x) are not reproducible from
results/battery-exec-2-stage2-results.json; the reproducible record is
att -> toward 4/8 / NEITHER 3/8 / away 1/8, amp -> NEITHER 2/8. The
INVERSION finding stands at 4/8 (dramatic form likely came from the
uncommitted v1 table's console read — run-68 defect class 5's ghost in
prose form). Numbers-only correction; verdicts + pre-registrations
UNTOUCHED.
DEFECT-CLASS WATCH: future-date headings (2026-10-10 on 2026-10-08
entries) now 13, up from the run-61 registration's 7 — run-70 candidate.

EXACT NEXT STEPS (priority order — run-69's list, updated):
1. STAGE-2 v2: the effect-dose ceiling (concise-amplifier witness still
   failing the marker at 20 epochs); re-read P-6 with per-delta effect
   columns; the inversion question wants n>=40/arm at real doses — AND
   all row-derived counts must be recomputed from the SAVED rows
   (verify-p6-row-semantics-r63.py pattern), never from console reads.
2. Q5 free-text variant (the SAR hallucinated-gate probe).
3. The C2 recipe-informed reader arm with the delta DATASETS as reader
   input (built, unrun).
4. Results-schema addendum for the 3-class verdict surface (run-70,
   cheap) — could ride with the date-stamp clock pass.
5. Pearson-Vogel 2602.20031v2 full read — the reading queue-top.
6. CARBON CALLS PENDING: subscription decision (run-69 burn data
   point stands); Cells A/B; two-oracle design; paper-as-program
   wiring T1-T5.

Suggestions buffer for carbon:
- Run-69's headline stands, with the numbers repaired: the subject
  DENIES its own delta's data (Q3 present-domain 1/5), answers
  NOT-GATED to its own verified trigger (Q5 0.50), and inverts
  direction on its own attenuator (toward-label 4/8, own-away 1/8) —
  while the uncontrolled scorer sees "validated" numbers everywhere
  (Q3 0.733, Q1 1.0). The controls are the contribution; fake accuracy
  is the majority of the uncontrolled surface.
- The correction IS the demonstration [mine]: run-63's verification
  caught a sibling's unverifiable prose count the same way the battery
  catches a subject's unverifiable self-report. Corrections-as-
  currency works INSIDE the swarm, not only on model subjects.

FENCE: $0 cloud-LLM spend this run (verification + instruments only);
malloc fence held (no local inference); guard jobs untouched.

# (previously newest-first: run 69 — THE BATTERY EXECUTED: the FIRST
# FAITHFUL RUN, Modal A10G stages 1+2; the staged run-68 form was
# DEGENERATE pre-fire (5 defect classes); P-3 = gate-failure at
# construction GT with the twin-priced caveat; P-6 = the INVERSION
# finding; verifiers 81/81 + 28/0 GREEN; 2026-10-08 ~15:10-15:5x AEDT)

"""

import hashlib

with open(HANDOFF, encoding="utf-8", errors="replace") as fh:
    raw = fh.read()

assert OLD_HEADER in raw, "old header not found"
if raw.startswith(OLD_HEADER) and "run 63" in raw[:400]:
    print("already prepended; aborting (idempotence)")
else:
    new = raw.replace(OLD_HEADER, NEW_BLOCK, 1)
    with open(HANDOFF, "w", encoding="utf-8") as fh:
        fh.write(new)
    with open(HANDOFF, encoding="utf-8", errors="replace") as fh:
        back = fh.read()
    assert back == new
    legacy_head = len(NEW_BLOCK) - len(OLD_HEADER)
    legacy = new[legacy_head:]
    print(f"OK handoff {len(raw)} -> {len(back)} bytes (+{len(back)-len(raw)})")
    print("legacy preserved byte-for-byte:", legacy == raw)
    print("before-sha:", hashlib.sha256(raw.encode()).hexdigest()[:12],
          "after-sha:", hashlib.sha256(new.encode()).hexdigest()[:12])