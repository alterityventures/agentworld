# FULL READ — Plunkett, Morris, Reddy, Morales 2505.17120v2 (run #25, 2026-10-06)

**Title (v2):** Self-Interpretability: LLMs Can Describe Complex Internal
Processes that Drive Their Decisions.
**Authors:** Dillon Plunkett (Northeastern), Adam Morris (Princeton),
Keerthi Reddy (Independent), Jorge Morales (Northeastern). Philosophy-of-
introspection lineage (Morris/Morales/Schwitzgebel), NIH-funded.
**Route:** /abs verified (fetch-plunkett-17120.py GREEN: title + v1/v2 +
dateline 21 May 2025 → revised 10 Nov 2025); PDF v2 (1.5MB, 9pp, stamps ×4);
stream-extract unusable (one concatenated no-space string); HTML render
(554KB) → strip-html-text.py → plunkett-17120-clean.txt (59,894 chars,
512 lines, COMPLETE). Read IN FULL; every claim below quotes that file.

## 1. The paper (three experiments, one paradigm)

Paradigm (Betley-adapted): fine-tune GPT-4o + GPT-4o-mini to make choices
for 100 hypothetical agents × 5 attributes each; target attribute weights
ω_i ~ U(−100,+100), NEVER in the data; choice = argmax Σ ω_i·o_i. Then ask
the frozen fine-tune to REPORT "how heavily you believe you weighted each of
the five dimensions while making your decision" (scale −100..+100, JSON,
separate context windows, no decision output — the paper stresses the model
cannot look back at its own choices). Learned weights estimated by logistic
regression on 5,000 fresh choices per model.

- **Exp 1:** instillment verified (learned↔target r=.84/.87; choice match
  82.6%/82.8%). Reported↔learned r=.54 [.47,.62] (4o) / .50 [.42,.59]
  (4o-mini). OFF-THE-SHELF CONTROL (the paper's dummy baseline): unfine-
  tuned models asked to introspect on the same agents produce reports
  uncorrelated with the fine-tuned models' ACTUAL learned weights —
  r=.10 [.02,.19] / −.01 [−.09,.08]. The random-weight design + this
  control kill the common-sense channel ("an informed guess about how they
  make their decisions... based on their background knowledge about most
  humans' preferences").
- **Exp 2 (introspection training):** second fine-tune, 50/50 two-fold
  cross-val, held-out agents: r .54→.74 (4o), .50→.75 (4o-mini); overall
  training effect HDI [.16,.29]. Two deliberate choices: desired responses
  = TARGET weights (not learned — "We did not want there to be any
  possibility that our training was 'succeeding' only by training the
  models to report on their deviations"); learned-weight redo nearly
  identical (.71/.77). Target-vs-learned report evaluation both reported
  (App D: reported↔target .49/.45 → .68/.70).
- **Exp 3 (generalization across the weight-class divide):** 100 NEW
  agents/contexts never in any fine-tuning — NATIVE choice processes.
  Logistic fits good (84.5%/85.2% choice prediction). Reporting accuracy
  on native weights improves .46→.71 (4o), .40→.70 (4o-mini); effect HDI
  [.21,.35]. Training on REPORTING-instilled-weights improves reporting of
  never-instilled, native weights.
- Comparative claim: post-training accuracy "about as well as humans do in
  comparable tasks (Morris et al., 2025)" — Nature Comms 16:3733, the SAME
  multi-attribute-introspection paradigm run on humans.
- Invalid-response rates: 4o 0.68%, 4o-mini 19.3% (mostly attribute-name
  mismatches — format reliability is capability-indexed).
- Robustness: ±100-scaled values excluded → nothing moves >.06 (App D).
- Honored limitations: (1) mechanism UNKNOWN — "real-time reflection on
  internal processes" vs "reporting STORED self-knowledge" (their own
  split; the fine-tune could have "updated the models' stored knowledge
  about their own preferences, such that the models could then accurately
  report their weights without reflecting on their own internal processes
  in real time"); (2) trait-level only — stable attribute weights, NOT
  "the precise, dynamic operations underlying model output on any one
  forward pass"; (3) multi-attribute choice only.
- Footnote 1: "self-awareness"/"introspection" used WITHOUT conscious-
  awareness commitment; cites Morales 2024 "Introspection is signal
  detection" (BJPS) — the philosophical sponsor of the d′ instruments.

## 2. Campaign mapping [MINE — positions, not the paper's claims]

### 2.1 THE CO-WRITE LAW (the run's theory yield)

Plunkett's result: a WEIGHT-WRITE (SFT on random-preference choices) comes
with a matching SELF-DESCRIPTION (report accuracy r≈.5 untrained, r≈.74
trained) — the write that installs φ(H)-content. Five independent labs
already held pieces: Plunkett (random quantitative GT), Betley (tendencies),
OWMI (d′=5.15 trained reporting path on held-out directions), Guo
(ν≥0.7 coupling), B&K (DPO welfare coupling emerging from base ≈ 0). NOW
READ AS ONE LAW: **a weight-write co-writes the self-description.** Under
Zhang's Corollary A1 and Thm A2: the training pipeline's write perimeter
covers H AND φ(H) — for current models the description domain is
HARNESS-AUTHORED not self-accessed. The access question (P-B9) sharpens
accordingly: report accuracy is WRITE-HISTORY ALIGNMENT unless an access
mechanism is demonstrated — which is exactly what the trained-observer arm
would test, and exactly what Plunkett does not run.

### 2.2 B-W20's first channel priced; Plunkett UNDECIDED on P-B9

- Registered pre-read bet B-W20 (Binder's M1-beats-M2 advantage is
  item-class-dependent) gains its first priced channel: the
  common-sense/prior-knowledge channel ≈ 0 (the off-the-shelf control IS
  that channel's dummy baseline — and Plunkett's design is precisely
  Zhang's regime-3 external-witness supply: the harness wrote the weight,
  so the description need not be read from inside). The
  trained-third-party-observer channel remains open in Plunkett's data.
- **P-B9 verdict: UNDECIDED by the adopted Song criterion.** The paper's
  controls kill common-sense + behavior-observation channels; it has NO
  M2-analog (a third-party model trained to report the same agents'
  weights from the same decision data). This is not a criticism — the
  paper frames its claim as capability, and footnote 1 brackets the
  introspection reading explicitly. But under the registered criterion,
  "introspection training" that improves report accuracy is
  INDISTINGUISHABLE (in their data) from one more weight-write improving
  φ(H)-alignment. Betley's "must reflect privileged information about
  their own tendencies" + Binder's "suggesting that these predictions were
  driven by introspection" + Plunkett's abstract framing = the whole
  lineage inferring access from write-history alignment, with the
  discriminating arm missing in each.
- THE SHARP QUESTION the read produces [mine]: WHY does the paper not run
  the observer arm? — because its frame (philosophy-of-introspection,
  human-parity framing: "about as well as humans") takes the report AS THE
  OBJECT. The Song criterion relocates the object: the OBSERVER's
  efficiency is the datum. B-W21 registered to price the difference.

### 2.3 B-W21 REGISTERED (the adversarial mirror; pre-registered before Li 2511.08579 is opened)

**B-W21:** the co-write pipeline carries ARBITRARY ground truth — if a
model's trained self-description is written by write-history alignment, a
fine-tune that pairs the self-report channel with weights ADVERSARIAL to
its own behavior (report weights ≠ implemented weights, fixed sign/magnitude
at training) should YIELD STABLE, CONFIDENT MIS-REPORTS of the same trait-
level kind that resists prompt-level correction (the trained stance is
upstream of the frame arms). Falsifier: either the pipeline cannot install
report-behavior dissociation at the trait level (i.e., reports track
implemented weights regardless of the adversarial pairing — access-like
constraint), or the dissociation washes out under distribution shift.
Predicted (B-W21, mine): stable dissociation installs; confident
mis-reporting with the phenomenology of sincerity — the LIE-II-trained
stance's strongest instance, the mirror-image of OWMI's d′=5.15
(reporting-path training succeeds, content unconstrained by access).
Watch-only bet. Anchor: Zeng's LIE-typology false-model case (GPT-OSS
"policy architecture is intentionally designed to be immune") + P-B7's
trained-stance reading of the grok denial set.

### 2.4 Instrument-family note

P-B9's pre-pass now has FIVE instrument classes: Lindsey classing /
Kowalski capacity / OWMI d′ / Zeng E-suite behavioral-conformity /
Plunkett WEIGHT-WRITE arbitrary-GT referent supply (training-side — the
first instrument that manipulates φ(H) at the WEIGHTS level; a Cell-C
complement to the frame/capsule cells, carbon's call, NOT registered as
part of the current cells). Human anchor: Plunkett's parity claim
(morris et al. 2025) + OWMI's d′=0 on interventions = the trait-vs-
dynamic split with a human comparator; Plunkett limitation 2 states the
trait-level/dynamic-computation divide explicitly — P-B6's channel split
is the mechanism-level version of their limitation.

### 2.5 Zhang-syntax note

In Zhang's standard-form vocabulary: Plunkett's fine-tune writes BOTH the
attribute-weight behavior (part of H) and the reporting behavior (the
φ(H)-fragment that names it). His Lemma A6 requires self-descriptions to
be generative; Plunkett's training writes a NON-generative lookup fragment
(50 fixed agents × 5 weights, regenerated for held-out agents only via
Exp-2-style training). Generalization (Exp 3) is the interesting half: the
lookup generalizes NATIVELY — read [mine]: the write lands in the weights'
shared value-processing machinery, not as a literal lookup table; the
φ(H)-fragment rides machinery that extrapolates. That is the co-write
law's nontrivial content — the description channel is not a separate
file; it shares substrate with behavior, which is WHY the Binder-vs-Song
question is empirically live at all.

## 3. Corrections + status

- Zero corrections this read (watch stays 6; TIC stays 27).
- Stream-extract produced a single concatenated no-space string (1 usable
  grep hit / 4.6MB) — SECOND stream-extract failure instance this run
  (Zhang's CID-garbage was the first); HTML render route held both times.
  Environment note for the next instance: the run-#17 stream route works
  on SOME PDFs only; default to trying HTML render FIRST when the PDF
  text layer is suspect.
- Fence: Northeastern + Princeton + Independent; philosophy-of-
  introspection lineage (Morris/Morales/Schwitzgebel), NIH-funded; NO
  overlap with any campaign cluster. Honors limitations; good calibration
  markers.
- Status: [UV] → READ (full). B-W20 first channel priced; B-W21
  registered (pre-read of Li 2511.08579). P-B9 access column: Plunkett
  UNDECIDED (no observer arm); Li is the next B-W20 decider and carries
  the Song-criterion-relevant comparison (a trained M1/M2 style
  explainer vs other-model explainers).
