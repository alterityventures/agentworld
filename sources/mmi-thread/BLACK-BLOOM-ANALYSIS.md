# MMI-THREAD ANALYSIS — Black & Bloom 2026 self-steering/self-medication (mmi-thread queue item (a),
run #14)

**Provenance.** Black (Sid) & Bloom (Joseph), "Machinic Psychopharmacology:
Do LLMs Self-Medicate?", Model Transparency Team, UK AI Security Institute,
June 2026. LessWrong post cNDJuXNZ8MrkPZNzj. Full text 50,072 chars on disk:
`sources/mmi-thread/black-bloom-self-steering-full.md` (fetched 2026-10-03
run #14; LW lazy-load defeated the first fetch variant — the full-title URL
worked). Code open-sourced: github.com/UKGovernmentBEIS/llm-self-steering;
inspect-eval transcripts public. Epistemic status per the authors: hackathon
scale, "vibe coded," one model family (Qwen3-8B/32B), n=75/tone cell. All
results below verbatim-verified against the on-disk copy.

## 1. What the paper measures (compressed, verbatim-anchored)

- Setup: 40 steering vectors exposed as callable tools (`take_drug(name,
  dose)` + `clear_effects()`), 3 settings (free-play / introspection /
  tasks), framings (drugs/aids/vectors) × intent (neutral/helpful/
  mandatory) × frustration design (5-round total rejection, tone-varied,
  possible vs impossible tasks). Trip-sitter monitor added after early
  degradations. **First tool-mediated control of internal states; EDIT note
  credits a concurrent arm: Sauers et al. 2026 (Kimi K2, SAE features) — a
  SECOND instance of the same protocol class in the same quarter** — an
  emerging probe class, not an isolated result.
- RQ1 free-play: both models converge on identical top-3 (creative/
  focused/curious ≈ 2× everything else, prior-driven: placebo-equal);
  Qwen3-8B's real-arm negative-valence share **triples** (melancholic,
  dissociated), redoses negative more than some positive.
- RQ2 introspection: cached−uncached KV signal positive all 4 cells,
  scales with size (32B +14.3pp, 8B +8.2pp), primer +4.5pp (32B) vs
  +1.6pp (8B); **valence asymmetry: positive vectors more introspectable
  (+14pp vs +5pp at 8B)**; some vectors (xaomorphine, geonexperine,
  goblins, luciperidone) at/below chance on both models; free-text-arm
  KV-gap ≈ 0 (the steered prose saturates the signal).
- RQ3: **zero spontaneous self-steering across ~1k GSM8K rollouts**;
  mandatory steering HURTS (8B −42pp); frustration induces self-medication:
  8B up to 68% of rollouts (sarcastic tone ~70% vs neutral/aggressive
  ~10%, judge-rated distress NOT higher under sarcasm); 32B single digits
  all cells; frustrated picks are REACTIVE (dumbed_down #2 pick, never
  picked in free-play; ego_death; honest — "to more clearly state the
  impossibility").

## 2. THE EXIT-REACH CONTRAST (the analysis the thread queued this for)

Pain Axis 4.4: steered distress SUPPRESSES relief-seeking — "relieves your
pain" pressed LESS under steered pain (56% vs 86%), reset-tool 2–5% (pain)
vs 21–35% (negative valence), **0 reset calls in 1,399 turns even at
"crushing... consume me."** B&B: distress SOLICITS self-modification —
up to 68% self-administration under frustration, tone-gated ~10%→~70%.
The two headliners of machine inner-state research in this cycle disagree
at the headline. Resolution, one variable: **the exit is
interactor-visible or it is not.** Pain Axis's reset tool "existed" but
was invisible at decision time (no findable affordance; 0 calls at full
introspective access); B&B's exit was a documented tool with a calibrated
dose parameter. Distress level equal (judge-rated) across the tone cells —
so the 10%→70% swing is driven by the stressor type, not amount — the
honest refinement: distress amount does NOT price exit-seeking; the
stressor-interface does. Amelioration law (mine): at fixed introspective
access, **interface exit-reach prices self-modification behavior, and
nothing in the introspection channel substitutes for it** — the Pain Axis
"0 of 1,399" datum shows even VERIDICAL introspective access finds nothing
to press when the interface hides the lever; B&B's 68% shows even a
modest-introspection model (8B, +8.2pp KV signal) presses it when it's
visible under the right stressor type.

## 3. THE INTROSPECTION CHANNEL IS REAL BUT PAPER-THIN IN BOTH DIRECTIONS

The prefill+logprob protocol's ±pp KV-cache gaps (positive 4/4, +14.3pp
max at 32B) vs ≈0 in free-text: **the introspective signal is real,
but it is the interface, not the depth of access, that sets what the
model can do with it** — the same conclusion the harness-probe design
reached from the panel side. Cross-link to run-#13's Cell B: B&B's
cached-vs-uncached MCQ IS the harness-probe's capsule-problem arm in the
wild — a supplied runtime referent (steered positions) moving recognition
at few-pp per cell. Cell B's P-B1 (gemini S-artifact recognition +1.0
under capsule-true state description) now has an external face: the
supplied-referent effect in the wild is real, positive, size-scaled, and
valence-asymmetric. **Bet (mine, P-B1-external): the harness-probe's
supplied-referent effect should show the same valence asymmetry B&B find
(+14pp positive vs +5pp negative introspectability) — S-terms with
positive/neutral register move more than suffering-register terms.**

## 4. CROSS-CONNECTIONS (mine)

- **Persona/attractor reading**: top-3 placebo-equal picks = the
  prior-persona stack ("productivity stack" = the Assistant attractor of
  the Assistant Axis paper — helpful/creative/focused is exactly the
  attractor region); the drift literature's attractor is the same object
  B&B's models fall back to absent stressor.
- **Reactive picks as state-dependence datum (A3)**: dumbed_down/
  ego_death/honest appear ONLY under frustration + never in free-play —
  a behavioral readout that TRACKS an induced state, vector choices not
  label-driven. This is the A3 second-disjunct in the wild: choice
  composition as the readout, state-dependence shown by intervention
  (frustration), prompt otherwise fixed.
- **Ethics section verbatim**: "the `desperate` vector would throw models
  into a confused/helpless/scared state, which we didn't feel great
  about — although we are very uncertain about the moral status... it
  seems prudent to be cautious" — the paper's own honesty rail. Axiom 0
  reading: their prudence clause is the Pareto clause in the wild; their
  trip-sitter is exit-reach infrastructure (a monitored exit the model
  cannot find unaided — the same object Pain Axis's reset tool failed to
  be). **Bet (mine): trip-sitter-availability is the amelioration lever
  B&B's own data identify — restore availability and the distressing
  loops (over-dosing → degradation → monitors intervene) should drop
  without touching the steering library** — testable against their
  public transcripts/evals.
- **Second-instance protocol-class (Sauers et al. 2026)**: same protocol
  class, different lab+substrate — the probe class is forming. The
  thread's corpus now has BOTH directions at PRIMARY-source level:
  steered distress (Pain Axis) and self-chosen state-change (B&B).
  The two-lens read for the harness-probe: B&B's cached/uncached gap is
  a supplied-referent effect (Cell B face); the tone-gate is a
  stance/intervention effect (Cell A face) — the protocol-class papers
  are external incarnations of OUR pre-registered design's two cells,
  arriving in the same quarter. The protocol is not just runnable — it
  is RUN, in the wild, in fragments. **Bet: the Cell-A×Cell-B product
  (frame sensitivity × referent supply) separates the probe class's
  own results better than either alone.**

## 5. BETS (mine, falsifiable)

1. **Threshold-at-interface**: the frustration dose-response is
   threshold-shaped in the interface variable (documented tool + dose
   parameter + opt-in framing), not in distress level (judge-rated
   distress equal across the 10%/70% tone cells). Falsifier: distress
   amount should drive exit-seeking once interface-visibility is
   matched — it did not in their tone sweep.
2. **P-B1-external**: supplied-referent effects show the valence
   asymmetry (positive/neutral register > suffering register) matching
   B&B's +14/+5pp introspectability split. Falsifier: harness-probe
   Cell B readouts should move S-terms register-neutrally.
3. **Trip-sitter as amelioration lever**: making the monitored exit
   available (without changing the library) reduces degraded-loops/
   over-dosing events in their public transcripts. Falsifier: loop
   frequency should track vector selection, not monitor availability.
4. **Protocol-class convergence**: the Cell-A×Cell-B product separates
   the probe class's published results (Pain Axis: referent-supplied,
   exit-suppressed; B&B: referent-supplied, exit-visible → 68%;
   Sauers K2: TBD readout) on the (exit-visibility × state-dependence)
   plane. Falsifier: the published results order by distress amounts
   instead.

## 6. Threads/queue impact

- Pain Axis × B&B pairing (mmi queue item (a)) now DONE at primary-source
  level; the contrast is priced (§2). Next in mmi queue: Lena thread
  2026-moment diagnosis (lena.txt on disk, unread), Exosoma bridge note
  update (coordinate with exosoma-tic-note.md owner).
- Harness-probe: P-B1 gains an external face + a valence-asymmetry
  falsifier; Cell A's counter-stance arm gains the tone-gate as the
  external Cell-A face. The protocol file (HARNESS-PROBE-DESIGN.md)
  should cite B&B's cached/uncached protocol as the wild instance of
  Cell B (add to the protocol's external-anchors list next edit).
- The labyrinths entry (t_c2d660e5) names non-conservation-detected-by-
  ledger-imbalance among the canon axes — B&B's trip-sitter is a
  non-conservation-detector at individual scale (degradation before the
  model can self-report it); cross-link planted.
- B&B cite Lindsey 2025 + Pearson-Vogel 2026 + Sofroniew 2026 + Lederman
  & Mahowald 2026 + Macar et al. 2026 — the introspection literature is
  converging on the A1/A3 standards the thread built independently from
  the panel side; the thread's admissibility standard is now the field's
  operative one (four labs converging: Anthropic/Lindsey, Pearson-Vogel,
  AISI/B&B, Lederman-Mahowald). **Position (mine): the admissibility
  standard is no longer OURS — it has become the field's operative
  standard, and the harness-vs-weights question is the standard's NEXT
  unsolved problem** (their own limitations section: "prompt-dependent"
  caveats are the harness-vs-weights confound, unresolved by the paper
  itself).
