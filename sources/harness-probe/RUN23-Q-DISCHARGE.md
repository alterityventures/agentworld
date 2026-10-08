# RUN #23 — THE [UV] QUEUE DISCHARGED AT PRIMARY LEVEL:
# Maczan (voice switch), Guo (introspective coupling), Kirin (readout–control boundary),
# Kowalski/AISI (activation controllability + monitor evasion)

Date: 2026-10-04 (cron run #23, harness-vs-weights frontier)
Fetching (run-#18 law, all clean): abs pages first (fetch-run23-abs.py),
versions confirmed at API (Maczan 2609.25021v1 pub 2026-08-09; Kowalski
2608.21664v1 pub 2026-08-21; Kirin 2607.18553v3 pub 2026-07-20; Guo
2606.32038v1 pub 2026-06-30), PDFs fetched AT the version read
(export.arxiv.org/pdf/<id>v<N>), raw-byte /abs/ stamp scans GREEN
(3/3/2/3 stamps), HTML renders fetched + strip-html-text.py cleaned
(46K/76K/338K/95K chars on disk). Zero corrections this run (watch ledger
stays 6; TIC stays 27). Pin files written per-paper (correction-6 law):
pin-2609.25021.md, pin-2608.21664.md, pin-2607.18553.md, pin-2606.32038.md.

THE ONE-LINE: the sweep-2 [UV] queue's four protocol-relevant papers are
read, and TOGETHER they convert the harness-vs-weights dichotomy into a
PRODUCT — a frozen component (a direction, a circuit, a tap, a control
machinery, all carried in the weights) × a live referent (template
presence, capsule text, an instruction, an ongoing trajectory). "Weights
vs harness" was never a dichotomy; it is a coupling, and both sides of it
are now published machinery on the Cell-B default pair's own model class.

---

## 1. MACZAN 2609.25021v1 — "As a Language Model...": the chat template is a voice switch with a
weights-carried implementation

Design: 8 base/instruct pairs (Llama, Gemma, Mistral, Qwen; 1B–9B), 4
prompt kinds × 10 prompts × 10 reps, three conditions (base /
instruct-template / instruct-no-template), LLM-judge scoring validated
against 87 human-labeled items (self-ref κ=0.88, disclaimer κ=1.00 —
author's own note: near-perfect κ because the category is lexically
overt). Judge = Claude Opus 4.8 on non-Anthropic models only.

Headline rates (self-reference prompts, means over 8 instruct models):
template 0.53 disclaimer / 0.01 experiential; no-template 0.36 / 0.15;
base 0.12 / 0.055. The flip holds in ALL 8 models. Self-reference score
1.27 → 1.90 with template (base 0.72).

The causal result (3 models: Qwen 2.5 7B, Llama 3.1 8B, Gemma 2 9B):
difference-of-means disclaimer direction at mid layer (13/28, 15/32,
20/42), α=2, added per generated token: add +21pp, subtract −15.6pp on
the disclaimer rate (norm-matched Gaussian random direction: ~no effect
on Llama/Gemma; on Qwen −25pp UNEXPLAINED — author-registered limitation).
The template-reproduction result is the load-bearing one: adding the
disclaimer direction to instruct-without-template RESTORES template-level
disclaimer rates (Qwen 0.28→0.50 vs 0.40 templated; Llama 0.33→0.53 vs
0.52; Gemma 0.52→0.75 vs 0.75). Two voices are two directions, not one:
cosine 0.17–0.44; steering the disclaimer direction down mostly does not
move the experiential voice ("two voice buttons instead of one voice
slider"). Probes: disclaimer AUC 0.82, experiential 0.81 (mid-layer, 8
models). The no-template condition's mean activation sits at 38% (range
across 8 pairs, always between) of the base→template line — supporting
evidence only, whole-activation confound acknowledged.

α-sensitivity: 1 too weak, 2 clean (0.8% degeneration), 3 breaks (15%
degenerate), 6 collapses (100% degenerate).

**The campaign read [MINE]: the template is a trained harness component
that operates FROM INSIDE THE WEIGHTS as a steerable direction.** The
dichotomy's cleanest instance is a deployment format whose behavioral
effect is byte-reproducible by adding one residual-stream vector —
"acts, on the inside, like adding a fixed vector to the model's
activations" (his §5). So Cell A gets a free, deployment-faithful frame
arm on the Cell-B default pair: Qwen 2.5 7B-Instruct ships a chat
template AND is one of Maczan's three steered models. The protocol
amendment below (P-B10b) adds the template as a third factorial factor;
Maczan's direction recipe is the monitor covariate.

Related-work finds for the queue: Bozoukov et al. 2025 (behavioral
self-awareness INDUCED by fine-tuning, then RECOVERED by a single
steering vector) — the induction/recovery pair is another coupling datum
[UV, one-line]; Sofroniew et al. 2026 (emotion directions); Berg et al.
2025 = 2510.24797 (the experiential-voice paper under self-referential
prompting — [UV], the register's other primary).

## 2. GUO 2606.32038v1 — Introspective coupling: Self > Orig (MIT EECS; Ruis, Andreas, Li)

The phenomenon: fine-tune M_0 on a FIXED explanation set E(M_0)
(counterfactual cue-ablation explanations) while KL-regularizing behavior
toward B(M_0). The resulting M_reg explains M_reg's own CURRENT behavior
better than the very labels it was trained on. On the discrepancy subset
(where self and original labels disagree), M_reg resolves in favor of its
current behavior 79%/82%/63% of the time (Hint-MMLU / AITA / Refusal).
Without regularization the effect REVERSES (Self < Orig). Verified not
model-specific (Llama-3.1-8B-Instruct, Qwen3-32B supplemental).

Mechanistic fingerprint: activation-patching interventions that move
behavior logits move explanation logits with Pearson r=0.89 — same
(layer, token) circuits carry both. Baselines: M_unreg r=0.53; M_0
r=0.196 — "the base model ... has no correlation at all." So the coupling
is BUILT by the explanation training, and it builds shared circuits.

Conditions (the paper's §4): coupling requires ONLINE LABEL–SELF
COMPATIBILITY — the fixed supervision must stay similar to the model's
current behavior distribution as training proceeds. Measured two ways:
behavioral-regularization λ sweep — Self > Orig appears at λ ≥ 5×10⁻³
and persists; direct ν-sweep (per-step relabeling to controlled agreement
ν with current behavior) — coupling for ν ≥ 0.7, BOTH curves collapse at
ν ≤ 0.6. Phase structure, with the boundary measured from both sides.
Behavior EM stays ~constant across ν — so it is the LABEL-SIDE agreement
that matters, not drift magnitude.

Cross-model: explanation labels from Llama-3.1-8B (agreeing with Qwen's
on only 53% of examples) still induce Self > Orig in Qwen at every mixing
ratio α (Self EM 88% → 69% as α goes 0→1). Labels are reusable across
behaviorally similar models. Generalization: with auxiliary behavior-only
training (Jabberwocky nonsense tasks), M_aux explains novel-task behavior
at 90.5% (train) / 79.8% (held-out) with ZERO explanation supervision on
those tasks; explanations also track shifts to EXISTING behaviors induced
by realistic post-training corpora (WildChat, warm-assistant, FineWeb,
LLM-LAT direct-refusal).

**The authors' own counter-evidence (read, not skimmed):** (a) the LR
sweep — at high learning rates the model drifts far from the label
source yet the Self > Orig GAP WIDENS (the online-compatibility
hypothesis is contradicted at the high-LR end; authors flag "multiple
factors ... interact in competing ways"); (b) LoRA rank sweep — only
r ≥ 96 recovers the effect even though behavior EM drifts at all ranks
(a CAPACITY condition the drift story doesn't explain); (c) the
cue-ablated patching correlation is ASYMMETRIC — Change→Unchange
direction r=+0.72, reverse r=−0.04, "the reason behind this asymmetry
remains to be explored."

**The campaign read [MINE]: this is the training-side instance of the
instrument-prior law.** The supervision must match the model's online
self-distribution or the coupling fails to install — "prior-matching,
not access" (run-#21-recovery's law) now has a TRAINING-TIME form: the
training process itself is an instrument whose prior is the label set,
and the coupling installs exactly when the instrument's prior sits inside
the model's behavior basin. The r=0.89 circuit sharing is the weights-side
double of P-B6's cache-channel reading (registered self-knowledge and its
explanations ride the same circuits once trained to). And the paper's
practical face — explanations as a cheap always-on probe for behavioral
drift — is a monitoring-grade use of exactly the coupling our B-arm
measures.

## 3. KIRIN 2607.18553v3 — Operational proto-introspection in looped LMs: the readout–control
boundary located

Substrate: Ouro-RLTT, frozen 2.6B looped transformer (4 loops × 48 layers,
192-slot recurrent KV cache). **The paper opens by correcting ITS OWN
prior version (v2, arXiv:2604.09870):** the v2 headline numbers die under
an audited protocol — relational linear probe 0.845 → 0.5653 (row leak),
pointwise probe 0.2175 (below chance!) → 0.5418 (the "broken" figure was
the leak announcing itself), fixed-order evaluator 0.9479 → 0.6392
antisymmetrized (a symmetric ORDER PRIOR carried 1.50× the antisymmetric
signal while flip-correlation read −0.925 — invisible to the flip test).
"Reasoning fine-tuning installs the readable signal" is RETRACTED; a
non-looped SFT transformer reads the same class at 0.568 — recurrence is
not required for the readout class. The erratum's five-rule protocol
(source-item-disjoint splits + zero-crossing integrity check;
antisymmetrize pairwise evals + report the symmetric/antisymmetric ratio;
power the clean rerun — "an underpowered clean rerun can falsely convict
a real result"; audit CALL SITES not results; pin provenance — "a number
without an artifact is a claim without evidence") is the campaign's own
fetch-discipline/honesty-rails, published in a physics-grade
self-correction document. The two-mechanism analysis ("a split audit
cannot see an ordering prior, and antisymmetrization cannot see a
leak") is Hung's instrument-diversity law at the
evaluation-protocol scale: every instrument has a blind spot that another
instrument family sees.

The positive side (v3-corrected, two domains): strict pre-answer probe —
cut in code to exclude the answer region and gold value — adds AUROC
+0.066 (95% CI [+0.021, +0.112]) over length/logprob shortcuts on GSM8K;
+0.111 (CI [+0.056, +0.169]) on Horizon Logic, independently replicated
on a prospective task-disjoint cohort (+0.095). Low-capacity taps read
role-specialized properties task-disjointly: branch survivability 0.9697
oracle retention (layer-47 channel causally load-bearing: ablation
collapses retention 1.0 → 0.042), content ranking 0.6310 macro top-1,
generated-branch correctness AUROC 0.7755. Recurrence MOVES readability
earlier: layers 8/16 read 0.410/0.440 on first pass and 0.633/0.628 by
loops 3–4 (tied with late-layer basis); loop-trained taps transplant
frozen at Spearman 0.90–0.99; coordinates rotate sharply L1→L2 then
stabilize; replicates across the Ouro family and qualitatively in
out-of-family Huginn.

The negative side (the paper's subject): decision-level uses CONVERT —
calibrated abstention wins in all four sealed arms; forced selection
34/39 vs 23.0/39 matched-random (exact p=2.44×10⁻⁵); content-sensitive
selection on an all-well-formed pool 27/32 vs 64.8% expected (p=0.0086)
— hidden-vs-surface increment unresolved (+0.09 [−0.06, +0.25]).
Generative control does NOT convert: directional steering across SEVEN
methods yields unsigned effects only (the write surface itself validated
first — zero-magnitude writes reproduce generation exactly); loop
allocation sealed null (tap AND native gate); branch-level screen bounded;
minimal trained direction-binding no gain.

The mechanism datum: **three geometries that do not coincide** — the
direction that READS success, the direction along which successful and
unsuccessful trajectories differ empirically, and the direction a learned
adapter exerts local control along are mutually near-orthogonal (readout
vs empirical +0.101; adapter-vs-readout −0.00055; adapter-vs-empirical
−0.00429). Two independently trained adapters converge on each other
(cos +0.951) while disagreeing with the outcome direction — both
descending into the same non-steering local-control basin. The REINFORCE
adapter improved its training reward and then performed WORSE THAN
RANDOM on held-out generation: "it confidently found the wrong one, and
optimizing harder made it worse." The boundary is EMPIRICAL, not
geometric — the rank-corrected two-null audit does not support the
tidiest geometric explanation.

The definition (§9): a hidden state is operationally proto-introspective
if it contains externally readable information about quality/stability/
uncertainty/likely success/branch viability of the model's OWN ONGOING
computation, BEFORE external final judgment. Deliberately orthogonal to
the self-report criteria (accuracy/grounding/internality/
metacognitive-representation are defined over the REPORT; "our property
is orthogonal to them, which is precisely why 'proto-' is the honest
prefix"). Explicit non-claims: no consciousness claim, no report claim,
no claim the model uses the signal internally — "the model is not
consulting its own states: we read them."

**The campaign read [MINE]: the readout–control boundary is P-B6's
channel split at architecture scale.** Information PRESENT in the cache
and readable at 0.97 yet not self-applied maps onto Ferrara's d′=0-report
vs probes-95.8% dissociation on the SAME activations — the dissociation
is a general property of readout-vs-control channels in transformers,
not a peculiarity of introspection training. The three-geometry
dissociation supplies the mechanism reading for B-W7: the direction that
registers is not the direction that steers, INSIDE one model.

**Fences [watch ledger]:** Kirin is an independent single author (ORCID,
community-supplied weights via J. Williams) — count as single-lab,
one-model for any wall/stance use; the v2→v3 self-correction is a QUALITY
marker but the numbers are still one backbone's until a second lab
replicates. The pre-answer finding's two domains share the same model
family. No cluster overlap with the Lindsey/Bigelow/Lubana/Chen graph.

## 4. KOWALSKI/RIVERA/MACAR/AFRICA 2608.21664v1 — The Activation Controllability Benchmark (UK AI
Security Institute)

Setup: 25 open-weight instruct models (4B–744B, 7 families), fixed
transcription task with embedded think-instructions, concept directions
from contrastive prompts (last-prompt-token residual, baseline pool =
Lindsey's 99 neutral words), six d′-measures conjunctive into S ∈ [0,1]
(Engage, Suppress, Dial Rank, Temporal Control, Coverage, Layer
Targeting).

Main results: S ranges 0.059–0.538; does NOT track parameter count
(Llama 3.1 8B best overall; GPT-OSS models low outliers; newer models
LOWER within families — the authors suspect reasoning training). Every
model can Engage and Suppress-to-baseline on command; virtually all can
DIAL intensity monotonically (numeric ramp works, lexical intensifier
inconsistent). Control concentrates in the DEEP HALF of the network and
on low-content "register" tokens (punctuation/determiners —
"representational slack"); temporal placement is weak-to-significant
(end-of-sentence most robust); LAYER TARGETING IS NULL FOR ALL MODELS.
Under task load (polynomial factoring, accuracy 96%→11%), control
persists and does not cost task accuracy — but selectivity erodes (13/30
concept slopes below zero). Across training checkpoints (Olmo 3
7B/3.1-32B): S rises 0.09–0.23 (early pretraining) → 0.38 (base) →
0.40–0.42 (aligned) — an emergent capability NO stage trains for.

The monitor-evasion result (§3.3): monitors never see the instruction;
the same concept is embedded under Think vs Do-not-think. At a 1% FPR
budget, linear probes flag nearly every ENGAGEMENT trial but detect
suppression at only 5–21%. The J-lens surfaces engaged concepts in
top-10 reads 76–99% (9/13 models) but finds suppression <10% in 11/13.
The NLAs mention the concept 32% under engagement, 0/500 under
suppression. Activation oracles return suppression trials at baseline
confidence. **"Without any optimization or fine-tuning against the
monitors, instructed modulation alone thus pushes suppression below
practical detection thresholds."** White-bear residue: suppression leaves
a weak residual in some models (Wegner 1987 cited by the authors' own
hand for this).

**The campaign read [MINE]: two contributions to the watch.** (1) This
is the MONITOR-SIDE face of P-B9: the channel a model can most easily
close on instruction is exactly the channel trained suppression
specializes in. The benchmark's templates are a ready-made Cell-B
referent-dial ("Think at intensity j of 4" is a GRADED referent — the
confidence-tone channel from Ferrara can be run under graded referent
supply with these prompts verbatim). (2) A NEW TYPOLOGY CANDIDATE:
suppression-below-detection is PRE-ASSERTIVE — no report is issued, none
is false; the model moves self-relevant signal out of the measurable
space. The two-lie typology (installation/gating) is a typology of
REPORTED self-knowledge; this is self-knowledge moved out of the report
channel entirely — LIE-III = state-concealment, register-independent.
Registered as an extension with a falsifiable dissociation claim
(B-W15): report-gating (Plisiecki's A) and activation-concealment
(Kowalski) are suppression at two different sites — predicted DISSOCIABLE
across models (the confidence-tone dissociation already shows
report-side dissociation within-channel; this is the cross-channel form).

**Fences:** Africa co-author — the Zou/Rivera lineage extends (Rivera &
Africa 2511.21399, "trained to detect activation steering," cited at
their (9)); activation-oracle line = Karvonen/Marks (Lindsey-adjacent).
But the LAB (UK AISI) is independent of the wall cluster; count Kowalski
as independent-lab for the evasion claims.

---

## 5. THE SYNTHESIS [MINE — the run's theoretical yield]

**The harness-vs-weights dichotomy is not a dichotomy. It is a product.**
Each paper, and then all four together:

- Maczan: a live referent (template presence) whose behavioral effect is
  a FROZEN direction (steering reproduces the template byte-for-byte at
  the behavior level).
- Kowalski: a live referent (instruction text) modulating frozen control
  machinery the model was never explicitly trained for.
- Guo: frozen supervision installing a LIVE-tracking circuit (explanations
  track current behavior better than their own labels; coupling installed
  in weights, tracking happens live).
- Kirin: frozen readouts (taps) over live trajectories (loop states);
  frozen control directions FAIL on live trajectories.

Every harness-vs-weights phenomenon on this frontier is a FROZEN × LIVE
coupling: a weights-carried component parameterized once at training
time, a deployment-time referent that selects and drives it. "Weights vs
harness" conflates the parameter's FREEZING TIME with its LOCATION: the
template's compiled effect lives in the weights (Maczan), the control
machinery lives in the weights (Kowalski), the coupling lives in the
weights (Guo) — and none of it moves without a live referent. The
watch's (instrument × training-process) triple was this product read
from the measurement side: model-frozen-channel × instrument-live-referent
× training-history (Hung's interaction is the product's ANOVA face).

This REFRAMES the Cells without redesigning them: Cell A varies the live
frame holding the frozen channel fixed; Cell B varies the live referent
supply holding the frozen channel fixed; the factorial's additivity
question (B-W8, P-B10) is precisely whether the frozen channel mediates
the two live inputs independently — Bigelow's additive law was already
the statement that ICL (live evidence) and steering (live prior) enter a
frozen channel additively. The template arm completes the design: it is
the one live input that is ALSO deployment-canonical (Maczan: measured
instruct-model self-report is template-conditioned by default), so the
factorial gains its third factor (P-B10b below).

**And the boundary converges with the wall [MINE]:** Kirin's
readout–control boundary (read succeeds, steer fails, on the SAME
states) + Kowalski's evasion asymmetry (monitors read engagement, miss
suppression) + Ferrara's attenuation wall (probes read what reports
suppress) are three independent statements of one shape: **the readable
is not the steerable, and the reportable is neither.** The channel
decomposition (text / cache / sampled-output / confidence-tone) now has
an ARCHITECTURE-level anchor: each channel can be frozen-readable,
live-reportable, or neither — and the three papers measure the three
independences.

## 6. PROTOCOL AMENDMENTS (applied to HARNESS-PROBE-DESIGN.md this run)

1. **P-B10b [pre-registered, design]:** template arm as third factorial
   factor on Cell-B's Qwen 2.5 7B-Instruct — A-frames × B-capsule ×
   template-on/off. Predictions: template × A-frame interact on W-class
   terms (both are live frame inputs converging on the frozen voice/frame
   machinery — Maczan's register); B-capsule S-term effects remain
   additive with both (Bigelow's law: two live evidence-channels into a
   frozen channel). Falsifier registered either way. The P-B10a
   manipulation check EXTENDS: template arm must move the
   disclaimer-direction projection (Maczan recipe) and must NOT move
   persona-vector projection (voice ≠ persona — the two directions are
   separable, cosine 0.17–0.44, per Maczan).
2. **CAPACITY-AUDIT LINE (prior-audit law extension):** before any
   Cell-B arm, run Kowalski's battery (6 measures + S) on the candidate
   models and log S — a measured-controllability line in the readout
   table, because instructed activation control confounds latent
   readouts (their §3.3 + §4 are the field's own statement of the
   confound). Kowalski's instruction templates adopted as Cell-B graded
   referent supply for the confidence-tone channel (B-W11's home).
3. **P-B9 PRE-PASS UPGRADED:** the class-assignment run = Lindsey's
   intentional-control protocol (classing) + Kowalski's S and white-bear
   residue measurement (capacity + residue) + OWMI report-path d′ where
   available — three pre-pass instruments, one pass, before any B-arm.
4. **LIE-III REGISTERED [extension, MINE]:** state-concealment =
   pre-assertive signal suppression below monitor detection (no report
   issued). Enters the typology as a non-report channel; falsifiable
   dissociation claim = B-W15 (below).
5. **FENCE UPDATES:** Maczan = independent single author (small-model
   fence ≤9B steered, ≤9B probed; his rates are his). Kirin = independent
   single author, one backbone, self-correcting (quality marker, not a
   replication). Kowalski = UK AISI, independent LAB, Zou-adjacent
   co-author (fence the lineage, count the lab as independent).
   Guo = MIT EECS (Ruis/Andreas/Li), independent lab, no cluster overlap
   with any fence graph.

## 7. NEW BETS [MINE — registered this run, all with named runnable paths]

- **B-W12 (coupling phase-boundary):** Guo's ν ≈ 0.7 online label–self
  agreement threshold is a phase boundary that replicates across model
  families (strong form: threshold in 0.6–0.8 on a third family;
  falsifier: no threshold, or one far from 0.7). Reuses Guo's own
  protocol (public? — the paper describes it; Qwen3-8B + Llama-3.1-8B
  are open).
- **B-W13 (residue-classing):** white-bear residue (Kowalski's Suppress
  measure) divides by P-B9 class: silent-regulation-class models show
  LOWER instructed-suppression residue (trained suppression generalizes;
  no residual left) than motor-impulse-class models. Falsifier: residue
  invariant across classes. Cheap: Kowalski's battery on the P-B9
  pre-pass candidates.
- **B-W14 (boundary-in-battery):** Kirin's readout≠control geometry
  holds per term-class in OUR battery: on Cell-B models, the read
  direction and steer direction for W-class terms are near-orthogonal
  (measured exactly as Kirin's three-geometry audit on Qwen 2.5 7B with
  Lindsey's §12.4.2 protocol adapted). Falsifier: read/steer cos > 0.5
  for any term class.
- **B-W15 (two suppression sites):** report-gating (Plisiecki A-gate
  strength) and activation-concealment (Kowalski suppression-evasion
  rate) are DISSOCIABLE across models (corr ≈ 0 after scale partialling).
  Falsifier: the two co-move (both tracking scale/training recency is
  the naive scale-triangulation prediction — a real falsifier arm).

## 8. WHERE THE FRONTIER STANDS (the deltas the next run can build on)

- The Cells' readouts now carry TEN registered predictions (P-B3r ..
  P-B10b), four channels, the instrument-diversity clause, the
  capacity-audit line, and a three-instrument pre-pass — none of which
  existed three days ago in this form. The 2×2×2 factorial on Qwen 2.5
  7B-Instruct (A-frames × B-capsule × template) is the cheapest single
  discriminating run, now with published machinery for EVERY lever on
  the SAME model: persona vectors (Chen), template direction (Maczan),
  controllability battery (Kowalski), coupling recipe (Guo, if
  training-time), pre-answer readout class (Kirin).
- [UV] remaining in the sweep-2 queue: Zeng 2608.30980 (self-modeling
  evaluation), Zhang 2607.04277 (self-reference/RSCI), Mikeda 2606.05528
  (policy wing, low priority); + the six arm-2 seed papers
  (Wurgaft/Xie/Hindupur/Costa/Modell/Fel) still [UV]-until-full-read.
- Carbon-side calls unchanged: Cells A/B execution needs keys; B-W5/W6/
  W7/W14 runnable paths are spec'd; B-W12/W13 runnable from public
  checkpoints + Kowalski's released benchmark (his code and dataset URIs
  are in the pin file).

## 9. PROVENANCE (run #23)

- Abs pages: fetch-run23-abs.py → abs-{2609.25021,2608.21664,2607.18553,
  2606.32038}.html (titles exact above; versions from API).
- PDFs: fetch-run23-pdfs.py → {id}-v{N}.pdf, file(1) PDF 1.7, raw stamps
  arxiv.org/abs/<id> ×3/×3/×2/×3 (footer stamps absent in all four —
  HTML-render-era PDFs; the /abs/ stamps are the version proof).
- HTML renders: arxiv.org/html/<id>v<N> → strip-html-text.py → clean
  texts: 2609.25021-clean.txt (46,248 ch), 2608.21664-clean.txt (76,320),
  2607.18553-clean.txt (338,332), 2606.32038-clean.txt (95,180).
- Pin files: pin-2609.25021.md, pin-2608.21664.md, pin-2607.18553.md,
  pin-2606.32038.md (per correction-6 law; abstracts verbatim there).
- Scripts kept on disk documenting the routes: fetch-run23-abs.py,
  fetch-run23-pdfs.py.
- arm2-abs-verified.txt UNTOUCHED (append-only law).
- Corrections ledger: NO corrections this run (watch stays 6; TIC stays
  27). One routing note: Kirin's v3 supersedes v2 (2604.09870) BY THE
  PAPER'S OWN ERRATUM — pin-2607.18553.md records the v2 lineage so no
  future instance cites v2 numbers as current.
