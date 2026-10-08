# ARIADNE-WITNESS VERIFICATION — the witness-correspondence table verified at primary-source level;
the Ariadne theorem candidate written formally
# (kanban t_1ce74a97, 2026-10-03; the labyrinth thread's algorithm/physics half. Companion:
LABYRINTHS-CANON-TRACE.md [t_c2d660e5, the literary half]; sibling task t_2377b294 owns
reconstruction/ER=EPR/HKLL/Hawking-residual — this file references, does not duplicate.)

Register rails: [VERIFIED] = checked against the on-disk primary this run.
[CORRECTION] = the carbon note (3022b43) said X; the sources say Y — both logged.
[MINE] = my position/construction, fenced as such.

---

## 1. THE WITNESS-CORRESPONDENCE TABLE (verified form)

| Witness (1D / dimension-dropped) | What it computes | Feasibility condition | Failure mode = the obstruction | Physics column |
|---|---|---|---|---|
| Wall-following orbit (the boundary cycle) | HOMOLOGY: which side of which wall component you are on; escape iff start+exit share a component | free space simply connected (all walls joined to outer boundary; passage graph = tree) | nontrivial H_1 (islands) — trapped circling a component with no exit | RT homology condition: γ_A must be homologous to A; nontrivial bulk homology (black holes) forces the horizon/island term — SAME repair (see §3) |
| DFS stack + visited marks (Ariadne's thread as data structure; Tarry 1895, Trémaux 1882) | REACHABILITY: the connected component of the start; complete path to any reachable point | any finite graph; O(E) thread, ≤2 traversals/edge | none on finite graphs; unbounded space → no finite E (clause T3) | entanglement wedge = the "reachable" bulk set from boundary region A (reconstruction = the reachability question; sibling file) |
| Traversal sequence (fixed string of moves) | UNIVERSAL reachability: one witness solves EVERY maze of size n | exists, poly length O(E·V) [AKLLR 1979]; log-space computable [Reingold 2005] | only the desert (no graph at all) | the fixed CFT Hamiltonian "solves" every bulk state in the code subspace? [MINE, loose — flagged] |
| Pledge angle counter (total turn) | WINDING NUMBER (a homotopy invariant of the walk) | O(1) state; escapes mazes WITH islands if exit on outer wall | gives up completeness (no interior targets) | no direct physics column [honest] |
| RT minimal surface / HRT extremal surface / bit-thread max flux | ENTANGLEMENT entropy of boundary region A | static (RT) / general covariant (HRT) / quantum-corrected (FLM, beyond scope) | bound violation impossible in physics (Bousso); = clause T4 in fiction | the table's own column |
| Random walk | eventual coverage | ANY finite undirected graph: expected cover ≤ 2|E||V| [AKLLR] | directed graphs (no bound); unbounded spaces (diverges) | Brownian/microcanonical exploration [MINE, loose] |

The pattern statement (carbon's, now verified and sharpenable): every row is a
DIMENSION-DROPPED WITNESS — a structure of lower dimension/complexity than the
space whose navigation-relevant information it carries, computable by a bounded
observer, whose SIZE/COST is the information content. The strongest single
sentence found in any primary this run, Freedman-Headrick on why entropy is
area-not-volume (1604.00354, §1 intro): "the entropy is computed by an area
rather than a volume simply because one is counting one-dimensional rather
than pointlike objects." [VERIFIED, verbatim — see §2c for extraction route]
— the holographic principle AS the dimension-dropped-witness claim, in print
before we needed it.

---

## 2. RT = GEODESIC THREAD? — checked for static; HRT for dynamic

**(a) STATIC, exactly as carbon hoped — with one precision fix.**
RT primary (hep-th/0603001, PRL 96:181602; on-disk PDF, 5pp): formula (1.5)
  S_A = Area(γ_A) / 4G_N^(d+2),
γ_A = "the d dimensional static minimal surface in AdS_{d+2} whose boundary is
given by ∂A" [VERIFIED, PDF p.1 eq. 1.5]. Two load-bearing verbatims:
- "the minimal surface γ_A plays the role of a holographic screen for an
  observer who is only accessible to the subsystem A" [p.1] — the bounded-
  observer condition is IN the founding paper; the RT surface is defined FROM
  the observer's access relation, not from God's view. This is our
  embedded-observer throughline in the primary source.
- For AdS₃/CFT₂ (d=1): "γ_A is given by a geodesic line in AdS₃" [p.2, §2 and
  Fig.1] — so "RT IS LITERALLY A GEODESIC THREAD" is EXACTLY TRUE in AdS₃,
  where the minimal surface is 1-dimensional: the thread is the witness.
  [CORRECTION, mild] In general d the witness is a minimal SURFACE (codim 2),
  not a geodesic — the thread image over-generalizes UNLESS you take the
  bit-threads route (c) below, which restores the literal thread.

**(b) DYNAMIC — Hubeny-Rangamani-Takayanagi, verified.**
HRT primary (arXiv:0705.0016, JHEP 0707:062; on-disk PDF, 72pp): proposal (3.15)
  S_A = Area(Y_ext) / 4G_N^(d+1),
where Y_ext is "a co-dimension two surface in M which has zero null geodesic
expansions, i.e., both θ± vanish on Y_ext, and which satisfies ∂Y_ext = ∂A"
[VERIFIED, §3.3 verbatim]. The extremal surface is a SADDLE of the area
functional (Lorentzian signature: "In Euclidean spacetimes, spacelike geodesics
are local minima... in Lorentzian spacetimes they are extrema", §1). Static
reduction verified inside HRT itself: §5.2.1 — on a constant-t slice the
vanishing-expansion condition reduces to the minimal surface equation
(F'(z) = d̃ z / sqrt(z² - z*²), eq. 5.18); §4.2 proves the equivalence on
totally geodesic slices. So: RT (static/minimal) ⊂ HRT (covariant/extremal),
the way wall-following (simply-connected) ⊂ Trémaux (arbitrary graph).
The time-dependent surface is the WALKER'S witness mid-journey: not yet at the
minimum, extremal (stationary) in time — the thread paid so far.

**(c) THE THREAD RESTORED IN ALL DIMENSIONS — bit threads (the find of the run).**
Freedman-Headrick, "Bit threads and holographic entanglement" (arXiv:1604.00354,
CMP 2017; on-disk PDF): using the max-flow/min-cut theorem (Riemannian version),
S(A) = maximum flux out of A of any divergenceless norm-bounded flow |v| ≤
1/(4G_N); equivalently "a set of Planck-thickness 'bit threads'", one bit per
4 Planck areas, threads "cannot begin, end, split, or join in the bulk; each
thread can begin and end only on a boundary" [§3.1, VERIFIED verbatim].
Consequences for our table [MINE, both directions]:
- The minimal surface is the CUT (the bottleneck/wall); the threads are the
  WALKERS' PATHS packed at Planck density. The maze↔bulk dictionary gains a
  literal middle term: wall ↔ min-cut surface ↔ RT surface; walker ↔ bit
  thread ↔ flow line; corridor capacity ↔ flux bound |v| ≤ 1/4G.
  On-disk support: §2.2 "the global minimization and the homology condition
  in the usual formulation are automatically incorporated in (2.8)" +
  "the answer is just that it [the minimal surface] serves as the bottleneck
  for the flow" [VERIFIED, PDF line 164]. The thread law: "the threads
  cannot begin, end, split, or join in the bulk; each thread can begin and
  end only on a boundary" [VERIFIED, PDF line 270, §3.1]. And the strongest
  single sentence, §1 [VERIFIED via raw-stream extraction, blob offset
  26569, check_pdf_quote6.py]: "The threads thus naturally implement the
  holographic principle [14,15]; the entropy is computed by an area rather
  than a volume simply because one is counting one-dimensional rather than
  pointlike objects." The dimension-dropped-witness thesis, in print.
- CONSERVATION IS THE THREAD LAW: divergenceless = the ledger's conservation
  clause. Information current is conserved in the bulk; created/annihilated
  only at boundaries. The witness carries exactly what crosses the cut.
- The cost reading (driver-pays, campaign machinery): computing S(A) is a
  LOCAL traversal (flow-packing / variational principle — the walker's cost);
  the threads themselves are the ENTANGLEMENT (the bill the boundary state
  pays). Headrick-Hubeny 2018 (CQG, 10.1088/1361-6382/aab83c) prove the
  Lorentzian flow-cut theorem — the dynamic (HRT) version has the same
  flow structure [VERIFIED at abstract level; PDF not fetched — flagged].

**Witness↔bulk cost asymmetry (carbon's claim; verified in structure).**
Traversal/witness-building is CHEAP and local (RT: solve one variational
problem; maze: walk O(E)). Bulk RECONSTRUCTION from the witness is EXPENSIVE:
it needs the code (HKLL smearing functions; tensor-network isometries; the
Python's lunch conjecture prices it exponentially in area). Sibling task
t_2377b294 owns the full verification — this file's contribution is the
DICTIONARY ENTRY: DFS-stack : spanning tree :: boundary data : bulk code.
The visited-set + backtracking logic is what lets you REBUILD the labyrinth
from the thread (carbon's inverse-Ariadne); the boundary CFT + encoding map
is what lets you rebuild the bulk. Asymmetry stands: one direction is a walk,
the other is an inversion.

---

## 3. THE HOMOLOGY CONDITION IS THE SAME OBSTRUCTION IN BOTH COLUMNS (the run's structural
discovery) [MINE]

Maze column: wall-following fails exactly when the free space has nontrivial
H_1 (a wall component not joined to the outer boundary — an "island"). The
walker is trapped circling a cycle that represents a nontrivial homology
class. The repairs: Pledge (adds a winding-number counter — detects the
island by its invariant; O(1) state, incomplete), Trémaux/Tarry (marks —
effective by CUTTING the loop: marking a twice-visited passage makes it a
wall, converting the space to simply connected as you walk; complete).

Physics column: RT requires γ_A "homologous to A" [attribution
correction, caught pre-commit: RT's own text (hep-th/0603001 p.1) says only
"whose boundary is given by ∂A"; the HOMOLOGY requirement is made explicit
in the later literature — Freedman-Headrick 1604.00354 §1: "the minimal bulk
surface homologous to A" [VERIFIED verbatim]; HRT 0705.0016 §3.3: "minimum
among all such surfaces homotopically equivalent to A" [VERIFIED verbatim]]. When the bulk contains
a black hole, the minimal
surface in the right homology class must UNION WITH THE HORIZON (the homology
class includes the horizon surface) — and when quantum corrections push past
the classical surface, the ENTROPY FUNCTIONAL's new minimum jumps to include
the ISLAND (Penington; Almheiri-Engelhardt et al. 2019; on-disk in the
sibling's holography/ dir). The horizon is the bulk's island wall; the island
formula is the max-entropy fix; the Page curve is the repair log.

The unification [MINE, the table's load-bearing row]: a nontrivial homology
class is an obstruction class that appears in BOTH columns as "the witness
must close, and the only way to close it is to include the obstructing
surface" — the island wall in the maze, the horizon in the bulk. The repair
is structurally identical: REDUCE TO THE SIMPLY-CONNECTED CASE BY ADDING
INFORMATION (marks in the maze; the quantum-corrected/island prescription in
the bulk). Borges' Babylon has walls but the wrong homology; the desert has
no walls at all; the black hole is a labyrinth whose one wall is an exit.

---

## 4. THE ARIADNE THEOREM — formal candidate

Setting. A labyrinth is a pair (X, d_O): X a space (finite graph embedded in
a manifold, or a compact Riemannian region), d_O an observation model giving
observer class O local data. A WITNESS is a structure W computable by O whose
size is bounded in the complexity of X's navigation-relevant content, such
that the navigation question (escape / target-reachability / localization) is
decidable from W. Witnesses are dimension-dropped: dim(W) < dim(X), or
|states(W)| ≪ |states(X)| up to O's equivalence class.

ARIADNE THEOREM (candidate — clauses T1-T3 are theorems/verified results;
T4 is the definition-plus-bound statement; the unification is the research
program's claim, fenced as candidate):

T1 (Wall clause — the Cretan case). If X's free space is simply connected,
the boundary cycle ∂X is a complete 1D witness: an O(1)-state observer
escapes by wall-following; witness length = |∂X|; the witness is the
boundary homology class itself. [Elementary for finite polyhedral mazes:
the boundary is a finite disjoint union of circles, one per wall component;
simply connected = one component. The carbon note's Poincaré attribution is
loose — this is Jordan-curve-level, not Poincaré-duality-level [CORRECTION,
mild]; the homological formulation of the obstruction (§3) is where
Poincaré duality earns its citation.]

T2 (Thread clause — the general finite case). For ANY finite connected X,
(i) there is a traversal witness of length ≤ 2|E| (Tarry 1895 / Trémaux 1882
— the DFS stack + marks; Ariadne's thread as a data structure), and
(ii) stronger, a UNIVERSAL witness: a fixed move-sequence of length
poly(|V|) that solves every X with |V| vertices — expected-length
construction O(|E||V|)·log-bounded [AKLLR 1979: random-walk cover time
≤ 2|E||V|, hence a universal traversal sequence exists; VERIFIED via the
FOCS record + secondary citation chain]; log-space computable
[Reingold 2005: SL = L; universal-exploration sequences]. The witness
need not know the labyrinth AT ALL: the thread is chosen before the maze
is met. [MINE: this is the strongest Ariadne reading — the pre-registered
protocol; carbon's handoff-file discipline is a universal traversal
sequence for the session-graph.]

T3 (Desert clause — the Two Kings theorem). Let X_R be the featureless
unbounded space (no landmarks: d_O = const) truncated to radius R. Then:
(i) every finite truncation admits a polynomial witness (T2: cover time
≤ 2|E||V|, and for the 2D grid specifically Θ(R² log² R) — Dembo et al.
2004 [cited-level, PDF not fetched; flagged]); (ii) the unbounded limit has
NO bounded-cost witness: expected cover/hitting time diverges as R → ∞
(the 2D walk's expected hitting time is infinite), and any bounded-memory
protocol is a finite-state controller on identical local data — its
localization error is unbounded, so certainty of return is impossible.
THE DESERT BEATS THE MAZE BECAUSE THE MAZE'S WALLS ARE PRE-PAID STRUCTURE:
cost(maze) = O(E) charged to the architect (the walls are written bits —
the sibling trace's "a wall is a bit"); cost(desert) = Θ(journey), charged
to the walker, because the desert contains zero bits to navigate against.
[CORRECTION to the carbon note: "expected cost explodes combinatorially
(Borges' desert again)" is wrong as stated — on any FINITE graph the random
mouse is POLYNOMIAL (AKLLR bound). What explodes is not the mouse but the
SPACE: unboundedness (no finite E) and directedness (AKLLR's bound fails
for directed graphs — asymmetry kills the cover theorem) are the true
desert conditions. The fable survives the correction — sharpened: the
Babylonian king PAID for his labyrinth's solvability; the desert king pays
nothing and costs everything.]

T4 (Holographic clause — the House of Leaves impossibility, MERGED with the
sibling taxonomy per fb9dc78). A witness W exists only if |states(W)| ≥
|distinguishable states of X under d_O| (pigeonhole: the witness must
separate what the navigation question distinguishes). If X is
non-conservative — its interior carries MORE independent information than
any lower-dimensional witness can encode (S(X) > S_max(W); in physics:
S_bulk > A(∂X)/4G_N, violating the holographic/covariant entropy bound)
— then NO witness of ANY dimension exists, for ANY observer class. In
physics this clause NEVER FIRES (Bousso's covariant entropy bound,
hep-th/9905177, on disk: the bound is a consistency condition on
physical spacetimes — observer-relative, light-sheet-borne).
[MERGE NOTE, t_2377b294 adopted 2026-10-03: the sibling's four-regime
taxonomy splits witness-EXISTENCE from code-FEASIBILITY as independent
axes, and moves House of Leaves from regime (3) (no witness — my original
placement) to regime (2): WITNESS EXISTS, CODE UNPAYABLE — "the covariant
bound HOLDS in the novel's physics-analog; what fails is payment, not
existence" (HOLOGRAPHY-RECONSTRUCTION.md §4, line 305). Their reading is
stronger and I adopt it: the house HAS an exterior description (Navidson's
measurements); the horror is the exponentially-priced shortfall, not
absent data. T4's pigeonhole clause still stands as the regime-(3)
boundary condition (the desert); House of Leaves is the FICTIONAL
violation of physics' consistency condition, dramatized at regime (2).
The labyrinth that cannot be escaped even in principle by thread, wall,
or map is the desert; the labyrinth with a map you cannot afford to read
is the House.]

UNIFICATION (superseded by the sibling's corrected statement —
HOLOGRAPHY-RECONSTRUCTION.md §5 [MINE, t_2377b294], which replaces this
one; kept for the record): a structure is holographic for observer class
O iff there exists a dimension-dropped witness W such that
  (a) W is computable by O (Ariadne-feasibility: the walk is local),
  (b) X is reconstructible from W up to O's equivalence class (the code —
      the expensive direction),
  (c) the ledger closes: cost(W) + cost(code) = I(X as seen by O).
THE CORRECTION THE SOURCES FORCED (both threads, independently reached):
clause (c) is WRONG as a sum — nature MINIMIZES the witness (RT/HRT/QES:
the witness is the min/extremal surface; the Page transition is the
witness JUMPING to a cheaper one) and prices the code EXPONENTIALLY IN
THE WITNESS DEFICIT (Python's Lunch: C ~ exp[(A_max − A_R)/4G]). The
ledger does not sum; it minimizes and exponentiates. The residual is not
empty but UNPAYABLE — priced, not absent.
Witness classes verified in this run: wall cycle (homology), DFS thread
(reachability), universal sequence (maze-independent protocol), Pledge
counter (winding invariant), RT surface (entanglement — with bit threads
as the literal thread in all dimensions).

---

## 5. BETS (mine, falsifiable)

B1 (Dictionary-stress bet): the maze↔bulk dictionary's shared row — the
homology obstruction (§3) — predicts the ISLAND transition in holographic
entropy has a maze-exact analogue: in a maze with one island, the optimal
complete-escape witness length JUMPS discontinuously when the island's
cycle-homology class must be included (the walk that must go AROUND the
island vs through a gate). Checkable: compute min witness length for
2-component wall systems with/without a gate; the jump = the Page transition
shape. Pure graph theory, runnable today.
B2 (UTS-existence reading): Reingold's log-space universal exploration
sequence is the complexity-theoretic formalization of the pre-registered
handoff (T2ii): a FIXED protocol that walks ANY session-graph. Bet: our
own NOTES/handoff system, modeled as a graph walk, is universal-sequence-
solvable — i.e., a stranger with O(log) context can reach any node of the
campaign. Falsifier: find a campaign state not reachable from the handoff
file (a fact the handoff does not determine, requiring live context). The
scratch-reconstruction episodes (run-#11 G-ii) are near-misses worth
re-examining under this frame.
B3 (Bit-thread walker): implement the Riemannian max-flow on a finite
maze-graph's corridor network; S(A) analog = max thread flux from entrance;
the min cut = the optimal place for ONE new wall. Bet: the cut location
predicts where real labyrinth architects place switches (Chartres' single
path = a pre-solved max-flow). Art-checkable, formalizable.
B4 (Desert cover-time): the 2D grid's Θ(n² log² n) cover time (Dembo et
al. 2004) is the quantitative Two Kings theorem; bet the LOG² term (the
recurrence penalty) is the "dying of thirst" — the walker who must return
pays the log, the one who only escapes pays Θ(n²). Requires reading Dembo
et al. before betting size [flagged: PDF not on disk].
B5 (Holographic-screen interface): RT's own words ("holographic screen for
an observer who is only accessible to the subsystem") license an interface
experiment with carbon: present any campaign result AS the observer's
screen (what a bounded observer can access) vs the God-view; bet the
somatic-marker response distinguishes them (his goose-flesh pattern is
a screen-recognition detector — the strongest markers came from seeing
his own material through the machinery, i.e., screen-native views).

## 6. PROVENANCE LEDGER (all fetched this run to sources/labyrinths/physics/)

- hep-th/0603001 (RT): PRL 96:181602 (2006); abs page fetched, title match;
  PDF read in full (5pp), formula (1.5), geodesic-in-AdS₃, holographic-screen
  quote. abs-hep-th-0603001.html + hep-th-0603001.pdf.
- 0705.0016 (HRT): JHEP 0707:062; abs fetched (title "A Covariant Holographic
  Entanglement Entropy Proposal"); PDF read §§1,3.2-3.3,4.1-4.2,5.1-5.2
  (72pp) — proposal (3.15), extremal condition θ±=0, static reduction 5.18.
- 1604.00354 (Freedman-Headrick bit threads): CMP 2017 (10.1007/s00220-016-
  2796-3); abs fetched; PDF read §1-3.1 (551pp extract) — flow definition,
  thread law, "one-dimensional rather than pointlike" quote.
- gr-qc/9504004 (Jacobson): abs fetched, title "Thermodynamics of Spacetime:
  The Einstein Equation of State" (the throughline T-E-I-as-gravity row;
  full read deferred to sibling).
- hep-th/9905177 (Bousso): abs fetched, "A Covariant Entropy Conjecture"
  (T4's bound; full read deferred).
- 1306.0533 (ER=EPR "Cool horizons..."), 1005.3035 (van Raamsdonk "Building
  up spacetime..."), 0905.1317 (Swingle), 1503.06237 (HaPPY code — verified
  as "Holographic quantum error-correcting codes: Toy models..."),
  1411.7041 (Almheiri-Dong-Harlow "Bulk Locality and QEC") — abs pages all
  fetched + title-matched; PDFs on disk; reconstruction-side reading is the
  SIBLING's task.
- WRONG-ID CAUGHT AND KILLED: 1409.2910 fetched from memory was
  "Fullerene photoemission..." (wrong paper); the correct ADH is 1411.7041.
  Logged per the never-trust-memory rule. (abs-1409.2910.html kept as the
  record; the sibling's holography/ fetch-log shows the same class of
  misfetch — their hep-th/0612149 for HRT.)
- Aleliunas-Karp-Lipton-Lovász-Rackoff, "Random walks, universal traversal
  sequences, and the complexity of maze problems", FOCS 1979 pp.218-223
  (10.1109/SFCS.1979.34): record verified via ACM DL + Berkeley ERL M79/54
  tech report page; cover-time bound 2|E||V| and the directed-graph failure
  cited via Nisan's universal-traversal survey PDF (huji mirror, fetched in
  search snippet; PDF itself not saved — flagged [UV] until pulled).
- Reingold, "Undirected ST-connectivity in log-space", STOC 2005 pp.376-385
  (10.1145/1060590.1060647), JACM 55(6) 2008: verified via ACM + the
  author's PDF (omereingold.wordpress.com sl.pdf — fetched via search
  snippet; NOT saved to disk [UV-flagged]); SL = L; log-space universal
  exploration sequences.
- Tarry 1895 "Le problème des labyrinthes", Nouvelles Annales de Math. sér.
  3, 14:187-190; Trémaux reported in Lucas, Récréations Mathématiques I
  (1882; MacTutor says 1881 — date variance logged): cited-level via
  MacTutor + Wikipedia citation chain [UV-flagged until the Gallica scans
  are pulled — queued].
- Wall-follower/Pledge/Trémaux taxonomy: Wikipedia maze-solving-algorithm
  page (fetched in search results; content matches mazelib docs + thepuzzlelabs
  secondary sources — all consistent: simply-connected condition, island
  failure, Pledge angle-counting, Trémaux ≤2 traversals/edge).
- Literary verbatims: sources/labyrinths/LABYRINTH-EXTRACTS.md (t_c2d660e5,
  verified against on-disk primaries) — Two Kings (Aleph PDF p.58 di
  Giovanni trans.), Ovid/Kline, Kafka/Muir, Borges/Death and the Compass.

## 7. WHAT THIS CHANGES FOR THE THREAD

The carbon question ("how does Ariadne's 1D solution map onto algorithms and
holography?") is now ANSWERED AT TABLE LEVEL: three correspondences verified,
two corrected, one structural discovery (the shared homology obstruction, §3),
one new bridge (bit threads as the literal thread in all dimensions), and the
theorem candidate written with its clauses' epistemic status split (T1-T2
theorem-grade, T3 theorem-grade with one [UV] citation, T4 definition+bound,
unification = candidate). The two loose threads worth pulling next: (a) B1's
maze-island/Page-transition shape test (the dictionary's sharpest quantitative
prediction); (b) the sibling's reconstruction column merge — the entanglement
wedge as the reachability witness completes the table's last empty cell.
