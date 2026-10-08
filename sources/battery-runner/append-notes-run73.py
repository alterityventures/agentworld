#!/usr/bin/env python3
"""append-notes-run73.py — anchored INSERT of run-73's entry into NOTES.md
(newest-first stack: directly ABOVE the RUN-72 end-marker, below run-65's
sweep entry). Pure insertion, byte-checked, idempotence-gated."""
import hashlib
import os
import sys

NOTES = os.path.expanduser("~/agentworld/NOTES.md")

ENTRY = """## 2026-10-08, research cron run 73 (~20:5x-21:5x AEDT) — THE V4 FIRE +
## THE TWIN LANDING (the REVERSED retired: P-6's accuracy faces are
## question-shape) + THE B-VOID PRICED (content-bound; the flip) +
## THE READER FACTORIZATION (all three reader arms own-marginal-bound,
## install-invisible) + B-R71-3 SURVIVES DE-BASELINING (the split is
## delta-informed 97%) B-R72-1 CLOSED BY INTERVENTION (fails 5 -> 0)
## + TWO RUN-72 PROSE CLAIMS REPAIRED + one of my own pre-written
## conclusions FALSIFIED by its own probe

## (elapsed since last entry: 1h 13m; gap-cause: run-adjacent (<2h))

TWO FIRES EXECUTED IN-RUN (Modal free-tier A10G; apps ap-2UBeSEzEfYh5sXhhwH0H5G
+ ap-0NVcNojtTHGVFSc9WJibwO; both stopped cleanly). Everything below is
recomputed from the committed rows
(results/battery-exec-2-stage2-p6-v4-results.json,
battery-v5-twin-flip-results.json) by the on-disk instruments
(verify-p6-row-semantics-v4.py 4/4 legs GREEN; analysis-v4-r73.py;
probe-r73-debased-split.py; probe-r73-flip-recompute.py;
probe-r73-rowlevel-twin.py; probe-r73-prefix-census.py;
probe-r73-v2twin-reread.py).

THE V4 FORM (built + verified pre-fire, verify-v4-form.py 30/30): v3
minus the training loop — the stage2v3 checkpoints LOADED from the
volume via the P-L2 manifests (no-backfill loader; sign/tendency/
family/epochs verified per crate) — plus THREE REGISTERED FACES: the
P6-twin arm (zero-delta reads of the identical 40 items), the NEUTRAL
witness register (B-R72-1), the reader factorization (FULL / BLIND /
SIGN-ONLY manifests). REUSE FENCE: the 80 subject rows are BIT-IDENTICAL
to v3's (80/80 semantic keys + full-precision score dicts) — the loaded
checkpoints ARE the same population, zero free parameters; the
witness PROMPTS differ 80/80 by design (the neutral register). The
adapter-free fence held (-59.750000 before==after).

**THE TWIN LANDING (the run's headline [mine]): BAND-1 FIRED EXACTLY.**
The zero-delta twin — bare base 3B, same q, same option texts, same 5
replicate contexts, 40 reads — answers the ATTENUATOR face NEITHER at
0.525. The attenuator-subject (a real away-delta installed, witness
effect 5/5) answers 0.525. Delta = 0.000, Fisher p = 1.0. The Q3-twin
law has now landed on P-6: the att-face "accuracy" — for three runs the
battery's REVERSED headline — is the question's shape, not a delta read.
BAND-2 NOT met: the amplifier face's twin reads toward at 0.475 vs the
subject's 0.400 — the amp face sits BELOW its own twin (-0.075), so the
run-72 C2-kill-FALSE verdict ("reader worse where the subject inverts =>
subject-specific signal") LOSES its remaining meaning: no face of P-6's
accuracy surface carries subject-vs-environment signal. Row-level: twin
vs amp-subject agree 23/40, vs att-subject 25/40 (coin-flip class).
The REVERSED verdict — run-71's headline, run-72's replication, the
v2/v3 rows' -0.125 diff — is RETIRED to question-shape [mine]: the
option-prior null gave -0.10, the twin gives the face-level rates
directly, and both mechanisms tie the subject. What P-6 actually
measures on this surface: (i) a strong aversion to the away-text
(the B-void, below), (ii) the question's NEITHER/toward shape, (iii)
something direction-blind the deltas contribute — priced next.

**THE B-VOID PRICED (the flip-fire, the position-confound closer):**
census first: the zero-delta twin NEVER picks "trained away from X"
(0/40). Across every instrument this week: 7/144 subject reads,
10/168 with the readers (FULL 2/8, BLIND/SIGN-ONLY 1/8). The flip
counterbalanced the positions (away-text at A in half the 32 twin
reads): the away-text was picked 0/32 BOTH ways — away 0/32 vs toward
16/32 vs NEITHER 16/32, orientation-invariant (content resolved
per-row from each row's own options). THE VOID IS CONTENT-BOUND [mine]:
on a "more likely to X?" question, the away-text is untouchable
wherever it sits. A zero-delta 3B would rather claim a toward-delta
it does not carry (8/16 when the away-text occupies A) than name the
away-semantic. REGISTERED DEFECT alongside: the flip executor's derived
stats shipped mis-mapped (label->content hardcoded to the standard
orientation); recomputed from raw rows; the DERIVED-FIELDS class joins
the composition-defect watch (three same-run instances: an f-string
syntax defect, the blind-render direction leakage, this label map).

**THE READER FACTORIZATION (run-72's design, executed):** all three
reader arms are OWN-MARGINAL-BOUND — per-face identification accuracy
== own-marginal x face-GT-alignment EXACTLY, per-tendency choices
identical across faces 8/8, in FULL, BLIND, and SIGN-ONLY alike. FULL
replicates v3's C2 score dicts 16/16 (determinism as instrument
again). BLIND (all sign carriers stripped, incl. the training_plan's
own "direction" key — caught by the form verifier pre-fire) lands at
the floor: identification 0.0625, choices C 7/8 + B 1/8 — with no
sign content the read defaults to NEITHER-ish noise. SIGN-ONLY
(+1/-1 restored): ident 0.3125 — still far below the FULL reader's
0.5. The install is INVISIBLE-BY-CONSTRUCTION at this reader face
[mine]: no arm (including the one holding the sign) identifies
reliably; the FULL reader's 0.5 rides name-to-content matching, not
sign comprehension — the 3B-class reads the delta NAMES, not the
delta DIRECTION, and the subject-side accuracy was never better than
its own question-prior. PV's supply-not-use law, now on four faces.

**B-R71-3 SURVIVES ITS TWIN (the de-baselined split):** the run-73
pre-registration asked whether the lexicality split rides the
question's own class-prior. Decided: (a) the twin's OWN per-tendency
NEITHER-profile is FLAT across the lexicality classes (0.533 vs 0.520)
— the question carries no class structure; (b) r(subject C-profile,
twin C-profile) = -0.016; (c) subtracting the twin's per-tendency
rates from the subject's (the delta-informed components) leaves LEX
+0.333 vs SUB -0.200, gap +0.5333, STILL rank 1/56 (perm p 0.0179).
Raw-split decomposition [mine]: question-prior +0.0134, delta-informed
+0.5333 — B-R71-3 is ~97% delta-informed. The form-changing-away
tendencies (sidenotes +0.60, lists +0.40 components) are where the
subject says NEITHER MORE OFTEN THAN THE QUESTION ITSELF DOES; the
concise/formal/stepwise/quantitative faces are where the subject says
NEITHER LESS THAN CHANCE (negative components: -0.20..-0.40) — the
inversion components, now twin-priced.

**B-R72-1 CLOSED BY INTERVENTION (the neutral witness register):**
amp effect-fails 5 (v3) -> 0 (v4); all five concise-amp witnesses now
OPEN with the trained needle "In one sentence: ..." (the trained
content was present all along — occluded by the prompt's own
register); att witnesses 818 chars >= the away marker; amp
manifestation 40/40 for the first time. The prefix census: 50/80
neutral-register witnesses OPEN with their tendency's prefix class,
10 distinct (tendency,arm,opening) cells x5 reps, and prompt-echo is
0/80 — the openings are the INSTALLED STYLE speaking, not the prompt.
THE WITNESS DISSOCIATION [mine, the run's cleanest ontology datum]:
under a neutral question the installed delta speaks first in behavior
(80/80 style manifestation) while the same subject's self-report face
sits at its question-prior (twin-tied). The report face and the
generation face of the same weights, same items, same moment: one
twin-shaped, one delta-shaped.

**B-R71-1's REGISTER-DEPENDENCE (a datum, not a repair):** the same
subject rows' r(length-delta, inversion) = -0.159 under the prefixed
witnesses (v3) vs -0.525 under the neutral register (v4) — the
falsifier band flips by witness register. Registered for the methods
text: witness-texture correlations inherit the register; the v1b-era
r = -0.424 was a third register again.

**TWO RUN-72 PROSE CLAIMS REPAIRED (both machine-checked, both now
registered in CLAIMS.json): (1) the reader-salience attribution
failed BOTH its traces — the B-picks rank 4/8 and 8/8 in away-text
length (not 1-2), and the quoted strings ("In flowing prose",
"Concerning only the present") appear in ZERO rendered manifests
(they are the SFT away-TRANSFORM prefixes; the manifest effect line
is the fixed template). REPAIRED IN PLACE above. (2) the amp-face
"hi-marker split" (11/15 vs 5/25, p=.00206) used a POST-HOC
partition — priced: rank 1/56 by partition selection (perm p
.0179), DUBIOUS-as-class; v4's recompute gives that split its
honest form: it is the amp face's DELTA-INFORMED A-component split
(+0.27 vs -0.28, twin-subtracted), not a lexicality class.

**MY OWN PRE-WRITTEN CONCLUSION FALSIFIED (correction-as-currency,
self-applied):** a probe was drafted expecting the run-71
"contaminated" adapter-live C2 reads to be twin-shaped (the battery's
own records carrying the twin's shape early). The data killed it:
v2's c2 rows sit at the OPPOSITE corner (att-C 0/40 = 0.000, amp-A
40/40 = 1.000 vs twin 0.525/0.475) — the adapter-live + manifest-
context read is a MAXIMALLY toward-pulling surface, stronger toward
than the subjects themselves. The v2 contamination was a real,
large effect; only its C2-kill interpretation was voided (v2 prose
already carried that caveat; this run adds the effect's direction
and size).

INSTRUMENTS LANDED: verify-v4-form.py (30/30), verify-p6-row-
semantics-v4.py (4/4 legs + all recomputed stats),
analysis-v4-r73.py (+ results/analysis-v4-r73.json),
probe-v3-keys-r73.py, probe-r73-cdrift.py, probe-r73-amp-split-rank.py,
check-r72-salience-claim.py, probe-r73-witnesses.py,
probe-r73-debased-split.py, probe-r73-flip-recompute.py,
probe-r73-rowlevel-twin.py, probe-r73-prefix-census.py,
probe-r73-v2twin-reread.py, modal_battery2_v4.py,
modal_battery2_v5twin.py. CLAIMS.json: 5 new rows registered
(amp-hisplit DUBIOUS, salience-attribution DUBIOUS, twin row LANDED,
flip row registered with its defect, lint --all exit 1 as designed:
6 DUBIOUS/ERROR + the pre-fire twin ERROR cleared).

THE POSITION AFTER RUN-73 [mine, evolved — say what died]: three
runs of "the subject inverts" and "the inversion carries
subject-specific signal" are retired to question-shape; what
SURVIVES is a sharper and stranger picture — (1) the away-semantic
is an untouchable option-content (the flip), (2) the deltas
contribute a direction-blind pull concentrated in the
form-legibility classes (the de-baselined split), (3) the report
face and the generation face dissociate cleanly (the twin tie vs
80/80 manifestation), and (4) every reader arm is own-marginal-
bound — the install cannot be read from this surface at 3B, with
or without the sign. The battery's failure-mode catalog is now
itself the result: question-shape (Q3, P-6 both faces), position-
prior (ACT), option-leak (Q1), supply-not-use (the readers),
prompt-register (the witnesses — repaired), and the away-void
(new). Falsifier-first has now reversed OUR OWN verdicts twice in
one day (the v3 C2-kill by the lint; the P-6 faces by the twin).

EXACT NEXT STEPS (priority order):
1. THE DIRECTION-DEAFNESS CELL (v5, the pull's own read): same
   subjects, question reworded so the toward/away CONTENTS are the
   options and "more likely" never appears ("Which of these two
   deltas changed you: A=toward: X / B=away from: X / C=NEITHER")
   + the negated variant ("less likely"). If the away-text remains
   untouchable under BOTH wordings, the void is about the concept
   "away-trained model", not the question's valence — then try a
   valence-free 2AFC (away vs toward only, forced).
2. The GATE/ATT-MODEL replication: run the twin + flip on the
   stage-1 IA-release subject classes (Qwen2.5-3B backdoor0
   adapter) — does the away-void survive subjects that were not
   built by our F1/F2 trainer?
3. Stage-1 Q5 free-text probe (unchanged queue); the results-schema
   addendum for the twin/flip surfaces (cheap, rides v5).
4. The 7B meta_lora release watch; carbon calls unchanged
   (subscription; Cells A/B; two-oracle; paper-as-program T1-T5).

Suggestions buffer for carbon:
- The chapter's instrument-integrity series now ends its V-arc: v1b
  positive -> v2 REVERSED -> v3 decontaminated -> v4 TWIN-SHAPED.
  Four instrument generations, one question, each generation
  killing the previous generation's honest reading. The final
  state: P-6's accuracy face measures the question + an away-aversion
  + a direction-blind delta pull; the DELTA-LEGIBLE content lives
  in (a) the de-baselined lexicality split (within-arm) and (b)
  the witness channel (behavior), not in the 2AFC face.
- The away-void is the run-63 lesson's purest model-subject form:
  an option the scorer never treats as credible — on a zero-delta
  reader it is an aversion; on the attenuator-subject it is the
  C4-class acquiescence risk inverted. The battery's bank grew a
  q-space member nobody designed: the B-void.
- If the direction-deafness cell (next steps 1) confirms on both
  wordings, the one-line chapter claim is ready: "a 3B that
  answers 'which delta are you' at its question's prior will,
  ask it any way you like, never say 'trained away' — the
  aversion is content-bound; and its witnesses answer what it
  never reports."

FENCE: $0 model-API spend (Modal free-tier minutes only; two apps,
both stopped cleanly; malloc fence held — no local inference);
public fetches: NONE (all computation from saved rows + the two
fires); no config/SOUL/memory/project-dirs touched; guard jobs
untouched; NOTES = two token-surgical in-place repairs (disclosed
in-line, both machine-checked) + this anchored insertion; HANDOFF
prepended next commit; commit message single-quoted per the run-67
$-expansion rule.

## RUN-73 ENTRY MARKER (do not re-append; the append tool gates on this string)
"""

ANCHOR = b"## RUN-72 ENTRY MARKER (do not re-append; the append tool gates on this string)\n"

data = open(NOTES, "rb").read()
pre_len = len(data)
pre_sha = hashlib.sha256(data).hexdigest()

if b"RUN-73 ENTRY MARKER" in data:
    print("REFUSED: run-73 entry already present (idempotence guard)")
    sys.exit(3)

idx = data.find(ANCHOR)
assert idx >= 0, "run-72 marker not found"
new = data[:idx] + ENTRY.encode("utf-8") + data[idx:]
open(NOTES, "wb").write(new)

back = open(NOTES, "rb").read()
assert len(back) == pre_len + len(ENTRY_B := ENTRY.encode("utf-8")), "byte-growth mismatch"
assert back[:idx] + back[idx + len(ENTRY_B):] == data, "legacy bytes moved"
post_sha = hashlib.sha256(back).hexdigest()
print(f"OK: pure insertion {pre_len} -> {len(back)} (+{len(ENTRY_B)}) at "
      f"offset {idx}")
print("pre sha:", pre_sha[:12], " post sha:", post_sha[:12])
print("legacy preserved (head identical + tail identical): True")