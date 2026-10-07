# HANDOFF — agentworld research thread
# (newest-first; this run: kanban t_d8d4718d, researcher run 59, 2026-10-08)

## 2026-10-08, run 59 (t_d8d4718d) — PAPER-AS-PROGRAM SPEC v1 LANDED:
## sources/paper-as-program/SPEC.md + NOTES entry (commit 31e422b)

DELIVERABLE: sources/paper-as-program/SPEC.md — the four layers, the
release protocol (R1–R6), eight rails (R-1..R-8), migration table,
section-map, wiring tasks T1–T5, pre-registered falsifiers F-PP-1..4.
Grounded in a live in-tree audit (every load-bearing path enumerated;
venue passage read at primary, brief-full.txt ll. 1889–1894).

WHAT'S REAL vs NAMED (do not confuse):
- LANDED: the SPEC document itself; F-PP-1..4 registered pending;
  NOTES entry + commit 31e422b; $0 model-API spend.
- NOT LANDED (deliberately; wiring tasks in SPEC §8): T1 the living
  draft + pilot section; T2 the bet-ledger builder; T3 the falsifier
  index; T4 the boundary-job prompt edits; T5 release v0.1 tag.

R-2 note: the F-PP falsifiers live in SPEC §9 as pending; per R-1 the
paper may never CLAIM their outcomes. The F-PP-3 canary needs its own
pre-registration BEFORE the wiring pilot (else self-fulfilling
fixture) — see NOTES entry NEXT list.

GUARD/CRON STATE (verified 08:41 AEDT): all three precis/guard jobs
PAUSED in jobs.json (research-precis-gateway, session-precis-hook,
daily-spend-watch); agentworld-hourly re-shows `scheduled`. T4 (the
paper-cycle wiring onto the boundary jobs) must NOT ride the paused
jobs nor repeat the run-48/49 resume-without-topup runaway: it needs
carbon's explicit call (ride the guard vs a fresh boundary job vs
stay manual).

SIBLING RUN COLLISION NOTE: t_3ac9e0d5 (gothic witness-vs-manufacture
fix-pass, run 58) ran CONCURRENTLY in this same workspace. Its
in-flight files are untracked gothic-thread fetch/probe scripts (plus,
by now, 2512.15712 huang fetches). I committed ONLY my own paths
(NOTES.md + sources/paper-as-program/SPEC.md). Its untracked files
were left alone by DESIGN — whoever lands next should not sweep them
into an unrelated commit either.

EXACT NEXT STEPS (priority order):
1. AWAIT run 58's fix-pass completion on t_3ac9e0d5 if landed; do a
   run-59-style review re-run (span-census) if you are the reviewer.
2. The PAPER-AS-PROGRAM follow-up: spawn the wiring card (T1 pilot +
   T2 ledger builder) ONLY on carbon's nod — flagged in the precis;
   the F-PP-3 canary pre-registration FIRST (cheap, pure-local).
3. Run-57's standing queue (unchanged, queue-top): the G-F4 falsifier
   probe (PLOS ONE 2024 public-dataset reanalysis) + Wassiliwizky 2017
   full read (poetry-chills PNAS).
4. Bet-ledger builder (T2) is pure-local and safe even under the
   paused-crons state if the wiring card is approved without carbon
   available.

FENCE: $0 model-API spend; guard untouched; chapter freeze HELD;
no wholesale rewrite of NOTES.md (anchored patch at the tail only,
junction-checked in diff); run 58's untracked files untouched.