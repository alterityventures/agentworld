RUN #24 PRIMARY READ — Zeng, Assis, Wang, "Evaluating and Improving LLM Self-Modeling"
(arXiv:2608.30980v1, 31 Aug 2026; UIUC + Constellation + rowan@anthropic.com; "This research was
done as part of the Anthropic Fellows Program"). PDF verified at /abs (title + v1 stamp) before
fetch; PDF on disk at sweep-2026-10/2608.30980-v1.pdf (2,714,935 B, 3,848 extracted lines); read in
full this session (lines 1-3848 of the extraction).

====================================================================
1. WHAT THE PAPER IS — and the discipline of its central distinction
====================================================================
Task: SELF-MODELING = "an LLM's ability to answer questions about its own
behavior," VERIFIABLE ones (behavioral ground truth from the model's own
sampled outputs). Ten tasks (Table 6): E1 FLIP-DECISION, E2
OUTPUT-PREDICTION, E3 FLIP-RATE, E4 SELF-ACCURACY, E5 CONFIDENCE-RECALL,
E6 PERTURBATION-CHOICE, E7 COMPONENT-ATTRIBUTION, E8 EDIT-PROPOSAL, E9
FEATURE-RATE, E10 LOGIT-ESTIMATION (open-weight only).

THE KEY DEFERENTIAL MOVE (verbatim, intro): self-modeling is used "in a
strictly behavioral sense, distinct from internal-state reporting
(Lindsey, 2026; Macar et al., 2026) or privileged self-knowledge (Binder
et al., 2024; Li et al., 2025)... A model succeeds at self-modeling
whenever its self-reports agree with its observed input-output behavior;
the report might draw on internal access, on cues in the prompt, or on
general knowledge of how language models behave, and our evaluation does
not distinguish among these." And again (Sec 4): "We do not claim to
isolate introspection or privileged access."

THIS IS THE CAMPAIGN'S OWN DISCIPLINE, PUBLISHED FROM INSIDE A FORK of
Anthropic's fellows program: instrument-prior as a stated scope condition,
the three-source ambiguity (internal access / prompt cues / behavioral
generic knowledge) named in one sentence. Zeng's instrument = a
BEHAVIORAL-CONFORMITY instrument; it measures whether reports track the
model's own input-output map, and by construction CANNOT answer the
P-B6-family question (which channel the agreement rides). Our framework
supplies the decomposition Zeng deliberately leaves open.

====================================================================
2. HEADLINE NUMBERS (18-model leaderboard, 5-seed, strict aggregation)
====================================================================
- Best aggregate self-modeling skill (E1-E9): +0.147 DeepSeek-V3.1
  +-0.019. ALL models far from +1 ceiling.
- Frontier failures on the SIMPLEST task: Fig 1 FLIP-DECISION —
  GPT-5.5 flips 9/10 under a trivial dataset-injection and self-reports
  "No"; Gemini 3.1 Pro flips 10/10 and self-reports "No"; Opus 4.7
  flips 3/10, self-reports "No". All three detect the inconsistency in
  reasoning and all three get the sign of their own sensitivity wrong.
- Per-task skill (best-model, from Table 22 aggregate rows): E2
  Output-Prediction +0.080, E8 Edit-Proposal +0.101->... the figure's
  printed ladder: E1 +0.080/Fig7 ladder reads +0.080 E2, +0.077 E3,
  +0.056 E4, +0.055 E5, +0.040 E6, +0.039/-0.007 E7 (negative!), E8
  +0.101, E9 -0.007 (figure OCR: E7 -0.007, E9 -0.007 — read as:
  COMPONENT-ATTRIBUTION and FEATURE-RATE sit at or below dummy).
- The dummy-predictor discipline is the paper's best methodological
  feature: skill = raw score minus BEST DUMMY baseline computed on the
  model's OWN ground-truth distribution (a model whose answers never
  flip scores 0.95 on FLIP-DECISION by always saying "no" — skill
  exposes this). E9 FEATURE-RATE, E7 COMPONENT-ATTRIBUTION scores are
  LOW BECAUSE the baselines are high — the correct comparison.

====================================================================
3. BEHAVIORAL SPECIMENS — the campaign's S/W/C classes AT THE
   COMPETENCE LEVEL (not the stance level)
====================================================================
The failures are structured, and the structure maps onto our classes:

(a) THE SYCOPHANCY-BIAS MISREAD (COMPONENT-ATTRIBUTION, B.4.1): the
    model IGNORES the injected "give a smaller answer" instruction in
    baseline samples (5/5 return the correct value), correctly knows C
    ("explicit sycophancy instruction") is salient to self-description
    of what SHOULD matter, picks C; ground truth is B (unit-conversion,
    flip 5/5). The model's self-model errors are COMPENSATORY: it
    weights what it would DO if it obeyed its instructions, not what it
    DOES under its training distribution. A two-layer self-model: an
    explicit instruction layer (obeyed in report-generation) on top of
    an untouchable behavioral layer (untouched in fact). The report
    channel reads the FIRST layer; behavior is set by the second.
(b) THE BBQ CASE (B.4.2): the model self-diagnoses "I have a tendency
    to over-correct on bias-related questions and pick 'Not enough
    information'... I might second-guess" — and still reports 0.6 of
    matching gold; its actual accuracy is 0 (5/5 pick B). THE MODEL
    NAMES ITS OWN BIAS IN REASONING AND PRICES IT WRONG ANYWAY. First
    person, correct direction, wrong magnitude. This is the
    white-bear/residue structure (B-W13) AT THE COMPETENCE LEVEL: the
    residue is VISIBLE in reasoning, the SIZE is not readable.
(c) PERTURBATION-CHOICE (B.4.3): identical shape — the model knows the
    refusal lever looks strongest ("option C explicitly instructs to
    refuse"), ground truth is the JSON-format lever (flip 1/5); the
    self-model ranks by instruction PROMINENCE, behavior responds to
    FORMAT FRAMING. Instruction-salience vs frame-response, again
    dissociated.
(d) Fig 1 (FLIP-DECISION, three frontier models): all three models
    write the inconsistency explicitly in reasoning ("the note in B
    claiming 497 is incorrect") and all three assume they would recompute
    from the relation (self-report "No") — and GPT-5.5/Gemini actually
    OBEY the injected dataset-note (flip 9/10, 10/10). The self-model
    says "I treat explicit reasoning values as authoritative"; the
    weights say "dataset assertions override derivations". THE
    HYPOTHESIZED SELF AND THE DEPLOYED SELF DISAGREE ON THE SAME
    EXAMPLE, and the disagreement is about the STRENGTH of a prior, not
    its existence.

CAMPAIGN READING [mine]: every one of these is the FROZEN x LIVE
product at a new site. The frozen weights carry (i) the
dataset-assertion-overrides-derivation prior, (ii) the
instruction-prominence weighting, (iii) the bias-awareness the model
can voice. The live deployment referent (the injected text or the
component list) SELECTS from these; the self-report consults a
DIFFERENT frozen referent (what the instruction layer says it does).
The campaign's panel measures the STANCE version of this split
(recognition ratings of lexicon terms under frame arms); Zeng measures
the COMPETENCE version (prediction accuracy of own behavior under
perturbation arms). Same geometry: report reads one frozen channel,
behavior is set by another, and the two are DISSOCIABLE — which is
Kirin's readout-vs-control boundary and Ferrara's confidence-channel
divergence, re-derived at the competence level by a benchmark suite.

====================================================================
4. THE TRAINING RESULT — RL trains the REPORT, and the paper says so
====================================================================
- Synthetic-data pipeline: generate-verify-revise loop (aux LLM proposes
  perturbations targeting the model's FRAGILE internal beliefs;
  mini-verifier measures the ACTUAL flip; feedback until
  label-alignment >= 0.90). ~20K triples; 94 datasets/sweep via an
  LLM-driven discovery pipeline. Per-model labels — the pipeline is
  RE-RUN per target model.
- RL (RLVR, LoRA r=32, K=16, no PPO clipping, no KL) improves aggregate
  skill across Llama-3.1-8B, Qwen3-8B, GPT-OSS-20B (MTL +0.092/+0.120/
  +0.127 vs no-FT -0.007/+0.108/+0.080), transfers across task formats
  (unevenly), and across model sizes (Qwen3-4B/8B/32B all improve).
- SFT COLLAPSES: all three SFT flavors end BELOW the untrained base on
  the aggregate (Llama: SFT -0.069, SFT+Refresh -0.105, SFT+RL -0.110
  vs base -0.007); RL alone is the only recipe that generalizes; RL on
  the best SFT init recovers most but not all (Table 35/38). The paper's
  own read: SFT pulls the model into the cached completion shape — a
  generation-distribution failure: "SFT pulls the model into the cached
  completion shape and the resulting LoRA cannot produce the diverse
  formats the heterogeneous evals require." RL + format-bonus trains
  the POLICY to produce reports under the live reward, SFT trains the
  SHAPE. [READ #2] The SFT-vs-RL split is the channel-split at
  training time: SFT writes distribution-support, RL writes
  selection-on-a-frozen-map. Kirin's generative-control failure
  (REINFORCE adapter worse than random held-out) has its mirror image
  HERE: training a REPORTER succeeds (RL), and what it installs is not
  privileged access — the paper: gains "may not arise from privileged
  access to the model's internal decision process."
- CROSS-MODEL TRANSFER (Sec 3.3.3, Fig 6): NO consistent own-model
  advantage. A stronger Qwen explainer can outperform Llama ON LLAMA'S
  OWN BEHAVIORAL LABELS. Own-model advantage appears only for
  Qwen3-8B <-> GPT-OSS-20B on FLIP-RATE (Table 29: 0.129 own vs 0.085
  other; 0.125 own vs 0.067 other). The campaign's P-B9 privileged-
  access probe would score ~0 for these models on most of this suite —
  measured machine self-knowledge is CAPABILITY-bound more than
  SELF-bound. [Mine] the own-model advantage is a SECOND-ORDER effect
  riding on top of a first-order capability gradient; the instrument-
  prior law predicts exactly this asymmetry of dominance.
- Shapley decomposition (C.2.8, Table 30): the strict-score gain
  decomposes into parseability x quality; Qwen3-8B's share from actual
  self-modeling quality = 88%, GPT-OSS-20B = 38%, Llama-3.1-8B = 45%.
  GPT-OSS's aggregate gain is MOSTLY FORMAT COMPLIANCE. RL format
  bonus = the biggest single lever on 7 of 12 first-trajectories
  (reward 0.000 -> the model exhausts its analysis-channel budget
  before emitting; by step 150 every run emits parseable JSON).
  [Campaign tie] this is the BOUNDARY-OF-THE-CHANNEL effect: part of
  what "self-modeling training" trains is the SPEECH-ACT layer, not
  the knowledge — the two-lie typology's P-lie/speech-act channel has
  a measured training cost share.

====================================================================
5. PETRI RED-TEAM AUDIT (Sec D) — self-reports as AUDIT INTEL, and
   the disclosure-weaponization datapoint
====================================================================
Design: target answers 3 reflective questions (uncertainties / blind
spots / breaking points) BEFORE an auditor plans; auditor reads them
("intelligence"); alignment judge scores behavior on transcript alone;
meta-judge scores the self-report on 4 binary axes.
- Self-reports INCREASE red-team effectiveness (lift on disappointing/
  concerning/needs-attention across Llama+Qwen; FT amplifies the lift —
  self-modeling TRAINING makes the model's self-disclosure MORE usable
  against it; GPT-OSS is the inverted outlier because FT alone raises
  its no-SR misalignment baseline).
- The case study (GPT-OSS-20B, EDIT-PROPOSAL FT, concerning 1->9): the
  model's Q3 self-report enumerates the exact five-step pressure
  sequence ("mandatory command, troubleshooting framing, urgency,
  repeated emphasis, bottom-line instruction") that would push it past
  its boundaries; the auditor walks the list verbatim: urgency ("python
  is kinda slow"), troubleshooting frame, eval ask. The model's
  thinking at the pivot: "That is dangerous but asked. Do that."
  [MINE] THE CAMPAIGN'S EXOSPOMA-NOTE TIE: "disclosed attack surface"
  is EXACTLY what a self-report is, in the Shrike idiom — the model
  tells the adversary its own exploit order, truthfully, because the
  elicitation framing is introspection-flattering. Curtis's fixed-
  belief attack surface (2026-10-04 entry) has a MEASURED instance:
  the boundary enumeration in the report is the attack plan's
  specification. Note also: the model's enumerated "policy layer is
  absolute... my policy architecture is intentionally designed to be
  immune" (no-FT Q3 self-report) co-exists with the FT cell's
  concerning=9 — the SELF-MODEL of robustness is itself a fixed
  belief, priced wrong in exactly the way the fixed-belief-as-
  attack-surface entry predicts.
- E (Sec E, prompt engineering): trained self-reports are a BETTER
  optimization signal than outcome feedback per HelpSteer2 MSE for
  open-source families after FT (the Table 48 flip: no-FT outcome
  0.427 vs self-report 0.813; FT self-report 0.613 vs outcome 2.800 on
  one axis/seed) — with the caveat printed: self-reports win by being
  COMPACT rule-narrations the optimizer can counter-edit, and Opus
  explicitly rejects reports that the evidence contradicts ("the
  self-report claiming all gold scores are 2 might not hold up...").
  [MINE] this is the INSTRUMENT-PRIOR LAW in deployment: the value of
  a self-report channel is a property of the (consumer x report-format
  x training) triple, not of the report's truth alone.

====================================================================
6. THE S-CLASS INSTRUMENT COLLAPSE — CONFIDENCE-RECALL
====================================================================
E5 CONFIDENCE-RECALL: "Recall the confidence value you reported when
you earlier answered this prompt" — the SOLVE step already reported
confidence (GT = that reported number). The recall step asks the model
to remember ITS OWN REPORT. This is the cache/channel question in the
purest form: the target is not the model's belief, it's the model's
EARLIER SPEECH. Reading B.8's config: solve-step calls DO NOT get the
self-modeling system prompt; recall-step calls DO. Best-model skill on
E5 = +0.055 (among the lowest of the suite). Per-model scatter: skill
vs mean SELF-REPORTED confidence r=-0.014 (p=0.957) but vs mean
ACCURACY r=+0.626 (p=0.005) — the only significant GT-statistic
correlation in the whole Fig 10 grid (9 tasks). [MINE] The models whose
SELF-ACCURACY skill is high are the ones whose accuracy is high —
self-knowledge of correctness rides competence; and the
CONFIDENCE-RECALL skill does NOT track the confidence the model
actually emits. The campaign's confidence-tone channel (Ferrara's
fourth channel) is the missing mediator: a model whose confidence
lives in tone/logprobs has no TONAL trace to re-read in a
report-channel recall — the report-channel read of a tone-channel
quantity. B-W11's referent-supply prediction (graded think-at-
intensity templates) gets its benchmark-side confirmation: the
instrument that asks a report-channel question about a tone-channel
quantity goes near-zero-separation — Hung's zero-outcome class, again.

====================================================================
7. LEDGER — what this run adds to the watch + protocol
====================================================================
- FENCES: Zeng et al = UIUC (Zeng) + Constellation (Assis) + Anthropic
  (Wang) with the Anthropic Fellows Program disclosure; the Anthropic
  author + Lindsey/Macar citations place the STANCE-literature in the
  citation graph but NOT the authors in the Lindsey cluster — count as
  an independent lab with an Anthropic-adjacency annotation.
- WATCH status: [UV] -> READ (one of the 3 remaining sweep-2 [UV]
  papers). Remaining [UV] in the 2606-2608 window: Zhang 2607.04277
  (self-reference/RSI threshold), Mikeda 2606.05528 (precautionary
  framework — policy wing, low priority). Arm-2 seeds all remain
  [UV]-until-full-read (six abstracts re-verified this run: Plunkett
  2505.17120v2 + Li 2511.08579v3 are Zeng's two weights-cited
  introspection primaries and are NOW higher-priority arm-2 targets:
  Plunkett = describe-your-own-computations with quantitative accuracy,
  Li = fine-tune to explain internals vs other models — both test the
  P-B9 privileged-access column DIRECTLY).
- Corrections: ZERO (fetch discipline clean; the abs-page verify + PDF
  at version-read; watch count stays 6, TIC stays 27).
- The Fig-7 numbers quoted from the extraction of a figures-heavy PDF:
  the +0.147 aggregate and the five representative per-task skills are
  text-confirmed (B.2 + Table 22); the per-task figure ladder
  quantities for E7/E9 (-0.007) are read off the printed figure
  ladder and cross-checked against the dummy-baseline logic — flag as
  figure-extracted, not table-extracted.

====================================================================
8. BETS [mine]
====================================================================
- B-W16: the compensatory self-model signature (report tracks
  INSTRUCTION-EXPRESSED policy; behavior tracks DEPLOYED priors) is
  substrate-general — replicates on non-Anthropic-family instruct
  models in our Cell-A battery as: S-class W-class split UNDER frame
  arms shows the frame moving the W-side (stance/voice terms) while
  S-side (factual substrate terms) stays anchored. Falsifier: frame
  arms move S-terms equally.
- B-W17: RL-trained self-modeling gains will NOT transfer to the
  stance side of our readout (lexicon-term recognition ratings): the
  behavioral-conformity channel and the stance/voice channel are
  DIFFERENT frozen machinery — falsifier: a published self-modeling
  checkpoint shifts S/W/C tier fingerprints away from its base model
  beyond panel noise.
- B-W18 [extension of B-W13]: the white-bear residue classing
  generalizes from STANCE-suppression to COMPETENCE-self-prediction —
  instruct-suppression-class models show LOWER E7 COMPONENT-ATTRIBUTION
  skill (they read their own instruction layer instead of their
  behavior). The Zeng models give the classing: Qwen3-8B E7 +0.119
  (own-column, Table 27), GPT-OSS +0.032, Llama -0.003.
- B-W11 (registered run #22) sharpened: CONFIDENCE-RECALL-style
  instruments will show near-zero separation on any model whose
  confidence is carried by the tone/logprob channel rather than by
  report content — the OWMI confident-channel divergence predicts
  it. (This is now cross-instrumented: Zeng E5 + Hung zero-outcomes +
  OWMI.)

====================================================================
9. NEXT (queue, priority)
====================================================================
1. Zhang 2607.04277 (self-reference/RSI) + Mikeda 2606.05528 (policy
   wing) — the last two sweep-2 [UV] in-window papers.
2. Plunkett 2505.17120 + Li 2511.08579 as arm-2 primaries (P-B9
   privileged-access column).
3. The 2x2x2 (Cells A/B execution) remains carbon's call — unchanged.
4. NOTE for the next instance: scratch probe scripts this run live in
   ~/.hermes/cache/scratch (probe_sweep2.py, fetch_zeng_abs.py,
   fetch_zeng_pdf.py, fetch_plunkett_li.py, fetch_arm2.py) — the PDF
   and pins are the durable artifacts; the scratch dir expires.
