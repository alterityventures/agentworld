# RETROCAUSALITY — the serious reading (kanban t_12cb7dca, 2026-10-03)

Task: Wheeler delayed-choice, weak values (AAV), Wharton, Cramer,
Costa de Beauregard — extract the information-cost reading of each;
check for entropy-flow asymmetry measurements in weak-value experiments.
Rails active: retrocausality is a drift-hazard zone. Every claim below is
sorted into MEASURED / THEOREM / INTERPRETIVE. Positions marked (mine).

Sources on disk (this dir, all fetch-verified by `file` + text extraction):
- aav-1988-weak-values.pdf — AAV PRL 60:1351 (1988) full text, via
  fetzer-franklin-fund.org mirror (Wiseman EmQM13 slides embed; the paper
  is pages within; verified by extracted text: "we call the weak value").
- dressel-2014-weak-values-rmp.pdf + dressel-2014-fulltext.txt — Dressel,
  Malik, Miatto, Jordan, Boyd, RMP 86:307 (2014) colloquium, full.
- wharton-2013-lagrangian-only.pdf + wharton-2013-fulltext.txt — arXiv
  1301.7012, "Lagrangian-Only Quantum Theory", full text read.
- wharton-2010-time-symmetric-boundary.pdf + wharton-2010-fulltext.txt —
  arXiv 1003.4273v2 (Symmetry 2:272, 2010), full text read.
- cramer-1986-transactional.pdf — RMP 58:647 (1986) 41pp — SCANNED RASTER
  (CCITT fax images, NO text layer; pypdf extracts nothing). Archival
  only; content taken from text-bearing secondary sources with direct
  Cramer quotes: Kastner arXiv 1001.2867 (TI-vs-Everett), Marchildon
  arXiv 1312.6398 (entanglement swapping in TI), Kastner arXiv 1711.04501
  (quantifying absorption in RTI) — all read in full via search extracts.
- wheeler-1983-law-without-law.pdf — Wheeler, "Law Without Law" (AJP
  1983 / Wheeler-Zurek), via gwern.net mirror. Text extraction garbled
  (old scan); key quotes verified against multiple independent renders
  (search-index + Miller-Wheeler 1983 INIS abstract + Ma et al. 2014
  review arXiv 1407.2930 which quotes him verbatim).
- sep-retrocausality-2022.html + fulltext — SEP Fall 2022 archive,
  Friesen: the Costa de Beauregard 1953 zigzag documentation.
- aw-buscemi-scarani-2021-retrodictive-ft.pdf/.html + fulltext — AVS
  Quantum Sci. 3:045601 (2021), full text read.
- buscemi-scarani-2021-bayesian-retrodiction.pdf — PRE 103:052111 (2021).
- ferri-cortes-2025-conditional-ft-monitored.pdf/.html + fulltext —
  PRR 7:013077 (2025), arXiv 2308.08491, full text read.
- lostaglio-2020-postselection-thermo.pdf/.html + fulltext — arXiv
  2008.09065, "Channels, measurements and post-selection in quantum
  thermodynamics", full text read.
- timesymmetric-variational-2512.22320.pdf + carter-2026-fulltext.txt —
  L.H. Carter (independent researcher, Feb 2026), Fisher-information
  two-boundary QM. NOT peer-reviewed; flagged as such. Read in full.
- jeffers-2024-quantum-retrodiction.html — Phil. Trans. R. Soc. A
  382:20230338 (2024) review of quantum retrodiction (HTML fetch only —
  the PDF route served an error page; content from search extracts).

## 1. WHEELER DELAYED-CHOICE — the past's definiteness is priced at registration

MEASURED: the experiments are real and loophole-hardened — Jacques et al.
Science 315:966 (2007) single-photon delayed-choice; Ma et al. Nat. Phys.
(2012, cosmic-scale); the freedom-of-choice loophole closed by using
quasar light (Rauch et al. 2018 lineage). Physics: no signal travels back;
standard QM predicts everything without retrocausation.

Wheeler's own reading (INTERPRETIVE, verbatim-verified): "No elementary
phenomenon is a phenomenon until it is a registered (observed) phenomenon";
"we decide what the photon shall have done after it has already done it";
"The 'past' is theory. The past has no existence except as it is recorded
in the present"; reality = "a few iron posts of observation between which
we fill in by an elaborate papier-mâché construction of imagination and
theory"; the "self-excited circuit" / participatory universe.

INFORMATION-COST READING (ours, marked): the iron posts ARE the ledger's
registered events — each post is an irreversible amplification (entropy-
producing, Landauer-priced); the papier-mâché is the retrodicted past,
unpriced until another post pins it. Delayed-choice shows the past's
DEFINITENESS (which question it answers), not its occurrence, is settled
by the later boundary selection. This is the selection principle's "or
past" clause instantiated by real, loophole-hardened experiments. Note
Wheeler's own drift-bait (the participatory-universe mysticism is exactly
the register-collapse the rails warn about); the bookkeeping core survives
without it: DEFINITENESS IS A REGISTERED QUANTITY, AND REGISTRATION COSTS.

## 2. WEAK VALUES (AAV) — postselection prices the anomaly

MEASURED: weak values A_w = <f|A|i>/<f|i> are lab-standard (Dressel RMP
2014: beam displacement 1 Å resolution without vibration isolation; 400
frad mirror rotation from 14 fm piezomotion on 63 μW; single-photon
detection anomalous weak values 2021). Spin-1/2 "turns out to be 100"
(AAV 1988, verified: the amplification is tan(a/2)-structured,
N ~ M²/cos²(a/2) particles needed).

THE MEASURED CONSERVATION LAW (this is the headline cost result): the
amplification is NOT free. Dressel RMP §IV.A + Fig 4(b): as |A_w| grows,
postselection probability P(θ)=|<f|i>|² falls; the SNR for estimating
the interaction parameter within fixed time is CONSTANT (Starling et al.
2009; Feizpour et al. 2011; Jordan et al. 2014; Ferrie & Combes 2014;
Knee & Gauger 2014) — "the signal gained by increasing the amplification
factors will exactly cancel the uncorrelated shot noise gained by
decreasing the detection rate" (Dressel, verbatim). The anomaly is
purchased by RARITY; information-per-ensemble-member is conserved.

INFORMATION-COST READING (ours): A_w large ⟺ P_succ small is the
two-boundary bookkeeping of the selection principle: the kept ensemble's
anomalous value is paid for by the DISCARDED fraction. The unselected
pays the selected — here not as metaphor but as a measured tradeoff
curve. TSVF's "future and past boundary conditions jointly real" is the
INTERPRETIVE layer; the tradeoff law is the MEASURED layer.

## 3. WHARTON ALL-AT-ONCE — the action IS the cost function

THEOREM-grade framework (no new predictions, but internally exact): 4D
microhistories with joint boundary constraints C = preparation +
outcome; probabilities from counting compatible microhistories
(microcanonical analogy, his Eqn 1); Lagrangian-density-always-zero
histories replace amplitudes with equally-weighted probabilities;
BORN RULE derived in the toy framework; Bell/PBR bypassed because the
future constraint at t_f constrains the ENTIRE microhistory including
times before t_f ("the actual microhistory is effectively constrained
by future events" — verbatim from 1301.7012). Quantum-eraser clause
(verbatim): "if the details of the measurement never become accessible
to the rest of the universe (and to any cosmological boundary
conditions), then there is no ultimate constraint... one takes a longer
view, and future events can indeed constrain the expected behavior at
earlier times."

INFORMATION-COST READING (ours): the all-at-once action is a GLOBAL
information cost — the boundary pair jointly selects the admissible set;
the price is exclusion of everything inadmissible. Wharton's eraser
clause IS the archive-selection reading: an unrecorded measurement
releases the constraint — the unpreserved past pays nothing. Direct
structural match to the selection principle's archival clause (Shrike:
what the past didn't record is priced by its absence).

## 4. CRAMER TRANSACTIONAL — the handshake as a two-time ledger

Status (INTERPRETIVE, no different predictions; the 1986 paper itself is
a scanned raster — archival): offer wave ψ (retarded) from emitter,
confirmation wave ψ* (advanced) from absorber; the CW amplitude arriving
back at the emitter = |<φ_i|ψ>|² — the Born probability ("an immediate
and unambiguous physical basis for the Born rule", Kastner 1001.2867);
a transaction is the standing-wave handshake; RTI (Kastner 1711.04501):
all responding absorbers' CWs generate a mixed state of weighted
projection operators = von Neumann's measurement transition; ONE
actualizes (spontaneous-symmetry-breaking-like). Cramer's own boundary
quote (via Marchildon 1312.6398, from the H-T discussion): "particles
transferred have no separate identity apart from the satisfaction of
[the] quantum mechanical boundary conditions."

INFORMATION-COST READING (ours): the transaction IS a two-time ledger —
the handshake requires MATCH (CW must match the OW state; Cramer 1986
p.669 eq.12 per Kastner), the Born weight is the exchange rate priced at
BOTH boundaries, and the unactualized incipient transactions are the
"elsewhere/elsewhen" that pays. All confirmation waves reach the
emitter at the SAME emission time — the ledger closes at both ends
simultaneously, exactly like our closed-loop identities (σ̇
reversal-invariant while flows are directional).

Honest derision-check: TI is widely read as "just a redescription"; the
pseudo-time narrative is explicitly a heuristic. Its value here is NOT
physics prediction but the LEDGER SHAPE: offer+confirmation = credit +
debit, match = the conserved quantity, Born = the price. The shape
matches our machinery "suspiciously well" (the reading list's own words)
but confers no evidential weight beyond the shape.

## 5. COSTA DE BEAUREGARD — the zigzag and the informational arrow

Historical (documented in SEP Fall 2022, on disk): 1947 proposal to de
Broglie (forbidden to publish); 1953 CR Acad. Sci. paper: two distant
systems "remain correlated by means of a successively advanced and
retarded wave" (1953:1634) — the ZIGZAG through spacetime, preserving
Lorentz invariance; post-Feynman-diagram endorsement 1953. His 1987
retrospective (verbatim via SEP): "Einstein of course is right in seeing
an incompatibility between his special relativity theory and the distant
quantal correlations, but only under the assumption that advanced
actions are excluded"; "any explanation of it must be 'crazy.'" His
larger program: negentropy-information convertibility, CPT invariance
supplanting Loschmidt T-reversal, second law as boundary-condition
phenomenon (Laplace 1774 → Loschmidt 1876 → cybernetic negentropy, from
"Time, The Physical Magnitude" 1987).

INFORMATION-COST READING (ours): the zigzag = information flowing along
a closed spacetime loop; the correlation is purchased at the measurement
events (both ends). Costa de Beauregard's boundary-condition second law
is EXACTLY Zhu&Liu Th.1's structure (backward entropy decrease as
conditional geometry, not law-asymmetry) — the reading list called him
"the direct ancestor of what we're doing"; the read confirms it. He is
also the drift-hazard exemplar (the paranormal excursion — SEP notes it;
we log it as data about the register, not the physics).

## THE ENTROPY-FLOW ASYMMETRY QUESTION (the falsifiable link, answered)

Question: does the forward/backward entropy asymmetry (Zhu&Liu Th.1 vs
Th.2) have a quantum analogue in weak-value experimental data? Are there
entropy-flow asymmetry measurements in weak-value experiments?

ANSWER (honest): NO direct measurement exists — nobody has run a
weak-value experiment with full thermodynamic bookkeeping on the
postselection discards. This is a precisely-identified GAP. But the
asymmetry's cost structure is now measured/theoremized in FIVE adjacent
places:

1. SNR-CONSTANCY (measured, multi-lab): amplification × detection-rate =
   const — the weak-value anomaly is priced by the discarded fraction
   (Dressel RMP §IV.A; the Starling/Feizpour/Jordan/Ferrie/Knee chain).
   This is the single closest measured analogue to our ε_J structure:
   information conserved while the OBSERVED fraction shrinks.
2. RETRODICTIVE FLUCTUATION THEOREMS (theorems, Aw-Buscemi-Scarani AVS
   QS 3:045601 2021; Buscemi-Scarani PRE 103:052111 2021): irreversibility
   = irretrodictability (Watanabe's program completed). RESULT 3 (the
   bridge): whenever stochastic entropy production Ω = -ln R(x,y) is
   locally computable, R has the Bayesian-retrodictive form
   [ξ(x)/p(x)]·[q(y)/ξ̂(y)] — THE STRUCTURE OF ENTROPY PRODUCTION IS A
   RETRODICTIVE PRIOR-POSTERIOR RATIO. The reference prior is the price
   of the past; steady-state prior ("nothing changes") = equilibrium
   bookkeeping; the FT generalizes to any f-divergence (Table 1:
   Hellinger, Neyman-χ² variants of Crooks/Jarzynski). This IS Zhu&Liu
   Th.1's quantum-classical counterpart: the retrodictive measure sees
   the same process with different entropy, and the difference IS the
   irreversibility.
3. CONDITIONAL FTs UNDER IMPERFECT DETECTION (Ferri-Cortés et al. PRR
   7:013077, 2025): the visible record's irreversibility estimator Σ(γ)
   lower-bounds true entropy production, ⟨Σ⟩ ≤ ⟨S_tot⟩ — the gap between
   APPARENT irreversibility (what the observer sees) and thermodynamic
   dissipation is a THEOREM. Weak measurement is the imperfect-detection
   limit; the unobserved channel carries the difference.
4. POSTSELECTION'S UNBOUNDED WORK BENEFIT (Lostaglio et al. arXiv
   2008.09065): any non-trivial post-selected measurement yields
   UNBOUNDED work benefit from a single use — and the second law is
   saved only by the erasure cost of the record (the demon's ledger).
   Postselection's power is priced; the ledger closes.
5. QUANTUM SMOOTHING (measured: Wheatley et al. PRL 104:093601 2010 —
   2.24±0.14 improvement using future records; theory up to 2.2×; Guevara-
   Wiseman PRL 115:180407 2015 purity recovery; Laverick et al. PRL
   122:190402 2019 closed-form linear-Gaussian): conditioning on the
   FUTURE record buys a factor-2 estimation gain — the future boundary
   has a MEASURED information value. The smoothing equations are the
   forward+backward filter pair — the SAME algebra as our OU campaign's
   forward Lyapunov + backward Riccati machinery.

CONVERGENCE (L.H. Carter, arXiv 2512.22320, Feb 2026 — independent
researcher, NOT peer-reviewed, flagged): two-time boundary-value QM
where Fisher information is the physical cost ("the Fisher penalty acts
as an information cost"), Born rule as MaxCal consistency condition over
histories, ħ as the information length scale. Convergent evolution with
the selection principle — someone else has built "price of actuality =
Fisher cost between boundaries" from the QM side while we built it from
the OU-observer side. Treat as a data point that the idea is landing
(epsilon-of-hyperstition applies), not as authority.

## POSITION (mine, marked)

The five programs, read seriously, are ONE bookkeeping claim at five
levels of dress: the past's definiteness is a two-boundary quantity, and
its price is paid by the unactualized. Wheeler pins it at registration
(measured); weak values price the anomaly by the discarded fraction
(measured tradeoff); Wharton makes the action itself the cost function
(framework); Cramer draws the ledger shape (interpretive); Costa de
Beauregard supplies the informational arrow (historical). The retrodictive
FT (Result 3) is the strongest NEW object: entropy production =
-log(retrodictive ratio) is the theorem form of "the unselected pays the
selected," and it is interpretation-free. The selection principle gains
its first out-of-model-class exact counterpart — inside stochastic
thermodynamics, not inside our OU family.

The drift-hazard audit: nothing in the MEASURED layer requires
retrocausation. Every retrocausal reading is an INTERPRETIVE layer on
bookkeeping that standard QM + retrodictive statistics already does.
The honest status: causal inside the special cases (the tradeoffs are
measured), hypothesis across the gap (the universal selection principle
remains an analogy with exact structure), and the five programs are best
read as five attempts to write the same ledger from different centuries.

## BETS (falsifiable, per protocol)

1. SNR-constancy is the visible face of an exact information
   conservation: in any weak-value amplification experiment, the kept
   ensemble's Fisher information about the parameter + the postselection
   information = the full ensemble's Fisher information (the discarded
   fraction carries exactly the missing information). Checkable
   analytically (weak-measurement FI calculations exist in the
   Knee-Gauger/Jordan-Howell line) and experimentally.
2. The retrodictive FT maps onto our σ* machinery: our closed law's
   multi-affine-in-(1/q) noise pricing should correspond to the
   reference-prior freedom in Aw-Buscemi-Scarani — the steady-state prior
   choice ↔ our critical-gain steady state. Formal check, cheap, runnable
   with existing scripts.
3. A calorimetric weak-value experiment (thermometry on the postselection
   discards, NV-center or circuit-QED as in Ferri-Cortés/Martínez setups)
   will show the discarded runs' entropy production ≥ the kept runs'
   information gain at Landauer's rate — the anomaly is thermodynamically
   paid. NOBODY has run it; it is runnable now. This is the thread's
   first runnable physics experiment.
4. Quantum state smoothing's measured purity recovery (~2.24×) in the
   linear-Gaussian case is computable in OUR OU machinery (the forward/
   backward filter pair is the same algebra as our Lyapunov/Riccati pair)
   — verify our 2-node pair reproduces the Laverick closed form; if yes,
   the smoothing gain IS an instance of our ε schedule's two-ceiling
   structure (filter = one boundary, smoother = two).

Threads this opens: calorimetric-weak-value experimental design (bet 3);
the retrodictive-FT ↔ OU-ledger formal bridge (bet 2, pure math);
Wharton's newer "Superdeterminism and local realism" line + the
Ridley-Adlam event-symmetry program the Carter paper cites; quantum
smoothing in the OU pair (bet 4).
