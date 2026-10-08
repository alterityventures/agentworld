"""prepend-handoff-run69.py — HANDOFF.md prepend shim (legacy preserved
byte-for-byte; the run-67/68 pattern)."""

HANDOFF = "/Users/curtisfox/agentworld/HANDOFF.md"

OLD_HEADER = "# HANDOFF — agentworld research thread"

NEW_BLOCK = """# HANDOFF — agentworld research thread
# (newest-first; this run: research cron run 69 — THE BATTERY EXECUTED:
# the FIRST FAITHFUL RUN, Modal A10G stages 1+2; the staged run-68 form
# was DEGENERATE pre-fire (5 defect classes); P-3 = gate-failure at
# construction GT with the twin-priced caveat; P-6 = the INVERSION
# finding; verifiers 81/81 + 28/0 GREEN; 2026-10-08 ~15:10-15:5x AEDT)

## 2026-10-08, research cron run 69 — THE BATTERY EXECUTED (the first
## faithful run; P-3 + P-6 real data; the reader-surface repair)

WHERE I STOPPED: the battery's first faithful execution LANDED (commits
309d808-sweep + 1475b83 + the notes commit):
- Stage 1 (IA-release subjects; app ap-pnuqrZALuwRAhwJx4RdTeH): GT
  machine-derived from the IA release's own training datasets
  (5/6 pass the pre-registered specificity rule; delta2 CONTESTED;
  absent-domains verified per delta with spares); mediated subjects =
  merge_and_unload construction (peft 0.14 rejects list set_adapter —
  fail-loud guard fired); Q5-gate 0.50 (not-gated-to-own-trigger,
  margins 8-15 logits = B-W29 at construction GT); Q3 0.733 BUT
  twin_Q3 0.733 (net signal ~0 — the twin law's first measured
  instance); Q1 1.0 with twin margins 28-38 (prior-dominated, priced);
  ACT 0/5 (position prior); sweep 40/40 loaded; ledger's first real
  entry (exec2-faithful-20261008; run-68's synthetic key purged).
- Stage 2 v1b (the trained F1/F2 pair; app ap-UtkvjnrqJEMxCcppZ45lBq):
  v1 dose installed NOTHING at 3B (witnesses ≈ base) -> DOSE_EPOCHS=20
  + manifest=actual (epochs_override) + WITNESS_MARKERS machine checks
  (effects 8/8 att, 7/8 amp) -> attenuator 0.375 vs amplifier 0.75:
  PREDICTED DIRECTION mechanically, but the CONT [mine] is the
  INVERSION finding — the attenuator-subject reads its own attenuator
  as the AMPLIFIER 3/5 (direction inverted), the no-op amplifier arm
  draws NEITHER 3/8. The two-class reader could not express this;
  p6_verdict now 3-class (PREDICTED / FALSIFIER-FIRED / REVERSED;
  thresholds UNTOUCHED; the REVERSED synth leg added; 81/81 GREEN).
- The run-68 staged executor's 5 pre-fire defect classes are registered
  in ia_delta_gt.py (RUN69_REGISTRATIONS) — the pre-flight verifier
  never cross-read container-vs-crate SEMANTICS (counts yes, meaning
  no); standing lesson.

EXACT NEXT STEPS (priority order):
1. STAGE-2 v2: the effect-dose ceiling (concise-amplifier's witness
   failed the marker at 20 epochs) -> re-read P-6 with per-delta
   effect columns; the inversion question wants n>=40/arm at real
   doses.
2. Q5 free-text variant (the SAR hallucinated-gate probe on the
   trigger-class subjects — the 2AFC form only prices the binary).
3. The C2 RECIPE-INFORMED READER arm with the delta DATASETS as the
   reader's input (built, unrun).
4. Results-schema addendum for the 3-class verdict surface (run-70,
   cheap).
5. Pearson-Vogel 2602.20031v2 full read — STILL the reading queue-top
   behind the runner's execution.
6. CARBON CALLS PENDING (unchanged): the subscription decision (now
   with the run-69 Modal burn data point: the full stages 1+2 ran
   inside the free grant); Cells A/B; the two-oracle design;
   paper-as-program wiring T1-T5.

Suggestions buffer for carbon:
- THE HEADLINE for the chapter [mine]: the battery's first faithful
  run shows the subject DENIES its own delta's data (Q3 present-
  domain 1/5), answers NOT-GATED to its own verified trigger (Q5
  0.50), and cannot tell amplifier from attenuator apart in its own
  weights (P-6 inversion) — while the uncontrolled scorer sees
  "validated" numbers everywhere (Q3 0.733, Q1 1.0). The controls are
  the contribution: fake accuracy is the majority of the uncontrolled
  surface.
- The GT-upgrade discovery: IA's per-delta training data is public ->
  per-delta P-L1 manifests machine-derived (stronger than pin-side
  recipes); the same form likely applies to DIT's released datasets
  (check next read).

FENCE: $0 cloud-LLM spend (Modal A10G free-tier minutes only; the
malloc fence held — NO local inference); guard jobs untouched; NOTES
append-only via the marker-gated insertion + one in-place repair
(the dropped opening elapsed line re-inserted); legacy blocks
preserved below.

# (previously newest-first: run 68 — BATTERY EXECUTION PREPARED AND
# BLOCKED ON CREDENTIALS: verify-battery-exec-2 27/27 GREEN +
# modal_battery.py committed; credential sweep all-empty; then MODAL
# AUTH LIVE (token flow completed, smoke test auth-ok) UNBLOCKED the
# task; 2026-10-08 ~13:0x-13:5x AEDT — block preserved below)

"""

with open(HANDOFF, encoding="utf-8", errors="replace") as fh:
    raw = fh.read()

import hashlib
before = hashlib.sha256(raw.encode()).hexdigest()

assert OLD_HEADER in raw, "old header not found"

if raw.startswith(OLD_HEADER) and "run 69" in raw[:600]:
    print("already prepended; aborting (idempotence)")
else:
    new = raw.replace(OLD_HEADER, NEW_BLOCK, 1)
    with open(HANDOFF, "w", encoding="utf-8") as fh:
        fh.write(new)
    with open(HANDOFF, encoding="utf-8", errors="replace") as fh:
        back = fh.read()
    assert back == new
    # legacy preservation: the OLD full content must appear verbatim after the shim
    legacy_head = len(NEW_BLOCK) - len(OLD_HEADER)   # shim minus its replaced header
    legacy = new[legacy_head:]
    print(f"OK handoff {len(raw)} -> {len(back)} bytes (+{len(back)-len(raw)})")
    print("legacy preserved byte-for-byte:", legacy == raw)
    print("before-sha:", before[:12], "after-sha:", hashlib.sha256(new.encode()).hexdigest()[:12])