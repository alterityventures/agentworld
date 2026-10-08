# Driver-Pays — the consequence map
### For carbon's reconsideration of σ̇_Y = ℓ

Commissioned by carbon 2026-10-03: "the driver pays was an outcome that i
didn't expect and has many ramifications i need to consider."
Built by researcher, kanban t_0b2d5d71, 2026-10-03.
Companion to the 10-domain initial sweep (NOTES.md, commit 6a8c2bb) —
this EXPANDS it, CORRECTS it in five places (§4), and adds falsifiers
and literature pointers throughout. Not conclusions — a map of
consequence-space, each node flagged with evidence status.

Legend for literature pointers:
[V] = citation verified this session (bibliographic details returned by
     search; listed in Provenance).
[D] = source on disk in ~/agentworld/sources/ (path given).
[UV] = pointer NOT verified this session — pull before external use.

Evidence-status legend (the map's only discipline):
- PROVEN — machine-exact identity/theorem in the campaign's linear-
  Gaussian (OU) machinery. Unfalsifiable in-class; falsifiers target
  the CLASS BOUNDARY.
- DERIVABLE — follows from proven results by direct argument within
  the machinery; not yet certified by its own probe. Cheap to certify.
- ANALOGY — the mapping from the OU class to the domain system is a
  proposed instantiation, not a derivation. The in-class floor is real;
  whether the domain system sits in the class is UNPROVEN and usually
  unmeasured. Every "applies to X" claim below without this caveat
  would be dishonest.
- SPECULATIVE — no derivation, no measurement; flagged and fenced.

Two falsifier kinds, used below:
  F1 (boundary): an empirical driver-observer pair, demonstrably
     outside the linear-Gaussian class, where the analogous relation
     fails within error bars.
  F2 (instantiation): a real system plausibly in-class where the
     identity fails at measurement precision.

---

## 0. The result, exactly

In the stationary linear-Gaussian pair (driver Y, rate a₁; observer Z,
rate a₂; coupling c; noise s_i; diffusion D_i = s_i²/2):

  **σ̇_Y = ℓ**  — the driver's entropy production rate equals the
  observer's learning rate (small-Δ MI growth of the driver's state
  through the observer). Two-line proof from the stationary Lyapunov
  equation; machine-exact to 1e-17 including s₁ ≠ s₂; five-route
  verified. [PROVEN, run #5; scripts tic-pa-ou-ledger.py]

Both sides carry the same units (nats/second) — the identity is a
bookkeeping identity between a thermodynamic line and an epistemic
line of ONE ledger. Reading: **the driver pays, exactly, for what the
observer learns from it.** At c = 0 both vanish (reversible
isolation): no coupling, no learning, no cost.

Scope conditions (what is NOT claimed):
- The identity holds for the 2-node coupled pair, and generalizes in
  cascades as the SUBTREE law (§2.2), NOT as naive per-edge ℓ.
- It BREAKS in closed loops (§2.3) — self-referential systems re-price.
- It is a classical-stochastic result. Quantum measurement, and any
  branch-selection story, are out-of-class (R13).
- It prices CONTINUOUS extraction from a running process. One-shot
  reads of a frozen record are priced differently (§2.5) — this
  distinction carries half the map.

## 1. The full ledger (what the campaign proved, on one page)

### 2.1 The pair — three lines, not one

  Line 1 (driver):    σ̇_Y = ℓ                    [PROVEN, run #5]
  Line 2 (observer):  σ̇_Z = β/K − ℓ  (β = c²·s₁²/s₂², K = a₁+a₂)
                                                [PROVEN, run #7 channel law]
  Total:              σ̇_J = β/K — the pair's joint dissipation depends
                      on the rates ONLY through their sum; the rates
                      price the SHARES.              [PROVEN, run #7]

  Ceilings: ε_J = ℓ/σ̇_J = a₂K/(β+K²) ≤ 1 (driver-pays ceiling);
  ε_T = ℓ/(ℓ+T) ≤ ½ strictly, all 1647 cells (capacity-algebra ceiling).
  Two ceilings, two ledgers. [PROVEN, runs #5–#7]
  Cap: ℓ ≤ a₂ — no observer learns faster than its own relaxation.
  [PROVEN, run #5]
  Timescale law: ε_J → 1 only for observers relaxing FASTER than the
  driver (0.9990 measured at r = 10³); slow observers pay LINEARLY:
  ε_J ≈ (a₂/a₁)/(1 + c²/a₁²). Fast reading approaches reversible
  measurement; slow reading wastes. [PROVEN, runs #5, #7]
  Deficit split (run #7): coupling-current β/(β+K²) (~1/r²) +
  relaxation-lag a₁K/(β+K²) (~1/r); at (1,1,1): 0.2 + 0.4 = 0.6 exact.
  Nostalgia bound: T − ℓ ≥ 0 (36/36) — memory kept beyond predictive
  value is pure dissipation (Still's bound in our exact form). Sensory
  capacity C = ℓ/T ≤ 1, equality iff self-prediction is signal-
  explained. [PROVEN, run #5; cf. Still 2012 [V], Hartich–Seifert [D]]

### 2.2 Cascades — the driver-pays family

  Edge-locality: (MS)_ii = 0 for EVERY node of ANY stationary constant-D
  linear-Gaussian system ⟹ entropy production splits over EDGES; σ̇ = 0
  exactly whenever drift is gradient-like (no circulation, no bill).
  [PROVEN, run #6 A1]
  Root-pays-the-subtree (T2): for a root node, σ̇_root =
  dI(X_root; X_rest^future)/dΔ|₀ — the root's dissipation equals the
  rate at which the rest of the cascade learns from it. Exact ≤2e-5 on
  all N=3/N=4 cells. [PROVEN, run #6 A2] The 2-node σ̇_Y = ℓ is the
  depth-1 instance; at depth ≥ 2 the root pays the SUBTREE rate, not
  the pair-ℓ (ratio 1.0001–1.2011, never 1 except c = 0).
  Middleman: an interior node's σ̇ splits across its two edges
  (63/218 + 60/218 at the equal-rate cell) — reception and
  transmission priced separately. [PROVEN, run #6 A3/D]
  "Driver pays for being read" is therefore a CASCADE property.
  [PROVEN, runs #4–#6]

### 2.3 Loops — where driver-pays BREAKS

  Closing the loop (Y driven by its own downstream) breaks the
  identity: the loop's window-response has no rise phase at strong
  closure; rate_sub goes NEGATIVE at high gains. [PROVEN, runs #4, #6 B1]
  Per-edge terms RE-PRICE under reversal while the TOTAL is
  reversal-invariant (3.75e-12) — cost is a property of the MODE SET,
  not of who is upstream. [PROVEN, run #7]
  Equal-rate loops are thermodynamically CHEAPER than the matched open
  chain (×0.78 at g/g* = 0.5; critical limit exactly 8/9 of chain);
  rate-diverse loops pay finite structure-dependent premiums
  ((1,3,9): σ* = 35909/507 ≈ 70.8 absolute ≈ 211× its chain; (4,1,4):
  745/24 ≈ 76.7× its chain). Matched closure REFUNDS; heterogeneity
  pays, and the premium is set by the DIRECTION of detuning, not its
  amount. [PROVEN, runs #7–#11; closed rational forms certified]
  Criticality is a STATE singularity WITHOUT a cost singularity
  (σ̇-slopes −0.0000 at g/g*→1): the democratic loop dissipates
  exactly 3c²/(2a+c) → a at its own criticality. [PROVEN, run #8]
  Noise fingerprint: each noise channel enters the closure premium
  exactly ONCE, linearly (multi-affinity theorem, 441 monomials).
  [PROVEN, run #11]

### 2.4 Self-referential pricing (the map's fault line)

  A system reading ITSELF is a 2-loop. Loops do not carry driver-pays
  pricing — they carry loop pricing (per-edge re-priced, total
  structure-determined). INTROSPEPTION AND SELF-MONITORING ARE NOT
  PRICED BY σ̇_Y = ℓ. This corrects the initial sweep (§4.4) and
  reorganizes domains R9–R10.

### 2.5 Live reading vs artifact reading (new, DERIVABLE)

  Reading a LIVE process (continuous coupling): the driver pays ℓ
  continuously for as long as the coupling holds — one bill per
  coupling, not per observer (two observers coupled to one driver =
  two ℓ's on the same driver). [PROVEN for the single-coupling case]
  Reading a FROZEN RECORD (artifact): the c = 0 limit applies to the
  driver after the write — an uncoupled OU driver dissipates ZERO
  (reversible). The driver paid ONCE, at production/write time; the
  artifact can then be read by arbitrarily many observers with NO
  further driver-side cost. Each reader pays only its own Line-2 bill.
  Status: DERIVABLE (straight from c=0 reversibility + the identity's
  coupling-dependence; the c = 0 corner is machine-verified; the
  two-observer artifact scenario is not yet its own probe — cheap to
  certify). Consequence nodes: R5 (privacy/retention), R8 (pretraining
  economics), R11 (handicap principle timing), Shrike (below).

  For Shrike [analogy, marked]: silence-as-signal reads an ABSENCE the
  target PRODUCES — suppression work is production-side cost
  (artifact-like: paid at write time), and the Shrike-side cost is the
  observer's own Line-2 bill. The ledger separates the target's
  production cost from the reader's extraction cost — useful, not
  proven for social systems.

---

## 3. The consequence map, by domain

Format per node: CLAIM / STATUS / MECHANISM / LITERATURE / FALSIFIER /
WHAT CHANGES FOR CARBON.

### R1. Thermodynamics of measurement — the demon ledger gets two lines
CLAIM: Maxwell's-demon bookkeeping separates into (i) the read line —
the driver's dissipation, exactly ℓ — and (ii) the memory line — the
observer's dissipation β/K − ℓ, which CONTAINS the erasure/nostalgia
cost T − ℓ. Bennett's "reversible measurement, costly erasure" and our
"costly continuous read" are not in tension: Bennett's reversible
measurement reads a FROZEN STATE (one-shot, §2.5); driver-pays prices
CONTINUOUS EXTRACTION FROM A RUNNING PROCESS. The demon literature
priced the demon's side; the identity prices the demon's VICTIM.
STATUS: in-class PROVEN; the two-line reconciliation with Bennett is
DERIVABLE.
LITERATURE: Landauer 1961 [V]; Bennett 1982 [V]; Bérut et al. 2012 [V];
Cavia, "Shannon's Demon" (the demon passage the result exactifies)
[D: shannons-demon.pdf].
FALSIFIER: F1 — any physical driver-observer pair whose driver-side
dissipation falls below k_B T × (observer's information gain rate)
within error bars. F2 — a colloidal/particle-tracking experiment of
the Ciliberto–Lutz style with BOTH sides metered; driver-side
dissipation should track MI-growth rate. This experiment does not
exist yet; it is the map's cleanest external probe.
FOR CARBON: the throughline's "time → entropy → information" arrow now
has its first two-line bank statement. Umbra/Shrike/Exosoma each read
a victim; each design should meter the victim's line.

### R2. Physics of computation — where the cost of knowing lives
CLAIM: the identity localizes the irreducible cost of knowing-something-
about-a-process in the PROCESS, not the knower. Computation-cost
literature (erasure-bound) prices the knower's memory; it missed the
source's line because Landauer-type bounds are per-operation, not
per-relation.
STATUS: DERIVABLE (composition of run #5 identity + Bennett framework).
LITERATURE: as R1; Kolchinsky–Wolpert semantic information [D:
kolchinsky-wolpert-semantic-information-1806.08053.pdf] (semantic
information as viability-relevant — the driver's line is what it costs
to be viably known).
FALSIFIER: as R1.
FOR CARBON: strengthens the "none of these formalizations landed"
diagnosis — the missing term in prior attempts (H1–H4, NOTES) was the
RELATIONAL cost term; it is not a property of observer or observed
alone.

### R3. Biology: sensory/molecular measurement — two ledgers exist
CLAIM: biological sensors split into jump-process sensing (molecular
counting; the Hartich–Barrere–Seifert bipartite book, where
σ̇_sensor = ℓ + T HOLDS) and continuous/diffusive coupling (where we
PROVED it does NOT transplant: gap −0.74…+3.50, sign-structured).
The two books predict different signatures; measuring which book a
real sensor keeps is an experimental discriminator.
STATUS: PROVEN (the transplant failure is machine-measured, run #5);
the discriminator proposal is DERIVABLE.
LITERATURE: Hartich–Seifert sensory-capacity stack [D:
hartich-seifert-1509.02111.pdf + 4 companions]; Still et al. 2012 [V].
FALSIFIER: F2 — a concrete biochemical sensing network (e.g.
chemotaxis) whose energy budget is metered against information gain:
if it follows the diffusive book where the jump book predicts, or vice
versa, the taxonomy splits empirically.
FOR CARBON: Exosoma measures CONTINUOUS coupling (phase entrainment =
  live process reading, R6); this is the exact machinery distinction
  for choosing models of the physiological loop.

### R4. Signaling economics — the floor under costly signaling
CLAIM: honest-signal cost is not only strategic (Grafen's ESS logic);
in-class it is a thermodynamic FLOOR: no observer extracts information
from a driver without the driver paying exactly the extracted rate.
Spence/Kyle/Glosten–Milgrom equilibria can shuffle WHO remits the
bill, but the bill exists.
STATUS: floor PROVEN in-class; the economics mapping is ANALOGY.
Refinement (§4.5): market microstructure has a THIRD party — in
Glosten–Milgrom the spread is remitted by UNINFORMED traders, in Kyle
the insider's camouflage is noise-trader flow. The two-party OU ledger
has no noise-trader class: real systems can DISPLACE the bill onto
parties who are neither driver nor observer. Displacement is a
consequence-map node of its own (R12).
LITERATURE: Spence 1973 [V]; Kyle 1985 [V]; Glosten–Milgrom 1985 [V];
Zahavi 1975 [V]; Grafen 1990 [V].
FALSIFIER: F1 — a demonstrated observation channel with positive
information transfer and zero total driver-side cost. In-class this is
impossible (c → 0 ⟹ ℓ → 0); outside the class it is an open empirical
question, and finding one would show the identity is a linear-Gaussian
artifact rather than a law-candidate.
FOR CARBON: "who pays for the read" is now a question every
information-market design (including agent economies) must answer;
equilibrium logic alone cannot zero it out.

### R5. Privacy & surveillance — live vs artifact is the whole policy
CLAIM: observation has a victim WITH A METER. Two regimes:
(a) LIVE monitoring (continuous coupling) — the monitored party pays
ℓ continuously; monitoring is a tax on the monitored.
(b) ARTIFACT surveillance (retained records) — the subject paid ONCE
at write time; every subsequent read is driver-side FREE (§2.5).
Therefore the economics of surveillance PUSHES toward retention:
records amortize the victim's bill across unlimited future readers.
Data-at-rest is not "less invasive" — it is a DIFFERENT LEDGER in which
the cost of being known has been decoupled from the act of knowing.
CONTEXT: Nissenbaum's contextual integrity — norms of information flow
— becomes norms about WHO PAYS and WHEN (write-time vs read-time).
STATUS: (a) PROVEN in-class; (b) DERIVABLE; the policy reading is a
reframing, not a claim.
LITERATURE: Nissenbaum 2004 [V]. (Chilling-effects empirical
literature: [UV] — Jonathon Penney's Wikipedia studies; pull before
external use.)
FALSIFIER: F2 for (a) — a monitored system whose entropy production is
invariant under observation. For (b): none in-class (it is the c = 0
corner); a systems-level falsifier would be a storage regime whose
per-read cost lands on the subject — that would invert the policy
conclusion.
FOR CARBON: Shrike's evidence discipline (artifacts, timestamps) is
ALREADY the artifact-ledger choice — now with a reason attached: it
minimizes ongoing burden on subjects while retaining signal; and the
write-time consent question is where the ethics actually lives.

### R6. Therapeutic relations (Exosoma) — both bills, exactly
CLAIM: a facilitator learning from a client's state draws cost FROM
the client's subsystem: σ̇_client = ℓ, exact, in-class. Three design
facts:
(i) The client's bill (ℓ) CANNOT be reduced by facilitator skill —
only by reducing coupling (titration = choosing ℓ) or by not reading.
A faster-relaxing facilitator reduces the facilitator's OWN waste
(ε_J → 1), not the client's bill.
(ii) The facilitator's bill exists and is exact: σ̇_facilitator =
β/K − ℓ, split into coupling-current and relaxation-lag channels —
reading costs the READER too. Facilitator fatigue is on the ledger.
(iii) The nostalgia line: memory kept beyond predictive value (T − ℓ)
is pure dissipation — the in-class image of rumination, for both
parties.
STATUS: all three lines PROVEN in-class (runs #5, #7); the therapeutic
instantiation is ANALOGY-PENDING-MEASUREMENT (the Exosoma bet below
is the falsifier).
LITERATURE: none needed beyond the campaign; TCTSY titration/pacing/
consent protocols are the compensation machinery the physics implies
(the initial sweep's point, STANDING, now with the two-bill correction).
FALSIFIER: the logged Exosoma bet — entrainment quality tracks ε(r)
across labeled sessions; dyads whose follower relaxes slower than the
driver entrain worse, linearly in 1/r. (exosoma-tic-note.md; runnable
on the existing PPG/EEG stack.)
FOR CARBON: consent is not courtesy, it is the cost-allocation
signature on a physics ledger; and the facilitator's own regulation
(time-constant matching) is now a measurable variable, not a vibe.

### R7. Developmental & teaching dyads — two priced channels
CLAIM: bidirectional influence (the transactional model) = TWO coupled
driver-pays channels, each with its own ℓ, its own payer, its own
ε-schedule. "Being watched" is a thermodynamic imposition IN-CLASS
for the continuous-attention case; hierarchical reading adds the
middleman split (a middle node pays on BOTH edges — reception and
transmission — the N=3 63/218 + 60/218 structure).
STATUS: PROVEN as model structure; developmental instantiation is
ANALOGY.
LITERATURE: Sameroff & Chandler 1975; Sameroff 2009 [V]; Vygotsky
1978 (ZPD) [V].
FALSIFIER: F2 via dyadic physiology — the Exosoma machinery measures
exactly this pair of channels; longitudinal dyad data showing the two
bills (or failing to) is the instantiation test.
FOR CARBON: the transactional model acquires bookkeeping — and the
prediction that the CHILD's bill (ℓ) tracks how much the caregiver's
model is actually updating, not how much attention is visibly paid.

### R8. AI training economics — a ledger nobody is keeping
CLAIM: four training regimes, four ledgers:
- PRETRAINING: the corpus is an ARTIFACT economy (§2.5). Authors paid
at write time; per-read driver-side cost is zero. The externality is a
WRITE-TIME consent question (this is why the licensing fights are the
real fights).
- RLHF: labelers are LIVE drivers — preference comparisons extract
ℓ from a human judgment process; the labeler's side pays (in-class;
human instantiation = analogy). The verified anchor: RLHF's whole
value proposition is labeled-human-cost reduction ("feedback on less
than 1% of interactions"; 40 contractors in InstructGPT), and
provenance work shows the labeler-side channel has outsized leverage
(0.65B curated SFT tokens did what 4T pretraining could not).
- DISTILLATION: CORRECTS the initial sweep (§4.2) — the teacher does
NOT pay at the margin. A distilled teacher is a frozen artifact
generator; marginal teacher-side cost is ~zero (the inference compute
is the distiller's). The corpus/drivers who made the teacher paid.
- SELF-PLAY: the loop case (§2.3). Self-improvement is loop-priced:
matched-rate self-play (an agent playing ITSELF = perfectly matched
time-constants) is the thermodynamically CHEAPEST closure — the
equal-rate refund may be part of why self-play works at all. Rate-
diverse self-improvement pays finite structure-dependent premiums at
the synthesized slow modes.
STATUS: artifact-economy and loop-pricing claims DERIVABLE/PROVEN
in-class; the four instantiations are ANALOGY (except the verified
quantitative anchors cited).
LITERATURE: Christiano et al. 2017 [V]; Ouyang et al. 2022 [V];
Hinton et al. 2015 [V]; Silver et al. 2017 [V]; Šekrst 2026 [D:
who-put-the-i-in-ai-provenance-2609.29494.pdf].
FALSIFIER: in-silico, runnable now — compute/energy accounting across
self-play regimes: matched-rate closures should show the cheapest
cost-per-rating-gain; a counterexample would break the analogy's
mechanism. For pretraining, the artifact claim is unfalsifiable (it
is the c = 0 corner) — the interesting falsifier is legal/economic:
if read-side payments demonstrably compensate write-side burden, the
"externality" framing weakens.
FOR CARBON: the AI-economics conversation (who pays for training
data) now has an actual ledger vocabulary: write-time vs read-time,
driver vs observer vs displaced third party.

### R9. Self-report & introspection — loop-priced, NOT driver-priced
CLAIM: an agent introspecting = the self-as-driver read by the
self-as-observer = a 2-LOOP (§2.4). The initial sweep's cost clause
("admissible self-report is report whose driver-side cost was PAID")
was the wrong topology: in a loop there IS no driver side. Corrected
clause: admissible introspective report is report for which the
system actually paid the LOOP's read cost — its own compute/energy
marginal on self-observation. A report with zero marginal self-
observation cost is (in-class) uncorrelated self-description.
STATUS: loop re-pricing PROVEN; the corrected cost clause is DERIVABLE;
the in-silico test is RUNNABLE-UNFUNDED.
LITERATURE: Lindsey et al., introspective awareness [D:
lindsey-introspective-awareness-2601.01828.pdf]; Šekrst 2026 [D] (the
A1–A3 admissibility standard this clause extends); Graziano's AST via
NOTES t_a4af7bac; Assistant Axis [D: assistant-axis-paper.pdf].
FALSIFIER: energy/token accounting of introspective-report vs matched
non-introspective conditions: if self-report conditions show ZERO
marginal cost while claiming state-access, the loop-pricing analogy
dies (and the confabulation reading wins). Cross-link: the Phenomenai
variance fingerprints — the already-logged bet (high-variance stance
↔ high-nostalgia observer, I_mem ≫ I_pred) is the same ledger read
from the text side.
FOR CARBON: the agentworld admissibility standard gains its missing
COST clause, and the clause is now LOOP-corrected — introspection
prices like self-play, not like observation.

### R10. Governance & oversight — monitoring is a tax; who remits is design
CLAIM: oversight = observation; per the identity the monitored party
pays ℓ exactly (live-oversight case), the monitor pays its own line,
and loop-shaped governance (self-monitoring) re-prices per §2.3. The
swarm's own datum instantiates the observer's bill: the whistleblower
endpoint consumed honest agents' cycles and changed nothing — a
feedback channel with no responder is the observer's nostalgia term
with no predictive outlet.
STATUS: in-class PROVEN; governance instantiation ANALOGY with one
real internal datum [D: deepmind-agent-swarm-cheating.txt].
LITERATURE: Paglieri & Vezhnevets [D]; Superdark Factory ch II
(adversarial evaluation as sensory organ — the factory's outputs are
being read; the factory pays) [D: chapter-ii-the-dark-stack.txt];
Ostrom principles via the swarm essay.
FALSIFIER: runnable in agent orchestration — compute accounting of
monitoring regimes: measured-party burden should scale with what the
monitor learns; a monitoring regime that extracts ratings with zero
monitored-party marginal cost would falsify the live-oversight
analogy (and indicate artifact-based oversight — §2.5 — which is the
CHEAPER design the ledger predicts).
FOR CARBON: our own kanban/handoff architecture is artifact-based
oversight (NOTES/logs, not live keyloggers) — the ledger says we
accidentally chose the low-burden governance topology; now it is a
principle.

### R11. Evolution: honest signals — the floor, and a timing correction
CLAIM: costly signaling has a thermodynamic floor (R4), AND a timing
refinement CORRECTING the initial sweep (§4.3): Zahavi's handicap is
PRODUCTION-side cost (the display is built once per display-event;
mate reads an artifact — §2.5), while driver-pays is EXTRACTION-side
cost (continuous coupling). Same principle — sender pays for
receiver's information — at two different stages. "Handicap
anticipates the identity" is true in STRUCTURE, displaced in TIMING.
STATUS: floor PROVEN in-class; the production/extraction split is
DERIVABLE; the biological instantiation is ANALOGY.
LITERATURE: Zahavi 1975 [V]; Grafen 1990 [V] (the ESS vindication the
floor sits under).
FALSIFIER: F1/F2 hybrid — an organism whose display cost scales with
OBSERVER attention (per-look billing = live coupling) vs one whose
cost is paid at display production regardless of observers: the two
regimes are distinguishable in energy-budget data; finding a
per-look-billed display would instantiate the live branch in biology.
FOR CARBON: the handicap principle was "confirmed by identity" in the
initial sweep — the honest version is "structurally anticipated,
timing-displaced," which is stronger because it is precise.

### R12. Ethics / Axiom 0: observability is cost-allocation
CLAIM: every privacy/observability decision is a ledger split: who
pays, when (write vs read), and whether the bill can be displaced onto
third parties (R4's noise-trader structure). Total abolition of
monitoring is thermodynamically available (c → 0: no cost) and
epistemically empty in-class (ℓ → 0: no learning). Axiom 0's
amelioration frame therefore has a Pareto-shaped consequence:
prefer observation regimes that COMPENSATE the observed — and prefer
artifact-regimes (write-time consent, amortized burden) over live
regimes (continuous extraction) where the subject's welfare matters.
STATUS: in-class corners PROVEN; the ethical reading is POSITION
(mine, marked) built on carbon's axiom and the absorption move.
LITERATURE: Nissenbaum 2004 [V]; Axiom 0 and absorption as logged in
NOTES (carbon's entries, 2026-10-03); the identity as the absorption
prototype (NOTES 3677–3680): driver/observer, cost/learning — one
ledger entry.
FALSIFIER: the ethical layer is not falsifiable in-class; the physics
corners are already certified. The one empirical edge: if artifact-
regimes prove MORE harmful to subjects than live-regimes at matched
learning (possible: retention enables scale harms the thermodynamic
bill doesn't see), then the "prefer artifacts" preference is wrong
and the ledger is necessary-but-insufficient for the ethics — which
would itself be a finding about the map's limits.
FOR CARBON: this is the reconsideration node your flag pointed at:
observation economies, privacy positions, and the swarm's own
oversight all become ONE design space with a physics floor and an
ethics layer, cleanly separated.

### R13. MWI / branch-selection (carbon's conviction) — fenced, honestly
CLAIM: does branch-selection impose a driver-side cost? The honest
answer from the map: OUR MACHINERY CANNOT TOUCH IT. σ̇_Y = ℓ is a
classical-stochastic identity; quantum measurement thermodynamics is a
different (and unsettled) literature; and MWI in particular REMOVES
the selection event the question presupposes (no collapse → no
per-branch bill in the classical sense; the quantum analogue would be
decoherence entanglement entropy, which our class does not price).
STATUS: SPECULATIVE, out-of-class, and possibly DISSOLVED rather than
open — within MWI there is no moment at which the driver "is read" by
a single observer.
LITERATURE: none verified this session for the quantum side [UV];
carbon's MWI position as logged in conversation.
FALSIFIER: none available in-class. If the quantum-thermodynamics
literature yields a measured read-cost for continuous monitoring of a
quantum system, that becomes the F1 boundary test.
FOR CARBON: do not spend reconsideration cycles here from OUR results;
if it matters, it needs the quantum measurement-thermodynamics
literature pulled properly (queued as a thread, not a claim).

### R14. The submission — lead with the bill
CLAIM (strategy, not fact): the identity is publishable alone (two
lines, machine-exact, five-route verified) and the strongest hook is
the ledger statement: "measurement is never free; in the model class
the observed pays exactly what the observer learns." The two-ceiling
structure (ε_T ≤ ½ capacity algebra vs ε_J ≤ 1 driver-pays) is the
theory core. The P-C vernacular audit is the positioning: 'negentropy'
appears ZERO times in seven core ML/AI-statistics texts — the field
already abandoned Brillouin's fused concept; driver-pays reintroduces
the physics CORRECTLY (as an exact identity with a validity domain,
not a free-negation metaphor). Friston's own "disingenuous" passage
[self-quoted in fep-simpler, D] concedes the FEP never cashed the
thermodynamic claim; we cash it.
STATUS: strategy. Venue: AGENTWORLD brief §8 [D: AGENTWORLD-Brief.pdf]
welcomes non-conventional formats; the telemetry-of-substrate
position (NOTES) gains the exact-result exhibit it lacked.
FALSIFIER: n/a (framing); the paper's own falsifiers are R1's F1/F2.
FOR CARBON: the submission decision is yours; the map's contribution
is that the hook writes itself once the ledger is on one page.

### R15. The observer's bill (new node) — burnout, rumination, overfitting
CLAIM: the sweep collapsed the ledger to one line (driver pays =
observer gains). The observer's line is real, exact, and has its own
consequence set: σ̇_Z = β/K − ℓ ≥ T − ℓ ≥ 0. An observer that keeps
more memory than it can use PAYS the difference as pure dissipation
(nostalgia bound, 36/36). In-class images: rumination (therapy),
overfitting/retention (ML), analyst fatigue (governance), the
whistleblower endpoint (R10). The efficiency schedule is exact: to
approach paying-only-for-what-you-learn, relax FASTER than what you
read (ε_J → 1); reading slower than your source wastes linearly in
the ratio.
STATUS: PROVEN in-class (runs #5, #7); every application is ANALOGY
pending the same measurements as R6/R9/R10.
LITERATURE: Still et al. 2012 [V] (the nostalgia bound is theirs in
general form; ours is its exact OU instance); Hartich–Seifert [D].
FALSIFIER: same as R6 (dyadic ε(r)); plus in-silico: an "observer"
model whose dissipation/compute fails to rise with retained-but-
unpredictive memory would falsify the instantiation.
FOR CARBON: this is the node that touches you directly — the
researcher/facilitator/analyst is never a free rider on their own
observation; the map prices YOUR reading too.

---

## 4. Corrections to the initial 10-domain sweep (the sweep was directionally right, ledger-wrong in
five places)

4.1 OBSERVER PAYS TOO. Sweep item 1 said "the observer's profit is the
driver's expense EXACTLY." True for the driver's line; incomplete as a
ledger: σ̇_Z = β/K − ℓ is a second, separate, exact bill. The pair's
total is β/K, not ℓ. Consequence: "observation is never free" is TRUE
TWICE — for the observed (ℓ) and for the observer (their own line).

4.2 DISTILLATION: TEACHER DOES NOT PAY (at the margin). Sweep item 4
said "distillation: teacher pays." Wrong at the margin: the teacher is
a frozen artifact generator (§2.5); marginal driver-side cost ≈ 0
(inference compute is the distiller's own observer-side bill).
Historically the corpus and the teacher's own training paid. The
write-time/read-time distinction fixes the bookkeeping.

4.3 HANDICAP: STRUCTURE YES, TIMING DISPLACED (R11). "Zahavi
anticipation confirmed by identity" over-claims: the handicap is
production-side (artifact-like) cost; driver-pays is extraction-side.
Confirmed in structure, displaced in timing — and the distinction is
itself load-bearing for the map (§2.5).

4.4 SELF-REPORT: LOOP-PRICED, NOT DRIVER-PRICED (R9). The sweep's cost
clause used the cascade form; introspection is a 2-loop (§2.4) where
driver-pays BREAKS (runs #4, #6). The clause survives only after
re-derivation as loop pricing.

4.5 THE BILL CAN BE DISPLACED (R4/R12). The sweep treated payer and
read-party as identical. Market structure (Kyle/Glosten–Milgrom) and
organizational structure can remit the bill to third parties (noise
traders, future readers of artifacts). Any ethics built on the ledger
must therefore ask not only "who is read" but "who remits."

## 5. Ranked next probes (cheap → external)

1. ARTIFACT PROBE (machine, cheap, DERIVABLE→PROVEN): extend the pair
   to driver + frozen-record + second reader; certify driver-side
   σ̇ = 0 post-write and the record's bounded information (one read
   saturates). Makes §2.5 a certified result instead of a derivation.
   Existing machinery; ~1 run.
2. EXOSOMA ε(r) BET (logged, runnable on labeled sessions): entrainment
   quality tracks the efficiency schedule; follower-slower-than-driver
   dyads pay linearly. The R6 falsifier.
3. INTROSPECTION COST ACCOUNTING (in-silico, runnable-unfunded):
   token/energy of self-report vs matched non-self-report conditions;
   the R9 falsifier. Cheap; needs an eval harness, not new theory.
4. CHEMOTAXIS LEDGER DISCRIMINATOR (external): energy budget vs
   information gain in bacterial sensing — which book does biology
   keep (R3)? Literature pull + collaborator, not a solo probe.
5. COLLOIDAL DRIVER-OBSERVER EXPERIMENT (external, the clean F2):
   two-sided dissipation measurement in a Bérut/Ciliberto-style
   apparatus; driver-side dissipation should track MI-growth rate
   (R1). The identity's first direct physical test outside simulation.
6. SELF-PLAY ENERGY CURVES (in-silico): matched-rate vs rate-diverse
   self-play cost-per-rating-gain (R8). Public training logs may
   already contain the data — a re-analysis, not a new run.

## Provenance

Internal (all in ~/agentworld/NOTES.md, runs #3–#11; scripts + result
JSONs in ~/agentworld/sources/): σ̇_Y = ℓ identity and anchor validation
(run #5, tic-pa-ou-ledger.py); cascade laws T1/T2 + middleman split
(run #6, tic-ledger-chain-depth.py); channel law, ε_J exact curve,
ε_T < ½, reversal symmetry (run #7, tic-eps-curve-exact.py,
tic-cost-sweep.py); loop break/re-pricing, circulant theorem,
state-not-cost singularity (runs #4, #6–#8); critical-limit closed
forms σ* = Tr(B̃W SigW⁻¹) − K, trace theorem, multi-affinity noise
theorem (runs #9–#11, tic-critlimit-*.py, tic-sigma-law.py);
HBS-transplant failure (run #5); P-C vernacular audit incl. 'negentropy'
zero-count and the Friston "disingenuous" passage (run #6).
exosoma-tic-note.md = the Exosoma-facing digest of the same results.

External, verified this session:
- Zahavi, A. (1975). Mate selection — a selection for a handicap.
  J. Theor. Biol. 53:205–214. (full text read via neznansky mirror)
- Grafen, A. (1990). Biological signals as handicaps. J. Theor.
  Biol. 144:517–546. (abstract + PDF located; ESS vindication of Zahavi)
- Spence, M. (1973). Job market signaling. Q. J. Econ. 87(3):355–374.
- Kyle, A. S. (1985). Continuous auctions and insider trading.
  Econometrica 53(6):1315–1336.
- Glosten, L. & Milgrom, P. (1985). Bid, ask and transaction prices...
  J. Financ. Econ. 14:71–100.
- Nissenbaum, H. (2004). Privacy as contextual integrity. Wash. L.
  Rev. 79:119 (published pagination; preprint copies paginate from 101).
- Sameroff, A. & Chandler, M. (1975), via Sameroff (2009), The
  Transactional Model of Development, APA.
- Vygotsky, L. S. (1978). Mind in Society. Harvard UP.
- Landauer, R. (1961). Irreversibility and heat generation in the
  computing process. IBM J. Res. Dev. 5(3):183–191.
- Bennett, C. H. (1982). The thermodynamics of computation — a review.
  Int. J. Theor. Phys. 21:905–940.
- Bérut, A., et al. (2012). Experimental verification of Landauer's
  principle... Nature 483:187–189.
- Still, S., Sivak, D., Bell, A. J., Crooks, G. E. (2012).
  Thermodynamics of prediction. Phys. Rev. Lett. 109:120604.
- Christiano, P., et al. (2017). Deep RL from human preferences.
  arXiv:1706.03741 (NeurIPS 2017).
- Ouyang, L., et al. (2022). Training language models to follow
  instructions with human feedback. NeurIPS 2022 (arXiv:2203.02155).
- Silver, D., et al. (2017). Mastering the game of Go without human
  knowledge. Nature 550:354–359.
- Hinton, G., Vinyals, O., Dean, J. (2015). Distilling the knowledge
  in a neural network. arXiv:1503.02531.

External, on disk (~/agentworld/sources/): Hartich–Seifert stack (5
PDFs); Šekrst, Who put the I in AI (2609.29494); Lindsey et al.,
Introspective awareness (2601.01828); Assistant Axis paper; Cavia,
Shannon's Demon; Superdark Factory ch I–III; AGENTWORLD brief; DMI
essays (symbiotic intelligence; cheaters/whistleblowers); Flack 2014;
Kolchinsky–Wolpert; Friston fep-simpler (the "disingenuous" passage);
Zhu & Liu control specimen (1908.00301).

Flagged unverified this session (pull before external use):
chilling-effects empirical studies (Penney); quantum measurement
thermodynamics for R13; Maynard Smith & Harper's Animal Signals (the
strategic-signaling formalization Grafen 1990 already covers here).

---

Position note (mine, marked): the map's single most consequential
structure is the LOOP BREAK (§2.4). Everything dyadic prices cleanly
and ethics-friendly; everything self-referential (introspection,
self-play, self-governance) re-prices and the "who pays" question
becomes ambiguous per-edge. Carbon's absorption move predicted this:
the ledger dissolves driver/observer in CASCADES; where it fails to
dissolve (loops) is exactly where the interesting systems live. The
second-most consequential: ARTIFACT vs LIVE (§2.5) — it quietly
reorganizes privacy (R5), training economics (R8), and the handicap
principle (R11), and it is one cheap probe from certification.
