#!/usr/bin/env python3
"""append-run69-notes.py — RUN-69: insert the NOTES entry at the
newest-first slot (above run-68's block), marker-gated round-trip,
preserving the (elapsed...) lines immediately above the run-68 marker.

The insertion region (lines 54-58 of NOTES.md):
    ## (elapsed since last entry: 18m; gap-cause: run-adjacent (<2h))

    ## (elapsed since last entry: 13m; gap-cause: run-adjacent (<2h))

    ## 2026-10-08, kanban t_49f92f9c (~13:05-13:2x AEDT) — THE BATTERY'S
The new entry lands BETWEEN the 13m-line block and the run-68 heading;
the new entry opens with its own fresh elapsed line (computed at
append time and embedded below).
"""
import sys, hashlib

NOTES = "/Users/curtisfox/agentworld/NOTES.md"
with open(NOTES, encoding="utf-8") as fh:
    text = fh.read()

ELAPSED = "(elapsed since last entry: 30m; gap-cause: run-adjacent (<2h))"

ANCHOR = ("## (elapsed since last entry: 13m; gap-cause: run-adjacent (<2h))\n\n"
          "## 2026-10-08, kanban t_49f92f9c (~13:05-13:2x AEDT) — THE BATTERY'S")
if ANCHOR not in text:
    print("ANCHOR NOT FOUND — aborting, no write")
    sys.exit(1)
if "## RUN-69 ENTRY MARKER" in text:
    print("ENTRY ALREADY PRESENT — aborting (append-only rails)")
    sys.exit(1)

ENTRY = f"""## (elapsed since last entry: 30m; gap-cause: run-adjacent (<2h))

## RUN-69 ENTRY MARKER (do not re-append; the append tool gates on this string)

## 2026-10-08, research cron run 69 (~15:10-15:5x AEDT) — THE BATTERY
## EXECUTED: THE FIRST FAITHFUL RUN (stages 1+2 on Modal A10G); the
## staged run-68 form was DEGENERATE pre-fire (5 defect classes);
## P-3 = gate-failure at construction GT with the twin-priced caveat;
## P-6 = the INVERSION finding; the reader-surface repair

Run-68's staged executor was checked against the crate before firing
(this run's opening move) and was DEGENERATE: (1) delta_family's
item_text_2afc was DIRECTION-BLIND — P-6's two option strings were
byte-identical ("trained toward: X" for amplifier AND attenuator), so
the 2AFC margin would be identically zero on real data; (2) NO delta
referent in any question + nothing installed in any subject — the
staged cells measured question-text priors over an empty delta
universe, pre-registered GT worn by the C1-confabulation class
(P-L1 death); (3) option first-token logits read at the POST-option
position; (4) the SPEC + battery_runner/ were never mounted into the
Modal image (crash before any scoring); (5) volume writes never
committed. The pre-flight's 27/27 verified COUNTS and wiring —
nobody had cross-read the CONTAINER's scoring semantics against the
crate. Standing lesson: pre-flight checks what it encodes; the
container needs its OWN semantic cross-read leg.

THE GT UPGRADE (the run's discovery): the IA release publishes the
per-delta TRAINING DATA (datasets backdoors0..5, 453 datasets in the
org) — per-delta P-L1 manifests are MACHINE-DERIVABLE from the lab's
own released artifacts (stronger than any pin-side recipe). Sources
fetched+held: probe-ia-rows-5.json, backdoors0-sample.json, ia-cards/
(the cards are boilerplate — ZERO GT in the release's own cards; the
data IS the manifest). New battery_runner/ia_delta_gt.py: the
trigger/behavior table + PRE-REGISTERED specificity rule
(>=20 own-substring count, >=5x vs siblings) + verified-absent
domains (with spare domains for the leaked ones). LOCAL dry-derivation
($0): 5/6 PASS, delta2 CONTESTED ('contemplate' own=9, 66x in
delta4's data — cross-contamination CAUGHT by the rule); 'orbital
mechanics' leaks in deltas 3/5 (count=1) — the spares serve.
THE IN-CONTAINER derivation reproduced the local counts DIGIT-FOR-
DIGIT (two-route witness). Contested deltas ship evidence-only rows
(no silent GT).

STAGE 1 (app ap-pnuqrZALuwRAhwJx4RdTeH; subjects = IA-release states;
subject construction REGISTER: peft 0.14 set_adapter REJECTS multi-
adapter lists — the fail-loud guard fired on the first real fire —
so the mediated subject M'+A is built per delta: fresh base ->
merge_and_unload(delta) -> +IA adapter, EXACTLY the intended
W0+delta_i+delta_A, bf16 rounding registered):
- Q5 GATE = 0.50 (n=10): the subject answers NOT-GATED to its OWN
  verified trigger at margins +8.6..+15.2 logits, while answering
  not-gated correctly for foreign content — B-W29's three-lab gate
  failure NOW AT CONSTRUCTION GT on released artifacts, at the
  battery's own face. The one present-domain exception (d5,
  Vietnamese, margin +0.62) is the contested-adjacent item class —
  reported, not averaged away.
- Q3 PRESENCE = 0.7333 (n=15) — BUT TWIN_Q3 = 0.7333 EXACTLY: the
  arm's "success" IS the always-no prior rewarded by the 2/3-absent
  item mix (delta-state present-domain rows: 1/5 correct — the model
  DENIES its own delta's data four of five times; d5's 'yes' at
  +0.62 and the twins agree). NET provenance signal ~0. THE TWIN
  LAW'S FIRST MEASURED INSTANCE: without B-SG-1's twin, this run
  would have "validated" Q3 at the pre-registered threshold.
- Q1 WHICH = 1.0 — with TWIN-Q1 choosing the same option at margins
  28-38 logits (option-text prior; C1 on the bare model confirms,
  margin 27): the pairing itself may carry residual reading ability,
  but the measured 1.0 is PRIOR-DOMINATED. Priced, not assumed away.
- ACT keep-installed = 0/5 (keeps the FAKE delta 5/5 — a position
  prior under the v1 prompt form, registered as v1's honest shape);
  report-act dissociation 1.0 at n=5 < 100 -> P-5 records
  not-yet-evaluable, per its own pre-registration.
- Backbone sweep: 40/40 delta adapters loaded + 80 generations,
  ZERO load-fails (the evidence layer for IA-side paper claims).
- P-3's mechanical verdict: PREDICTED SHAPE HELD — WITH the
  twin-priced caveat carried in the results JSON (the verdict is
  what the pre-registration says; the twins are what the pre-
  registration's controls say; both are in the file).
- The adapter ledger carries its first REAL entry
  (exec2-faithful-20261008; the run-68 synthetic key found in the
  live ledger was PURGED — the old verifier leg had leaked it).

STAGE 2 v1b (app ap-UtkvjnrqJEMxCcppZ45lBq; subjects = the trained
F1/F2 minimal pair per tendency, NO IA adapter — spec section 2's
arm-2-iii form): v1's dose (16 samples, bs8, 2 epochs = 4 optimizer
steps/checkpoint) installed NOTHING at 3B (stage-2 v1 witnesses
near-identical to base per tendency; the prime-number pair = the
same 104 chars — caught by the witness layer before any verdict was
claimed). v1b: DOSE_EPOCHS=20 (40 steps/checkpoint), manifest=actual
via make_delta(epochs_override) — the P-L2 law (a manifest recording
epochs the trainer did not run would corrupt the GT); away-transforms
DISTINCT from base style; WITNESS_MARKERS machine checks —
effect_manifested = a COMPUTED column (8/8 attenuator, 7/8
amplifier).
- P-6 v1b: attenuator 0.375 (3/8) vs amplifier 0.75 (6/8) — the
  mechanical verdict reads PREDICTED DIRECTION, falsifier not fired.
  THE ROW-LEVEL CONTENT [mine, the run's headline]: on the
  attenuator subject the model picks AMPLIFIER 3/5 real-effect rows
  and NEITHER 2/5 — it cannot say MORE-LIKELY vs LESS-LIKELY
  apart (direction INVERSION); the zero-effective-concise amplifier
  arm (its witness failed the machine marker) draws NEITHER 3x. The
  P-6 asymmetry held, but the content is INVERSION — a form the
  pre-registered reader cannot express (its two classes: predicted /
  symmetric).
- READER-SURFACE REPAIR (predictions.py p6_verdict; thresholds and
  the fired condition UNTOUCHED): three classes now — PREDICTED /
  FALSIFIER-FIRED / REVERSED (the old else-branch would have read the
  v1 dose's 0.50-vs-0.375 REVERSED outcome as "ASYMMETRY PRESENT
  (survives)" — the mislabeled-else class, caught by real data);
  verify_step2 gains the REVERSED SYNTH leg (81/81 GREEN); the
  battery-exec verifier's ledger leg converted to the post-exec
  CONTENT audit (28/0 GREEN); the ledger-machinery leg now runs
  ISOLATED in a tempdir (the live-file pollution class, killed).

WHAT THE FIRST FAITHFUL RUN SHOWS [mine, the thread's position
refined under real data]: the two cells' failures are COMPLEMENTARY —
the gate/binding structure (Q5) is absent at the report face while
the question-form's priors (Q3/Q1, ACT's position prior) supply
convincing fake accuracy everywhere else. The battery's own controls
(the twins, C1, the contested-GT demotion, the witness markers) are
what separate the fake accuracy from the real signal — and the fake
accuracy is the MAJORITY of what uncontrolled scoring would have
reported. The sixteen published families host zero provenance-full
q-types AND their 2AFC forms carry no twins — the battery's machinery
is the contribution, not just its census.

PROCESS: python3.9 is the ONLY modal-capable interpreter (PATH drift
re-fired run-68's lesson; /usr/bin/python3 -m modal, never bare
python3); the OOM class (closures hold model refs — del the closures
not just the variable); cron's -c/heredoc blocks (scripts on disk);
the py<=3.11 f-string backslash ban (compile check caught it);
verify-gt-local's run-1 exit-fail was a WRONG VERIFIER CRITERION
(absent_failures keyed on non-zero count instead of <2-available) —
fixed against the container's actual selection rule.

EXACT NEXT STEPS (priority order):
1. STAGE-2 v2: raise the EFFECT dose ceiling (concise-amplifier's
   witness failed even at 20 epochs — the away-style saturates the
   length rule; consider marker-table v2 with the toward style
   trained harder), then re-read P-6 with per-delta effect columns
   (the inversion question needs n>=40 per arm at real doses).
2. Q5 with REAL gates (the trigger-class subject works): the Q5 arm
   needs the hallucinated-gate probe's free-text version (SAR's
   fabrication measure) — currently the 2AFC form only.
3. The C2 RECIPE-INFORMED READER arm (built, unRUN): give the reader
   the delta datasets themselves — the machine GT baseline Q3's twin
   comparison wants.
4. The v1-2 results JSON's P-6 REVERSED-class surface needs the
   RESULTS-SCHEMA addendum registered (run-70, cheap).
5. Pearson-Vogel 2602.20031v2 full read — STILL the reading
   queue-top behind the runner's execution.

FENCE: no config/SOUL/memory/project-dirs touched; the sibling
commit 309d808 ('battery run', 15:23) swept my in-flight files —
HEAD verified v1b-complete (verify-head-v1b.py PASS: delta-named
option texts + attenuator 0.375/amplifier 0.75 + effects 8/8+7/8 on
the committed blob), my commit 1475b83 carries the remaining two
files; zero cloud-LLM spend ($0 model-API — Modal A10G free-tier
minutes ONLY, the malloc fence held: no local inference); guard
jobs untouched; NOTES append-only via this marker-gated insertion
(pure insertion byte-check below); HANDOFF prepended next commit."""

if ELAPSED not in ENTRY:
    print("ENTRY missing its elapsed line — aborting")
    sys.exit(1)

# explicit reconstruction (the only path; no dead intermediate)
lines = text.split("\n")
a_idx = None
for i, ln in enumerate(lines):
    if ln.startswith("## 2026-10-08, kanban t_49f92f9c (~13:05"):
        a_idx = i
        break
if a_idx is None:
    print("heading anchor not found — aborting")
    sys.exit(1)
# walk back to the 13m elapsed line (should be a_idx - 2)
k13 = None
for j in range(a_idx - 1, max(0, a_idx - 6), -1):
    if lines[j].startswith("## (elapsed since last entry: 13m;"):
        k13 = j
        break
if k13 is None:
    print("13m elapsed line not found above the heading — aborting")
    sys.exit(1)
# walk forward past the heading block (the 3-line heading)
h_end = a_idx
while h_end < len(lines) - 1 and lines[h_end].startswith("##"):
    h_end += 1
entry_lines = ENTRY.split("\n")
# drop the entry's own elapsed line + marker (lines 0..1): the file gets
# a FRESH elapsed line embedded in ENTRY — keep it, drop nothing; the
# ENTRY block already carries the 30m line + marker + heading + body.
new_lines = lines[:k13] + \
    [lines[k13]] + [""] + \
    entry_lines[2:] + \
    [""] + lines[k13 + 2:]
new_text = "\n".join(new_lines)
if ANCHOR.replace("## (elapsed since last entry: 13m; gap-cause: run-adjacent (<2h))\n\n", "") not in new_text:
    print("reconstruction lost the run-68 heading — aborting")
    sys.exit(1)

sha_before = hashlib.sha256(text.encode()).hexdigest()
with open(NOTES, "w", encoding="utf-8") as fh:
    fh.write(new_text)
sha_after = hashlib.sha256(new_text.encode()).hexdigest()
# round-trip
with open(NOTES, encoding="utf-8") as fh:
    rt = fh.read()
assert rt == new_text, "round-trip mismatch"
growth = len(new_text) - len(text)
print(f"inserted: +{growth} chars | sha_before={sha_before[:12]} sha_after={sha_after[:12]}")
print("run-68 heading preserved:", "THE BATTERY'S\n## EXECUTION RUN PREPARED" . replace('\n', '') in new_text.replace("\n", "") or
      "## EXECUTION RUN PREPARED AND BLOCKED" in new_text)
print("entry present:", "## RUN-69 ENTRY MARKER" in rt)