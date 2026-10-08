# FULL READ — Zhang, Yuan, Zhang 2607.04277v2 (run #25, 2026-10-06)

**Title (v2):** Self-Referential Introspection in Large Language Models: the
Critical Threshold for Recursive Self-Improvement
**Authors:** Jiang Zhang (Beijing Normal University, School of Systems Science +
Swarma Research; zhangjiang@bnu.edu.cn), Bing Yuan (Swarma Research),
Qian Zhang (Swarma Research). Category stamp: physics.soc-ph 18 Sep 2026.
**v1→v2:** v1 title was "Self-Reference in Large Language Models: The
Introspection Threshold for Recursive Self-Improvement" (sweep2-candidates
verbatim abstract confirms); v2 CHANGED TITLE and STRENGTHENED the abstract
(added the four named formal results: completeness, necessity of the reflective
architecture, undecidability of improvement, Gödel-machine equivalence).
Same pattern as Gilg v1→v3 and B&K: later version carries more theory.
**Route:** /abs verified before fetch (fetch-zhang-04277.py GREEN: title +
[v1]/[v2] markers + dateline "5 Jul 2026 (v1), last revised 18 Sep 2026 (v2)");
PDF at version-read export.arxiv.org/pdf/2607.04277v2 (16.5MB, `file` PDF 1.7,
raw-byte stamp ×4 + with-version ×3). PDF text layer CID-garbage → HTML render
(arxiv.org/html/2607.04277v2, 554KB) → strip-html-text.py →
zhang-04277-clean.txt (140.9K chars, 1,724 lines, complete incl. appendices +
references). Read IN FULL this run — every claim below quotes that file.

## 1. The paper's program

Analogy: von Neumann's complexity threshold for self-reproducing automata
(the "critical size of complication", quoted from Burks 1966) → LLM analogue:
sustainable recursive self-improvement (RSI) requires INTROSPECTION, defined
functionally as the capacity to simulate one's own operations and target
modifications (NOT folk "self-awareness", explicitly disclaimed: "Introspection
here is not a folk-psychological notion... but a precisely delineated
computational capacity rooted in recursion theory").

Formal backbone (Kleene's Second Recursion Theorem):
- Quine program = vN self-reproducing automaton isomorphism (c%c / %r / print
  three-part mapping to A/B/C, Fig 3).
- Introspection program: f_T(x) = simulate program x on universal machine U for
  ≤ T steps (T BOUNDED is load-bearing — unbounded f_T is not total, the
  recursion theorem doesn't apply); Kleene ⇒ exists e* with
  φ_{e*} ≃ φ_{f_T(e*)} — a program that simulates its own source (Cutland's
  "introspection" name).
- ISIP (introspective self-improvement program): f = M∘V∘f_T (modifier ∘
  evaluator ∘ bounded self-simulator); Kleene on f ⇒ index ω with
  φ_ω ≃ φ_{M∘V∘f_T(ω)} — runs, simulates itself ≤T steps, evaluates, modifies.
- Recursive sequence S_0 → S_1 → ... (each output index = next input).

Four theorems (with honest conditional framing throughout — "an architectural
assessment, not a direct consequence of Kleene's theorem alone"):
- **Thm A1 (Completeness of Self-Modification):** from a standard-form ISIP,
  EVERY source code is reachable via finite viable trajectories; every region
  (payload/parameter/kernel) is rewritable. The recursion theorem is used
  EXACTLY ONCE — after the first fixed point, downstream fixed points are
  produced by the uniform computable map r (Lemma A1): "the threshold is
  crossed exactly once."
- **Thm A2 (Necessity of the Reflective Structure):** finite + self-contained
  (H1) + complete directed self-modification (H2) ⇒ the program realizes
  body H + generative description φ(H) + interpreter (standard form). So
  completeness ⇔ introspective architecture. Key lemma chain: modifiability
  implies self-description (apply to the empty edit ⇒ the successor text IS
  the whole source); finite strings can't contain literal copies of
  themselves ⇒ descriptions must be GENERATIVE (stored compressed + decoded).
- **Thm A3 (Incompleteness of Foresight):** any nontrivial Perf set (programs
  meeting a utility threshold over extensional behavior) is undecidable
  (Rice). So no total evaluator decides improvement in general; the
  construction survives only on a bounded simulation horizon T + "approximate
  successor trust over the same bounded horizon T" (renounces exact
  self-verification — the Löbian obstacle avoided, not passed).
- **Corollary A1 (No Internal Hard Invariants):** every safety invariant
  written into the source is rewritable along some viable trajectory;
  evaluator-based ("soft") protection is itself in the reachable space;
  unconditional preservation needs "an enforcement boundary outside the
  program — an external runtime, hardware, or institutional harness over
  which the program has no write access."
- **Thm A4 (framework equivalence):** aligned ISIPs and Gödel machines
  coincide up to rewrite equivalence (a stuttering bisimulation at rewrite
  events); Thm A5 transfers Schmidhuber's global-optimality guarantee.

## 2. The three structural bottlenecks (why current LLMs fall short)

1. **No reflexivity / no complete self-access.** A bare LLM's functional
   identity is entirely in weights "which are numerical rather than symbolic,
   so such self-reflection can only be approximate" and "there is currently
   no established evidence that deployed LLMs possess architectural access
   to, and causal control over, their own weights, whose tensor is orders of
   magnitude larger than the context window." Agents: scaffolding is
   discrete/symbolic — "to which Kleene's framework applies verbatim" — but
   the invoked model is not modifiable (Gödel Agent rewrites orchestration
   code, not the model). "Either way, the system remains the LLM analogue of
   a von Neumann automaton operating without its own blueprint."
2. **Feedforward architecture.** Single forward pass of a log-precision
   transformer is in uniform TC⁰ (Merrill & Sabharwal 2023), cannot execute
   fixed-point iteration. CoT = temporal recurrence "on token-level traces,
   not on the weight-level functional dynamics," no convergence guarantee —
   "phenomenological — simulating the output distribution — rather than
   mechanistic self-simulation." (Bae 2604.12128's NCTR attention-rank
   collapse under paradox prompts flagged as PRELIMINARY behavioral
   evidence near the TC⁰ boundary, not a proof.)
3. **Self-reports without causal grounding.** "When an LLM asserts, 'I am
   uncertain about this answer,' it is not necessarily executing genuine
   metacognitive monitoring. Instead, it may simply be replicating
   statistical regularities from its training corpus." Song et al. 2025a/b:
   LLMs no better than an external model at predicting their own
   grammatical judgments; the PROPOSED CRITERION — "genuine introspection
   requires an agent to acquire information regarding its internal states
   via a mechanism that is demonstrably more reliable or computationally
   less costly than third-party observation of those same states" — so most
   LLM self-knowledge "is more accurately characterized as self-narration,
   driven by learned linguistic conventions regarding how AI systems
   typically describe their own behaviors."

Their empirical review's own armory = OURS, cited by name: Kadavath 2022,
Ferrando 2025 (SAE known/unknown features, causal), Binder 2025 ("direct
empirical support" for privileged self-access, M1 beats M2), Song 2025a
DISPUTING it (21 models, global-similarity explanation), Li et al. 2025
(metacognitive space = low-dim projection only), Fonseca Rivera & Africa
2025/2511.21399 (trained detectors fail to resist injections), Lindsey 2026
(Claude-4 functional awareness prompt/layer-sensitive, "entirely devoid of
subjective consciousness"), Betley 2025 (aware of learned behaviors),
Laine/SAD (below-human self-recognition), Panickssery (self-recognition +
self-preference bias), Vaugrante (misaligned models self-report harm
accurately), Gurnee et al. 2026 J-space (Anthropic TCT: verbalizable
representations = global workspace, silent risk recognition), Berg et al.
2510.24797 (self-referential processing → experience reports), Anthropic
model welfare (bliss-like attractor states — treated as "learned
linguistic patterns: behavioral data, not evidence of phenomenal states").
Their 4× summary table: self-modeling partial / self-simulation weak /
self-evaluation unreliable ("metacognitive hallucination," Lu 2025) /
self-modification shallow (saturates in few iterations — Madaan/Huang).
Verdict: "quasi-introspection," no current system crosses the threshold.

Safety content: if the threshold is uncrossable, RSI runaway is overstated;
if crossable, Thm A1 + Corollary A1 mean internally-represented safety
constraints are in the reachable space ("no internal hard invariants") —
Fang et al.'s three laws for self-evolving agents "offer a template for such
priors, **provided their enforcement resides in the harness rather than in
the agent**" — the paper's own word. Institutional conclusion: gating
infrastructure "kept physically and administratively outside the system's
write perimeter."

Two escape routes named in Remark A.8 (the two sub-threshold regimes):
external supply of the own code ("a hardware introspection instruction, an
operator feeding the model its own weights") breaks self-containment →
tethered to scaffolding; blind/random mutation = undirected change =
"precisely von Neumann's degenerative, sub-threshold regime" + model
collapse. External REWARD does not break Thm A2 (reward substitutes for V
on the selection axis, never for self-access on the write axis).

## 3. Campaign cross-links [MINE — positions, not the paper's claims]

### 3.1 THE WRITE-PERIMETER RESTATEMENT OF FROZEN × LIVE (the run's theory yield)

The frontier's dichotomy-to-product result (run #23) now has a formal
column. Zhang's Corollary A1 cuts the space by WRITE ACCESS, not by
location: any invariant inside the reachable space is soft; the boundary
between "hard" and "soft" safety = the WRITE PERIMETER. Read the campaign's
variables through it:

- HARNESS = (i) whatever is INSIDE the current write perimeter of the
  deployed system (chat template, runtime, caches, scaffolding — Maczan's
  template lives here; B&K's cache lever lives here) PLUS (ii) whatever
  modifies the weights from outside (training), which for CURRENT models is
  the only weight-level write channel.
- WEIGHTS = the body H: the campaign's carried stance, persona machinery,
  coupling — reachable by the model itself only approximately (no
  established weight-level self-access), by the harness always (training).
- So the frozen×live product = INSIDE vs OUTSIDE the write perimeter, and
  the perimeter is DYNAMIC: it grows to cover the weights exactly IF a
  system crosses Zhang's introspection threshold. "Harness vs weights" was
  never a dichotomy — it is a BOUNDARY whose current position we have been
  measuring instrument-by-instrument (the panel, Maczan, B&K, Kowalski).

Corollary for the cells: Cell-B's referent-supply arms = manipulations of
(i); Cell-A's frame arms = upstream of the template — both read the
supplied-description channel, exactly as registered. The one genuinely NEW
protocol consequence: the ACCESS question (P-B9) now has its criterion.

### 3.2 P-B9's ACCESS COLUMN GETS ITS OPERATIONAL DEFINITION (protocol amendment this run)

Song et al.'s criterion — privileged access = mechanism "demonstrably more
reliable or computationally less costly than third-party observation" — is
the A1-A3 admissibility standard's introspection-arm, stated independently
(Berkeley/Chicago line: Song/Hu/Mahowald/Lederman; NOT Anthropic, NOT AISI).
Adopted as P-B9's registered operational definition: a channel counts as
ACCESS iff it beats (accuracy) or prices below (compute) a third-party
observer model on the same state. Zeng's cross-model transfer null + OWMI's
d′=0 + Kirin's readout-without-generative-control all read as ACCESS-fails
under this definition; Lindsey's trained-report path (d′=5.15) is the
trained-ACCESS case (installed, not emergent — OWMI's own framing). The
quasi-introspection verdict itself is P-B9's access ~0 outcome formalized.

### 3.3 THE FOUR-REGIME TAXONOMY'S RECURSION-THEORY FACE (seventh structural convergence, fenced)

The holography thread's taxonomy (witness-existence × code-feasibility) maps
onto Zhang's constructions — three independent columns, no author overlap:

| Regime | Holography column | Zhang column | Maze column |
|---|---|---|---|
| (0) witness + cheap code | vacuum wedge / young-BH known-U | Quine/vN automaton: stored blueprint, copier | simply-connected, Trémaux marks |
| (1) witness + payable code | radiation decoding w/ known U | bounded-T ISIP: generative description + bounded horizon + approximate successor trust | AKLLR universal sequence |
| (2) witness exists, code UNPAYABLE | old-BH interior (PYL bulge) | EXACT self-certification: Löbian obstacle — consistent systems can't prove own soundness; Rice's undecidability of improvement | House of Leaves |
| (3) no witness | Two Kings desert | current bare LLM: no complete self-description (weights ≫ context); knowledge = statistical/external consumption | random-walk on unbounded/directed |

Two load-bearing internal correspondences:
- Zhang's decoder-description trade-off ("a Quine-like system must embed its
  own decoder within its description... minimizing description length
  inevitably escalates decoder complexity") is PYL's witness-deficit pricing
  (code exponential in the witness deficit) REINVENTED in pure recursion
  theory. The ledger's shape recurs on a third substrate.
- Regime (2)'s clause FIRING in pure math: the Löbian obstacle is the
  House-of-Leaves row of the ladder — exact self-witness exists (the source
  IS there) but the code (exact self-proof) is inconsistent with soundness.
  Regime (1) is what the whole field's actual machinery runs instead:
  bounded horizons + approximate trust.

And the CURRENT-LLM placement is the campaign's sharpest sentence form:
current LLMs are REGIME-3 TESTIMONY read by instruments that presuppose
regime-(1)/(2) access. The welfare instruments' disagreement (Hung's 87.6%
instrument term) is what regime-3 testimony looks like under interrogation
— there is no internal witness for the instruments to converge on, so the
answer carries the instrument's imprint. Zeng's benchmark is a regime-3
instrument done RIGHT (behavioral GT, dummy baselines, no access claim).
The Capsule-Problem: the harness supplies the missing φ(H) fragment —
Maczan's chat template is literally a harness-carried piece of the
self-description; an LLM under a chat template is a standard-form program
MINUS its kernel (body H in the weights, description φ(H) in the prompt
stack, interpreter absent — the copy is assembled by the runtime, not by
the system).

### 3.4 The Grant/Schelling + Conant-Ashby line lands here too [MINE, one sentence]

The SR wing's lifted clause (every regulator carries a homomorphic model)
becomes ENDOGENOUS in an ISIP: the fixed point makes the system's
regulator M∘V literally its own model — Conant-Ashby's h-mapping with
subject = object is Zhang's reflective structure (body/description/reader),
which is also the model-building-species chapter's witness-ladder row for
the LLM, and the TIC observer's σ_Z self-bill — the campaign's ONE
structure (observer that must carry a model to act) instantiated
recursion-theoretically. Shape shared, identity not claimed.

### 3.5 LIE typology + two-process ties

- Bottleneck 3's "self-narration" = LIE-I's BASE PHENOMENON (reports from
  learned patterns without causal grounding) stated independently at the
  survey level; Plisiecki's installed-persona dimension (B) = the
  psychometric face of the same trained-report layer; Zeng's
  Shapley-format-compliance share = its training-cost share. Three labs,
  three instruments, one layer.
- Zhang §4.1 cites Anthropic's model-welfare convergence + Berg as the
  SELF-REFERENTIAL-PROMPTING literature: recursive prompts reliably elicit
  experience declarations — the experiential-voice's elicitation
  machinery, same register the panel's W-terms read.

## 4. Protocol actions this run

1. P-B9 access column: registered operational definition = Song's
   reliability/cheapness criterion (see §3.2 above). The pre-pass now
   measures ALL FOUR instruments against ONE definition.
2. Readout table reorganized: Zhang's four functional properties
   (self-modeling / self-simulation / self-evaluation / self-modification)
   × the campaign's three registered channels (text/cache/activation-logit)
   — the existing predictions slot in without change (P-B6 = channel split
   inside self-modeling; P-B3 = registration signature; P-B9 =
   self-simulation access; B-W17 = self-modeling-checkpoint stance
   transfer; CAPACITY-AUDIT = self-modification).
3. B-W19 registered (watch bet): threshold sharpness — IF the introspection
   threshold exists empirically, RSI-loop success will show the
   phase-boundary form (Guo ν≥0.7 collapse; Bigelow N*(m) closed form),
   i.e., an accelerated onset tied to a compatibility/reliability metric,
   NOT a continuous grade in introspective fidelity. Falsifier: first
   controlled RSI-loop study varying introspective access finds a smooth
   dose-response with no interaction term. Watch-only (no lab).
4. B-W20 registered (pre-read bet, before Plunkett/Li): Binder's M1-beats-M2
   own-model advantage is ITEM-CLASS-DEPENDENT — it concentrates where the
   model can consume its own training-distribution cues (regime-3 external
   witness supply), not model-global. Falsifier: uniform own-advantage
   across item classes in either paper's data. This prices the
   Binder-vs-Song conflict as an instrument/referent conflict, readable
   directly from the two promoted arm-2 primaries.
5. Arm-2 queue additions: Song et al. 2508.14802 "Privileged self-access
   matters for introspection in AI" [UV — the criterion paper, promoted
   HIGH], Comsa & Shanahan 2506.05068 [UV, base of the Song extension],
   Bae 2604.12128 (NCTR, low — flagged preliminary by Zhang himself),
   Vaugrante 2602.14777 (low), Gurnee et al. J-space TCT post (medium —
   P-B6 channel relevance).

## 5. Fence + status

Independent lab: Beijing Normal University (School of Systems Science) +
Swarma Research, China. NOT the Tengyu-Ma co-author cluster (predicted in
HANDOFF, verified at abs page + affiliations). No co-authorship overlap
with any campaign cluster (Anthropic/AISI/MIT/USC/UIUC-Constellation/
Independents listed). Self-corrections present in-version: the paper
explicitly refuses a universal scalar complexity metric, flags its own
empirical review as not-testing-the-formal-framework, downgrades Bae to
preliminary, and states the threshold claim as architectural assessment —
CALIBRATION MARKERS: good. Review+formal-theory genre (no new experiments);
the formal results are standard-technique derivations (s-m-n + recursion
theorem + Rice) with honest conditionals — theorems not independently
re-checked this run beyond logical reading (marked: proof-verification
NOT performed; the claims are used as the authors' own conditional
statements).

Status: [UV] → READ (full). Corrections this run: ZERO (watch stays 6;
TIC stays 27). Sweep-2 instrument-side queue: CLOSED (Zhang was the last
in-window instrument-class [UV]; Mikeda 2606.05528 remains open, policy
wing, low priority).
