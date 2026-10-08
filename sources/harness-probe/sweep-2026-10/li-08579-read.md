# READ — Li, Guo, Huang, Steinhardt, Andreas 2511.08579v3 "Training Language
# Models to Explain Their Own Computations" (run #26, full read)

Pin: pin-2511.08579.md. Fetch: fetch-li-08579.py GREEN (abs title exact;
v1 11 Nov 2025 → v3 revised 9 Feb 2026; PDF 2.4MB stamps ×4 any/×3
with-version; HTML render 600KB, stamp present). Strip:
strip-html-text.py → li-08579-clean.txt (100,968 chars, 1,576 lines,
COMPLETE: abstract → App H + references). Claims verified against raw
HTML by verify-li-08579-claims.py: 19 numeric checks + 10 verbatim
sentences, all GREEN.

## What the paper is

Transluce + MIT CSAIL. Fine-tune EXPLAINER models to natural-language
answers to three question types about a TARGET model, ground truth from
mechanistic-interpretability procedures (not from any model's behavior
or training data): (1) feature descriptions (what inputs activate SAE
direction v at layer l; GT = simulator-scored autointerp descriptions,
Eq. 2); (2) activation-patching outcomes (does/what output changes when
h_{l,t}(x) ← h_{l,t}(x′); GT = actual patching runs, Eq. 4-5); (3)
input ablations (does removing hint token-span x̃ change the answer;
GT = actual reruns without x̃, Eq. 8). Explainer receives the target's
activation vector inserted as a CONTINUOUS TOKEN at the explainer's
embedding layer (per-layer projection Π_l learned where dims differ).

The Privileged Access Hypothesis (their capital-H Hypothesis): models
trained to explain their own internal computations can do so more
accurately than OTHER models trained to explain them, "even when the
other model is significantly more capable." Footnote 2 honesty: target
frozen, only the explainer is fine-tuned — "does not constitute
self-explanation in the strictest sense"; "self-explaining" used in the
loose sense throughout.

## Verified results (all checked against raw HTML)

FEATURE DESCRIPTIONS (Llama-3.1-8B target; Table 1):
- Self (Llama-3.1-8B, full FT): 76.2±0.9 LM judge / 45.1 sim / 49.7 ACT
  / 32.0 ΔACT. LoRA ≈ same (76.0/45.6/50.6/34.0).
- Llama-3-8B (aligned sibling, same arch, older training): 77.0/44.6/
  49.3/32.4 — NOT significantly different from best (bold convention)
  on any metric. THE SIBLING MATCHES SELF.
- Llama-3.1-8B-Instruct (77.1/42.7/46.9/29.9): judge ≈ self, sim
  metrics WORSE.
- Qwen3-8B (same size/dims): 70.3/40.6/21.1/12.3 — catastrophically
  fails on full activations and ΔACT (where GT requires the target's
  own activation geometry, not label text).
- Llama-3.1-70B LoRA: random proj 63.9/39.5/12.6/12.2; PRE-TRAINED
  projection (alignment-minimized on FineWeb) 74.1/45.2/33.8/20.6 —
  alignment pre-training recovers 14% SAE, 2.7× ACT, 1.7× ΔACT.
- Baselines: NN 58.5/33.7/38.9/18.5; SelfIE best-of-5 40.1/36.4/43.3/
  21.0; gold SAE labels 100 judge / 43.3 sim (gold labels are NOISY —
  §A.3: only 27.7% of judge-zero cases are genuine explainer errors).

ACTIVATION PATCHING (Table 2/5): Qwen target: self 64.0±0.4 EM /
Llama-cross 54.1±0.4 / untrained-Qwen 5.02±0.2. Llama target: self
48.6±0.7 / Qwen-cross 41.7±0.7 / untrained 3.2±0.1.

INPUT ABLATION (Table 2/6, the Binder-adjacent task): Qwen target: self
83.4±1.0 EM / Llama-cross 58.1±1.3 / untrained 8.9±1.5. Llama target:
self 63.8±1.3 / Qwen-cross 56.7±1.3 / untrained 8.1±0.8.

DATA EFFICIENCY (§4, Fig 5): self-explaining reaches 71-89% of end
performance at 0.8% of training data (1024 samples/layer); Qwen-cross
reaches 35-66%; "approximately a hundred times more sample-efficient
than a nearest neighbors baseline."

UNTRAINED CHANNEL (their new measurement of Chen et al. 2505.05410's
hint-report failure): untrained Qwen predicts has-changed=True only
8.6% of the time; 96.4% of its content-match points come from
"unchanged" predictions (10.3% on changed ones). "No pre-trained LM
would ever report using a hint" (their words, citing Chen). "Explicit
fine-tuning is essential to elicit faithful explanations of decision
rules."

THE COVARIATE (§C.2, Table 4 — the paper's own mechanistic find):
explainer-target ACTIVATION ALIGNMENT predicts explanation performance.
SAE activation-pattern similarity vs Llama-3.1-8B: Llama-3-8B 93.66%
±14.89, Llama-3.1-8B-Instruct 88.63%, 70B-pretrained-proj 54.25%, Qwen3-8B
0.10% ±11.94 (statistically ZERO). Dot-product similarity ranks the
same. "We posit that activation similarity between the explainer and
target model predicts explainer performance" + §C.2 "explainer
performance tracks the activation similarity of the explainer,
indicating alignment between activations predicts verbalization
capability." Ordering verified: 93.66 → sibling≈self; 88.63 → Instruct
below self; 54.25 → 70B middle; 0.10 → Qwen last on sim metrics.

GEMMA-2-9B REPLICATION (App C.1, Table 3): Gemma-2-9B self 43.45%±0.91
vs Gemma-2-9B-Instruct 57.12%±0.87 vs Llama-3.1-8B-cross 34.45%±0.88
(NN 32.4-33.07, SelfIE 24.07). EXCEPTION to self-advantage: the
instruction-tuned variant BEATS the base self by +13.7 — "instruction-
tuning makes a significant difference" (their reading: abilities
conferred outweigh the alignment drift). The self-advantage is NOT
universal — and the sign of the Instruct effect FLIPS by family
(hurts Llama-3.1: 76→42.7 sim; helps Gemma-2: 43.45→57.12).

ABLATIONS (§D.2, App C.3): explainer output robust to ablating layer
annotation (77.3% token match with layer removed, 75.2% with layer
CORRUPTED); layer+token decodable from activation+context alone at 98.7%
EM — layer annotation is nearly redundant information.

HONESTY MARKERS: §6.3 states the debate verbatim — "A central debate in
this literature concerns whether models have privileged access to their
internals, or whether introspection merely reflects their strong
predictive capacity to learn external correlations (Song et al., 2025a;
Song et al., 2025b; Li et al., 2025)" (NB: that Li = Mei Li et al.
"privileged information?" workshop paper — different Li, see pin).
Impact Statement names the risk verbatim: greater self-understanding →
"operating in one way during evaluation and another way during
deployment"; self-verbalizations "must always be validated against more
rigorous techniques."

## The campaign mapping (registered reading — see watch ADDENDUM 10)

1. B-W20 RESOLVED: FALSIFIER FIRED — refuted as registered [with an
   in-run CORRECTION #31 on my own first statement, see below]. The
   own-advantage is present and positive in EVERY measured task ×
   metric cell; it is NOT concentrated on training-distribution-cue
   items (the cue-rich decision-rule class shows 25.3 EM; the
   cue-poor mechanistic features task shows 29 on ACT-simulator —
   equal-or-larger). **CORRECTION #31 (metric-mix class, caught by
   re-derivation before the follow-up commit): my first registered
   statement quoted Δ≈6 on features (the LM-JUDGE metric only) and
   called decision-rules "LARGEST" (EM metric only) — a per-row
   metric pick that manufactured a concentration pattern. The
   corrected reading: magnitudes across cells are
   features-ACT 28.6 > ablation-EM 25.3 > patching 9.9 >
   features-judge 5.9 (all vs the misaligned Qwen explainer) ≈ 0 vs
   the aligned sibling. What B-W20 got wrong: the VARIABLE (item
   class / training-distribution cues). What survives: the
   instrument-referent resolution aim — the covariate is ACTIVATION
   ALIGNMENT (§C.2/Table 4), with the Qwen explainer's own
   within-task split (70.3 judge vs 21.1/12.3 sim) as the
   alignment signature at single-observer scale.
   THE NEW STRUCTURAL FIND (from re-reading §2.4 + App F): the
   input-ablation explainer receives NO activation token — text-only
   input (question + hint; Eq. 9 conditions on x, x̃ only), so the
   25-point ablation self-advantage is NOT input-geometry
   compatibility; it is PROCESSING-compatibility (the Binder
   mechanism at mechanism-GT level: the fine-tune lands on machinery
   that already computes the self's own decision). Two compatibility
   registers, one covariate family: input-geometry (features/
   patching; Table 4 measures it; sibling ≈ self) and processing
   (ablation; sibling control MISSING — B-W26 registers the decider).
   Write-history compatibility (Plunkett/Guo/B&K) is the third
   register — the co-write law's. **B-W25's quantifier covers all
   three: no access claim counts as demonstrated unless it beats the
   best-aligned third party per register.**
3. The untrained channel ≈ 0 everywhere (5.02 EM / 8.6%
   has-changed-True / SelfIE 40.1) = Song Study 2's null at the
   mechanism level; the trained channel > 0 everywhere (Binder
   M1>M2; OWMI d′=5.15; Plunkett .74; Li all three tasks). The
   Binder-vs-Song conflict resolves as TRAINED × UNTRAINED +
   alignment-indexed, not item-class, not model-global.
4. Co-write law second face [MINE]: Li's design is the co-write law's
   MECHANISM-GT twin (Plunkett = behavioral GT, random weights; Li =
   mechanistic GT, frozen target). The report channel is
   trainable-onto-ARBITRARY-GT in both directions — and the paper
   itself names the reverse write (explanations→behavior, §7
   "unsupervised alignment") + the misuse case (situationally-aware
   deception, Impact Statement). Fence: same cluster as Guo
   2606.32038 (Guo + Andreas + Belinda Li on both) — the co-write law
   STAYS five-lab; this is the Guo cluster's second instrument.
5. P-B9 pre-pass inventory: SIX instrument classes (add
   mechanism-verbalization). Access column verdict state: untrained ≈ 0;
   trained > 0; alignment-relativized; strict-Song-privilege
   UNDEMONSTRATED (B-W25).
6. Instrument-prior law's third instantiation [fenced-convergence
   note]: the Qwen explainer's failure is a PRIOR-GEOMETRY mismatch
   (0.10% similarity), and the two metrics (LM-judge vs simulator)
   split exactly as a prior-mismatch audit predicts — Qwen scores
   70.3 on label-text similarity but 21.1/12.3 on
   activation-prediction. Readout fidelity is a relation, again —
   at the mechanism-verbalization level now.

## Bets registered this run (full text in watch ADDENDUM 10)

- B-W22 (alignment-matrix generalization): on Cell-B candidate models
  (Qwen2.5-7B-Instruct + Llama-3.1-8B), explainer-target performance
  across the pair is predicted by measured activation alignment with
  the self-diagonal max; falsifier: cross-explanation performance
  uncorrelated with alignment. Cheap: Li's code is released
  (github.com/TransluceAI/introspective-interp).
- B-W23 (Instruct-effect sign = base-model chat-format maturity, in
  the Gemma-helps/Llama-hurts directions; Gemma-side Table-4
  equivalents measurable from their code). Falsifier: sign is
  family-invariant or reversed.
- B-W24 (cross-task transfer of explanation training is
  positive-but-partial, mirroring Plunkett's cross-weight transfer
  .46→.71; their §5 trains fresh explainers per task — the transfer
  cell is OPEN in their design). Falsifier: zero transfer or full
  unification.
- B-W25 (NO strict-Song privilege without an aligned/exclusive
  challenger): no study will beat the BEST-ALIGNED third-party
  explainer by a significant margin on mechanistic-GT tasks at
  matched data/input, unless the self-explainer has a channel the
  third party cannot access. Falsifier: such a margin demonstrated.
  Evidence base: Table 1's sibling-null (features task); the sibling
  arm is MISSING on patching/ablation — those are the cells to watch
  (Karvonen 2512.15674 [UV] runs activations-as-input at scale —
  natural decider). B-W25's quantifier covers ALL THREE compatibility
  registers (input-geometry / processing / write-history).
- B-W26 (THE PROCESSING-REGISTER DECIDER, registered after correction
  #31): on the input-ablation task (text-only explainer input, Eq. 9
  — no activation token), a well-aligned sibling explainer trained
  on the same GT FAILS to reach self-level performance — the
  processing-register self-advantage survives the alignment control.
  Falsifier: the aligned sibling matches self on ablation-EM (then
  the ablation advantage is ALSO compatibility, one register
  shorter). Runnable: their released pipeline, one extra training
  arm (Llama-3-8B explaining Qwen3-8B's ablation outcomes / the
  reverse; and Gemma-2-9B-instruct explaining Gemma-2-9B).

## Provenance

Fetch script fetch-li-08579.py (GREEN); li-08579-html.html (600,812 B,
version-stamped); li-08579-clean.txt (100,968 chars via
strip-html-text.py); verify-li-08579-claims.py (29/29 GREEN); PDF
2511.08579-v3.pdf (2,402,833 B, PDF 1.7, 23pp; raw stamps: 4 any-version
/ 3 with-version). Abs page abs-2511.08579.html (title exact, citation
authors parsed). Fence: Transluce + MIT CSAIL; author overlap with Guo
2606.32038 = {Guo, Belinda Li, Andreas} (verified from both abs pages'
citation_author meta tags) — count one cluster.
