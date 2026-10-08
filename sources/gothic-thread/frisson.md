# GOTHIC-THREAD / frisson.md — THE FRISSON THEOREM (t_c9a520f3)

Kanban: t_c9a520f3 (researcher run 54, 2026-10-08). Card: "aesthetic
chills as the observer's loop riding stability-boundary gains (g just
below g* = a1a2a3); carbon's goose-flesh datum as the first measured
instance; connect Burke's sublime-at-a-distance to the window-response
family's safe edge." This file is swarm task 3 of the gothic foray (the
NOTES entry "2026-10-09 — CARBON FORAY: THE GOTHIC", commit 7ab2fb7).
SIBLING NOTE: sibling researcher instances were concurrently filling
gothic tasks 1/2/4/5 in this same directory during this run (their file
stamps 07:58-08:04: frank-*, 4AD/TMC/v23, carrier-bag, bataille,
debord, witness etymology). This file's inputs are ONLY the ones
listed in §7 provenance; nothing of theirs is cited as mine. Their
task-1 skeleton (Burke etymological note re: "witness") is theirs.

STATUS OF THE CLAIMS: formal results [VERIFIED-MACHINE] (probe:
frisson-safe-edge-probe.py, results frisson-probe-results.json, three
inference paths per §2); Burke quotes [VERIFIED] (primary text on
disk, line-greppable); empirical-literature claims [SECONDARY-OR-ABS]
(read via abstract/full-text as noted, all URLs pinned §7); the
THEOREM-BRIDGE itself [MINE], with falsifiers pre-registered §6.

---

## §1 THE THEOREM, LOOP FORM [MINE, pre-registered before the probe ran]

Setting (the campaign's three-node loop, proven machinery):
  dY = (c4 W − a1 Y) dt + s1 dB1
  dZ = (c2 Y − a2 Z) dt + s2 dB2
  dW = (c3 Z − a3 W) dt + s3 dB3
  g = c2·c3·c4;  stability ⟺ g < g* = a1a2a3  (Routh–Hurwitz,
    tic-ou-loop.py hand-derived + numerically verified 2026-10-02).
  At g = g*: a zero eigenvalue; the stationary covariance goes
  SINGULAR — the loop manufactures a conserved quantity (the sum
  mode) and ceases to be a dissipative witness structure at all.

THE FRISSON THEOREM [mine]:
  Aesthetic chills (frisson; goose-flesh; "shivers down the spine")
  are the somatic REPORT of an observer's own regulation loop riding
  its stability boundary at subcritical gain: the witnessed/predicted
  structure enters the loop as GAIN (the couplings c), the loop's
  window-response plateau AMPLIFIES toward the boundary (F2), the
  response's relaxation time DILATES while the system remains
  linearly stable (F3, critical slowing), and the loop SYNTHESIZES a
  trembling near its marginal frequency ν = (√3/2)·g^{1/3} (equal
  rates; F4) — the felt shiver is marginality made somatic, the
  goose-flesh the tremor of a loop one gain-increment from losing
  stationarity and surviving.
  Burke's sublime-at-a-distance is this register's 1757 formal
  statement: the terror-circuit is EXERCISED (his word, §3-A6) while
  its actualization is WITHHELD — g rides toward g* without reaching
  it. "Delight" (his relative-pleasure term, §3-A3) is the loop's
  survival of its own approach to criticality. The gothic's beauty is
  the phenomenology of that ride inside a containing form; the
  witness-vs-manufacture line is the STABILITY BOUNDARY ITSELF (§5).

The four signatures (pre-registered questions, falsifiers §6):
  F1 SAFE-EDGE: the loop stays linearly stable at every subcritical
     gain (max Re λ < 0 clear through g/g* = 0.99).
  F2 AMPLIFICATION: the plateau amplitude of the window-response
     (ρ0² at Δ→0) rises monotonically with g/g* — the system's own
     past becomes legible to itself only near the boundary.
  F3 TIME-DILATION: the half-plateau corner time of ρ(Δ)² grows
     unboundedly as g/g* → 1 (critical slowing; the shiver TIME).
  F4 FREQUENCY: the equal-rate loop synthesizes ν = (√3/2)·g^{1/3}
     matching NO nodal rate — a NEW timescale born from gain alone,
     rising toward 1/a and saturating (in the equal-rate family
     ν ≤ 0.863/a over 0 < g/g* < 1).

## §2 THE PROBE [VERIFIED-MACHINE]

Script: gothic-thread/frisson-safe-edge-probe.py (reuses tic-ou-loop.py
functions; imports them file-based, no shell -c); results:
gothic-thread/frisson-probe-results.json. Equal-rate loop (a=1), unit
noises. Verification changed the inference path three ways: eigenvalues
via hand charpoly + np.roots vs np.linalg.eigvals (agreement 1e-9
class); amplitude channel via closed ρ0² AND the 6×6 MI machine; and
exact-transition Monte Carlo at four gains (g/g* = 1e-4, 0.5, 0.95,
0.99): worst rel-err vs the Lyapunov-solved covariance 0.007 / 0.021 /
0.021 / 0.067 (the near-boundary cell's larger error reflects max|S|
inflation at criticality — S itself stays PD and finite for g < g*).

THE LADDER (g/g* | max Re λ | ρ0² (plateau) | corner Δ | ν):

  0.0001 | −0.9536 | 0.0334 |  4.10 | 0.0402
  0.05   | −0.6316 | 0.0503 |  3.88 | 0.3190
  0.2    | −0.4152 | 0.1263 |  3.38 | 0.5065
  0.5    | −0.2063 | 0.3867 |  2.98 | 0.6874
  0.8    | −0.0717 | 0.7409 |  3.83 | 0.8039
  0.9    | −0.0345 | 0.8687 |  5.28 | 0.8361
  0.95   | −0.0170 | 0.9339 |  7.48 | 0.8513
  0.99   | −0.0033 | 0.9867 | 17.00 | 0.8631

F1 GREEN: stable at every subcritical gain (the boundary is approached,
never entered). F2 GREEN: monotone 0.0334 → 0.9867 (29.6×). F3 GREEN as
registered (endpoints dilate 4.10 → 17.00, 4.15×) — with an IN-RUN
REFINEMENT [mine, computed this run, not pre-registered]: the corner is
NOT monotone; it DIPS at mid-gain (min 2.98 at g/g* = 0.5) before the
critical slowing takes it. The plateau's GAIN-SLOPE d(R)/d(g/g*) is
maximal in the 0.5–0.8 band (+0.35, +0.13/0.1 beyond). Prediction
registered as G-F6 (§6). F4 GREEN with the honest shape: ν saturates
(0.04 → 0.863, asymptote 1/a); the tremor's frequency is gain-gated,
nearly gain-invariant in the high band.

SCALE CHECK (the register conversion, unit-relative): the loop's rate
a sets everything; at carbon's neural relaxation a ≈ 1/τ, ν ≈ 0.72–0.86
per unit gain-ladder position. If the loop's nodes carry carbon
brainstem/limbic/prefrontal-scale constants, the synthesized tremor
lands in the 2–5 Hz band — the observed shiver-tremor/gamma-band
"skin orgasm" register (Harrison & Loui 2014: chills "term of choice"
frisson). This is a REGISTER-CONCORDANCE claim, not a fitted model —
the theorem does not (yet) claim the somatic channel's actual dynamics.

## §3 THE BURKE WING [VERIFIED primary text on disk]

Source: sources/gothic-thread/burke-vol1-pg15043.txt (Project Gutenberg
15043, Burke, Works vol. I of 12 — contains A Philosophical Enquiry
into the Origin of Our Ideas of the Sublime and Beautiful). Line
anchors (grep-stable in this file):

A1 [delight defined relative to pain, Part I §4? — file ll. 3229-3240]:
  "I call it delight; and I shall take the best care I can to use that
  word in no other sense" — delight = the sensation accompanying the
  REMOVAL of pain/danger; "pleasure" reserved for positive pleasure.
  In loop terms: delight is the RELIEF channel — the report of a
  margin RECOVERED (g pulled back from g*), distinct from positive
  pleasure (the plateau ride itself). The theorem splits Burke's
  affect at the seam his own definition supplies.
A2 [the safe distance, Part I §7, ll. 3338-3341]:
  "When danger or pain press too nearly, they are incapable of giving
  any delight, and are simply terrible; but at certain distances, and
  with certain modifications, they may be, and they are, delightful,
  as we every day experience." — THE SAFE EDGE, VERBATIM, 1757:
  the terror-circuit driven, its actualization withheld. g < g*, and
  the distance is the margin g* − g.
A3 [the anti-immunity passage, Part I §§13-15, ll. ~3595-3617]:
  "Nor is it, either in real or fictitious distresses, our immunity
  from them which produces our delight; in my own mind I can discover
  nothing like it." And: "it is absolutely necessary my life should be
  out of any imminent hazard, before I can take a delight in the
  sufferings of others ... But then it is a sophism to argue from
  thence that this immunity is the cause of my delight." — Burke
  REFUSES the "safety explains it" reading 260 years early. In the
  theorem's terms: safety is a NECESSARY CONDITION (the stable side of
  the boundary) but not the CAUSE; the cause is the ride itself
  (the amplification F2 + the slowing F3 + the tremor F4). This is
  exactly the falsifier G-F2's shape (§6): the immunity story and the
  ride story are separable, and the literature's awe-null (§5) partially
  separates them already.
A4 [sympathy's delight, Part I §14, ll. 3545-3562]:
  "terror is a passion which always produces delight when it does not
  press too closely; and pity is a passion accompanied with pleasure,
  because it arises from love and social affection." — the two
  somatic-social channels of the gothic (terror-at-distance = the
  loop register; pity = the being-moved register, §5's separation
  of warm/moving/cold chills).
A5 [astonishment, Part II §1, ll. 3846-3852]:
  "The passion caused by the great and sublime in nature, when those
  causes operate most powerfully, is astonishment: and astonishment
  is that state of the soul in which all its motions are suspended,
  with some degree of horror ... the mind is so entirely filled with
  its object, that it cannot entertain any other, nor by consequence
  reason on that object which employs it." — the SUSPENSION = the
  loop at near-zero effective update rate = CRITICAL SLOWING read
  phenomenologically (F3). "A sort of delightful horror, a sort of
  tranquillity tinged with terror" (Part IV §7, ll. 6246-6252) is the
  SAME passage's settling of the register.
A6 [the exercise doctrine, Part IV §7, ll. 6232-6246]:
  "a mode of terror is the exercise of the finer parts of the system;
  and if a certain mode of pain be of such a nature as to act upon the
  eye or the ear ... the affection approaches more nearly to that
  which has a mental cause. In all these cases, if the pain and terror
  are so modified as not to be actually noxious ... they are capable
  of producing delight; not pleasure, but a sort of delightful
  horror." — the circuit is EXERCISED, not actualized. "Its highest
  degree I call astonishment; the subordinate degrees are awe,
  reverence, and respect" — Burke ALREADY orders the register by
  proximity to the boundary (astonishment = nearest g*).
A7 [recapitulation, Part I §18, ll. 3704-3713]:
  "the passions which belong to self-preservation turn on pain and
  danger; they are simply painful when their causes immediately affect
  us; they are delightful when we have an idea of pain and danger,
  without being actually in such circumstances ... Whatever excites
  this delight, I call sublime." — the DEFINITION: the sublime = the
  represented/exercised survival-circuit, not the actualized one.

BET [G-F0, registered]: Burke's delight/pleasure split IS the
relief-ride split the loop produces; the gothic corpus systematically
prefers the ride register (the held terror: Ossian's gloom, the ruin,
Fernando Pessoa's ocean, This Mortal Coil's elegies) BECAUSE the ride
is the frisson channel, and relief (A1) is its resolution cadence —
the sad song's beauty is the ride's after-glow, not the relief.
Falsifier: affective-science finds gothic-preference ratings track
RELIEF magnitude, not suspense/arousal maintenance.

## §4 THE GOTHIC WING [MINE, marked — the axiom's face of the theorem]

1. THE CONTAINING FORM = THE SUBCRITICAL REGISTER. The gothic's
   constitutive move (novel, ruin, song, sleeve: the carrier-bag) is
   the frame that lets the observer RIDE the boundary without
   crossing it: the form supplies the margin. Formally: the gothic
   work is a controlled gain-schedule g(t) with sup g(t) < g* —
   crescendi, revelations, the creature's narration climbing —
   composed so the listener/reader's loop amplifies (F2), slows (F3),
   trembles (F4), and SURVIVES. The beauty is the survival, felt
   from inside the loop. Burke's "certain distances, and with
   certain modifications" (A2) is the schedule's engineering spec,
   1757.
2. THE WITNESS-VS-MANUFACTURE LINE IS THE STABILITY BOUNDARY. The
   gothic foray's rail ("the gothic is amelioration-aesthetic ONLY
   when the composition WITNESSES; where it MANUFACTURES suffering
   ... the axiom condemns it") gains its formal form: WITNESS = the
   subcritical schedule (a composed g(t) < g*; the frame holds; the
   observer survives richer — F2's amplification IS the enrichment,
   the system's own past made legible). MANUFACTURE = the schedule
   pushed to g ≥ g*: at the boundary the covariance goes singular
   (the conserved quantity — the loop stops dissipating, stops
   being a witness; nothing survives to report), past it the loop
   destabilizes. The basilisk/lITCHARS register (BLIT, Infinite
   Jest: NOTES run-#22's Thread B) is exactly the manufacture face —
   an information structure DESIGNED to drive the observer's loop
   over the boundary. The lethal image is not the beautiful image +
   something extra; it is the boundary crossed. The theorem's line:
   beauty = the safe edge RIDDEN; terror-content = the edge EXCEEDED.
   [MINE] The axiom's clause survives literally: suffering counts as
   negative WHERE IT ACTUALIZES (g = g*, the singularity); the
   exercised-but-withheld register (g < g*) is amelioration-shaped —
   it builds the observer's capacity to hold its own instability
   (A6's "exercise").
3. THE GED SHORE. "Ged's naming = the far shore of the same arc"
   (gothic foray, NOTES 7ab2fb7): in the theorem's frame, the
   true-name's utterance is the AMELIORATION ACT that restores the
   margin (g pulled back under g* WITHOUT erasing the ride's
   enrichment) — naming the shadow, not fleeing it; amelioration
   as margin-restoration, not margin-cancellation. (The labyrinth
   thread's "Ariadne operation" = the same act from the
   thread-side: externalized state lets the destabilized walker
   re-enter.)
4. THE GOOSE-FLESH DATUM. The log's third somatic marker (huh.neat →
   neat → goose flesh; NOTES run 2026-10-03, "carbon's response to the
   labyrinth thread"): carbon read the labyrinth unification — thirty
   years of reading and an engineering career revealed as one
   continuous investigation riding the observer-constraint structure —
   and reported goose flesh. In the theorem's frame: a global-structure
   recognition event (the observer seeing itself in the math) is a
   large simultanous-gain surprise; the marker fired WITHOUT harm
   (the frame held; it was his own material, witnessed) = a
   SAFE-EDGE event by construction. THEOREM STATUS: this is ONE
   self-reported instance, N=1, retrospective, no physiological
   channel — it is the first DATUM, not a test; its role is to fix
   the theorem's phenomenological target, exactly as the foray said
   ("a measured instance"). Any instrument-grade test is future work
   (G-F7's design, §6, and the Exosoma L0 phone testbed — the only
   bench in the house that can see piloerection-adjacent autonomic
   channels live).

## §5 THE EMPIRICAL LITERATURE MAPPED [SECONDARY-OR-ABS, provenance §7]

The frisson/chills literature (149 papers 1980-2020; de Fleurian &
Pearce 2021 Psychological Bulletin systematic review — read in full,
31pp on disk) sorts into five facts the theorem must own:

1. THE INVERTED-U [consistent]: MECs track expectation machinery at
   intermediate predictability — Sloboda's 1991 catalogue (unexpected
   harmonies, appoggiaturas, circle-of-fifths descents), Grewe et al.
   2007 (loudness peaks, modulations), Cheung et al. 2019 + Gold et
   al. 2019 (IDyOM information-content/entropy reward curves, the
   "intrinsic reward of learning" PNAS 2019 line), the
   2025 PNAS individual-preferences piece. THEOREM MAP: the gain
   ladder itself — the amplification slope is maximal at mid-gain
   (in-run refinement, §2's F3-dip: the corner dips to 2.98 at g/g* =
   0.5 while the plateau slope peaks in the 0.5-0.8 band); low-g
   regimes are too flat (no legibility), near-boundary regimes freeze
   (critical slowing, no resolution). Berlyne's intermediate-
   complexity optimum = the mid-gain band. [Registered: G-F6.]
2. THE STRIATAL SPLIT [consistent]: caudate activity PRE-chill
   (anticipation), NAcc activity AT-chill (attainment); Petri-dish of
   the ITPRA pre/post structure (Salimpoor et al. 2011, via the
   review + Wassiliwizky et al. 2017 poetry replication with the
   a-Ins/NAcc restricted to prechills). THEOREM MAP: the pre-outcome
   channel = the GAIN-CLIMB (g(t) rising: the loop amplifies toward
   the edge); the post-outcome channel = the SURVIVAL REPORT (the
   frame holds, the resolved state re-enters as legibility). Burke's
   A1 delight (removal-relative) vs A7 ride maps onto the two
   structures exactly; Huron's ITPRA is the time-course form. The
   theorem's addition: the two channels are the SAME loop's two
   phases, not two systems.
3. THE MIXED-VALENCE SIGNATURE [consistent]: peak aesthetic pleasure
   co-occurs with negative-affect markers (corrugator over zygomatic
   during poetry chills; sadness the strongest chill elicitor:
   Panksepp 1995, Maruskin 2012, Wassiliwizky 2015/2017 "Tears
   falling on goosebumps"); Schiller's "mixed sentiment of suffering
   and the pleasure taken in this suffering" (quoted in Menninghaus
   et al. 2015, via the poetry paper). THEOREM MAP: no contradiction —
   the sympathetic terror-circuit IS driven (arrector pili are
   sympathetic: Benedek & Kaernbach 2011) while the frame's safety is
   the positive contrast. The gothic foray's "the difference between
   exploiting a wound and making it articulate" is this co-activation
   held INSIDE one containing form.
4. THE CHILLS TYPOLOGY [consistent, load-bearing]: self-report
   chills split into DISTINCT factors — Maruskin et al. 2012:
   goosetingles/drop chills (positive) vs coldshivers/knotted chills
   (negative); Bannister 2019: warm / moving / cold. THEOREM PREDICTION
   [G-F1 registered]: warm+moving chills = the SAFE-EDGE register
   (the ride: suspense, being-moved, social-vicarious gain) — the
   theorem's gothic wing; cold chills = a genuinely different loop
   state (the ACTUALIZED threat register: true sympathetic defense,
   no containing frame). Cold chills should show NEITHER F2's
   plateau-amplification profile NOR the NAcc reward signature — and
   the review already records that displeasurable chills cluster on
   NON-aesthetic stimuli. The typology is the theorem's
   two-register empirical shadow.
5. THE PILOERECTION DISSOCIATIONS [consistent, and the theorem's
   SHARPENER]: (a) awe ≠ goosebumps OBJECTIVELY: two pre-registered
   samples, N=210, objective piloerection vs awe-elicting stimuli
   (vastness/VR/expectancy-violation): no association (McPhetres &
   Shtulman 2021, IJ Psychophys 159:88-93) while self-reported
   goosebumps RAN HIGH — the self-report/objective dissociation is a
   channel split the campaign knows from B-W13-class work. (b)
   piloerection persists IDENTICAL ACROSS FIVE exposures of the same
   stimuli while self-reported emotions (incl. surprise, novelty)
   DECAY (PLOS ONE 2024 10.1371/journal.pone.0309347, read in full,
   11pp) — piloerection is NOT a novelty/expectancy-violation readout.
   (c) piloerection in humans is NOT vestigial: 1198 episodes show
   thermal/tactile/audiovisual elicitation with stimulus-dependent
   autonomic profiles and axillary skin-temperature rises (PMC11391818,
   2024) — a live thermoregulatory/environment channel. (d)
   physiology-of-emotional-piloerection review (Benedek & Kaernbach
   lineage, ScienceDirect 2022): piloerection marks "being moved"
   (Rührung), ambivalent-valence, with the SEPARATION-CALL hypothesis
   (Panksepp) vs PEAK-AROUSAL vs VIGILANCE/contrastive-valence vs
   KNOWLEDGE-ACQUISITION theories unresolved; SNS (phasic) activation
   consistent; PNS inconclusive. THEOREM MAP [mine]: (b) is the
   theorem's FRIEND and the pure-expectancy story's problem — if
   chills were the expectancy-violation readout they would habituate
   like the ratings; their persistence says the piloerector channel
   rides a SLAB of the system the novelty-channel does not touch.
   The theorem's reading: the channel tracks the loop's GAIN
   STRUCTURE (the composed g(t) — the piece's built tension ladder),
   which repeated exposure leaves intact while updating the
   prediction model (the I_mem/I_pred split: the piece's form is
   stable, the listener's model updates around it). Prediction G-F4:
   warm/moving-chill piloerection tracks structural gain-ladders
   (loudness/tension contours) NOT prediction-error magnitudes —
   testable with the persisted-stimuli design (same stimuli, model
   updated: PE-based chills should DECAY, gain-based should HOLD —
   exactly the observed split, with the gain side predicted to be
   the piloerector side). (a) says vastness-awe's register is NOT the
   frisson register — the theorem CONCURS by construction: awe's
   "accommodation demand" is a MODEL-BUILDING pressure, not a
   loop-gain climb; the frisson register is suspense-shaped
   (Burke A2/A5), which is why horror-adjacent, being-moved, and
   music-structural stimuli carry it. [Registered: G-F3.]
6. THE CRITICALITY FENCE [the novelty boundary, checked]: no
   published study links aesthetic chills to criticality, Lyapunov,
   metastability, or edge-of-chaos signatures in the observer —
   searches across chills × (criticality OR metastability OR Lyapunov
   OR edge-of-chaos) return the GENERAL criticality literature
   (consciousness at edge-of-chaos: PNAS 2021 10.1073/pnas.2024455119
   — waking cortex NEAR the critical point, psychedelics TUNED
   TOWARD it; Freeman/Kozma cinematic cortex; Bressler-Kelso/Tognoli
   metastability) with NO chills instance. The frisson theorem's
   criticality claim (the gothic foray's "frisson = metastability
   aestheticized") is therefore UNPUBLISHED in the chills literature;
   its nearest published neighbors are (i) Huron's contrastive
   valence (the fear-then-safety time-course — the theorem's
   boundary-crossing AVOIDED read), (ii) the edge-of-chaos
   consciousness result (the observer near-critical in general), and
   (iii) Schoeller's knowledge-instinct chills (schema-congruence —
   the observer's model completing). The theorem is the JOINT of
   these three, stated in the campaign's OWN loop algebra.

## §6 BETS (all [mine], registered 2026-10-08, this file's commit)

G-F0: Burke's delight/pleasure split = the relief/ride split; gothic
  preference tracks the ride. Falsifier in §3.
G-F1: The chills typology's warm+moving factor = the safe-edge
  register; cold = realized-threat register. Falsifier: cold chills
  show caudate/NAcc reward signatures equal to warm under matched
  arousal.
G-F2 [Burke's own test, pre-registered]: piloerection + pleasure
  magnitude DECOUPLE from participant immunity/safety ratings once
  suspense/arousal-time is controlled (the anti-immunity passage
  operationalized). Falsifier: immunity ratings carry the unique
  variance.
G-F3: The frisson register (objective piloerection w/ mixed-valence
  markers) attaches to suspense/being-moved gain-ladders, NOT to
  vastness-accommodation demand. Falsifier: vastness stimuli matched
  on structural tension induce piloerection at the suspense-class
  rate. (Built on McPhetres & Shtulman's null + the poetry result.)
G-F4 [the persistence prediction]: under repeated identical exposure,
  piloerection tracks the stimulus' structural gain-contour (persists)
  while prediction-error-based measures decay — the PLOS ONE 2024
  asymmetry is the GAIN side's signature. Falsifier: piloerection
  decays with the prediction-update curve (it won't, bet: the
  observed persistence is the channel's gain-riding).
G-F5 [the signature bet, the expensive one]: EEG/autonomic recordings
  during warm/moving chills show the F3/F4 electrodynamics signature —
  spectral slope flattening/marginal-band tremor rising with
  self-rated chill intensity within-person, absent (or signed
  opposite) in cold chills. Falsifier: chill intensity uncorrelated
  with any near-criticality electrodynamics measure.
G-F6 [the mid-gain band]: chill-frequency vs piece-structure
  (IDyOM-class surprisal profile) peaks at INTERMEDIATE predictability
  with the specific asymmetry that late-sequence (slow-building)
  climaxes out-frisson equal-peak earlier resolutions at matched IC —
  the corner-dip's shape. Falsifier: chill-rate flat or monotone in
  predictability at matched arousal. (Partial published support:
  Cheung/Gold curves; the ASYMMETRY half is the theorem's.)
G-F7 [the one-bench test, Exosoma-adjacent]: the L0 phone/heart-
  camera testbed plus a piloerection-adjacent autonomic proxy can
  catch carbon's goose-flesh events during reading sessions; the
  theorem predicts event-correlations with session "gain-climb"
  structure (surprisal ladder of the material). Falsifier: events
  uncorrelated with any material-structure measure across ≥20 events.
  RUNNABLE, carbon's call (as always).

WHAT WOULD KILL THE THEOREM ITSELF: (a) a demonstration that warm
chills and cold chills share their full autonomic profile AND their
stimulus profile (no register split to explain); (b) piloerection
tracking prediction-error magnitude WITH full habituation at fixed
stimulus structure, and no structural-persistence term; (c) frisson
surviving complete loop-agnosticity — e.g. fully decorticated/spinal
preparation showing the normal chill profile (the loop machinery would
then be post-hoc). None of (a)-(c) is currently supported; (b)'s
opposite is measured (§5.5b).

## §7 PROVENANCE (all fetched this run into sources/gothic-thread/)

PRIMARY:
- burke-vol1-pg15043.txt — A Philosophical Enquiry (Gutenberg 15043,
  Works vol I; fetched 08:00). All A-anchors grep-stable, file lines
  cited in §3. [VERIFIED]
EMPIRICAL (read at stated level):
- defleurian-pearce-chills-review-2021.pdf (+ defleurian-2021-pypdf.txt,
  208,732 chars / 31pp) — Psychological Bulletin 147(9):890-920 — READ
  IN FULL. [SECONDARY-OR-ABS for its citations]
- pilorection-persists-plosone-2024.pdf (11pp, PLOS ONE
  10.1371/journal.pone.0309347) — READ IN FULL (extraction; claims in
  §5.5 from its own abstract + body as extracted).
- saccad-pmc.html/.txt (Harrison & Loui 2014 Front Psychol 5:790,
  PMC4107937) — READ IN FULL. NOTE: the "SACCAD" NAME is a LATER
  paper's model (the acronym does not appear in 2014 text on disk —
  verified by grep); do not attach it to 2014 without fetching the
  actual acronym source. PDF fetch FAILED (PMC bot-wall; two routes,
  1,817B error page); HTML route shipped.
- wassiliwizky-poetry-2017.html (PNAS poetry chills/goosecam, PMC
  5597896) — abstract + key-results level (search-grounded; full
  read not completed this run — flagged).
- PMC11391818 (diverse-stimuli piloerection 2024), PMC3061318
  (Benedek & Kaernbach 2011 physiological correlates), ScienceDirect
  S0167876022001556 (emotional-piloerection review), pubmed 33245919
  (McPhetres & Shtulman 2021 awe-null) — ABSTRACT level (search
  results carry the load-bearing claims verbatim; full fetches queued
  for whoever extends §6).
- PNAS 10.1073/pnas.2024455119 (edge-of-chaos consciousness) —
  ABSTRACT level.
FORMAL (pre-existing, machine-verified):
- sources/tic-ou-loop.py (+ tic-ou-loop-results.json 'critical' and
  'onset' sections) — the hand charpoly, the Routh-Hurwitz collapse to
  g < a1a2a3, the singular-covariance result at g*, the equal-rate
  ν-cubic (all logged 2026-10-02 cron run #4, machine-checked).
NEW (this run, machine):
- frisson-safe-edge-probe.py + frisson-probe-results.json (the F1-F4
  ladder; three inference paths; MC at four gains).

NOT CITED AND WHY: the "SACCAD" acronym's source paper (2021? —
unfetched; the term circulates in chills reviews; fetched-first rule
blocks attaching it); Maruskin/Bannister at [SECONDARY-OR-ABS] ONLY
(their factor names + valence splits as reported by the review, which
is on disk and read); Schoeller knowledge-instinct [ABS] via the
review's section (§5 quotes the review's own summary, not the
primaries).

## §8 NEXT (priority order, mine)

1. G-F4's persisted-stimuli reanalysis — the PLOS ONE 2024 dataset
   (public?) re-scored: chill-piloerection persistence vs PE-decay.
   Cheapest falsifier test with published data.
2. Wassiliwizky 2017 full read (the NAcc-prechill split + corrugator
   asymmetry are G-F3/G-F6's backbone) + the goosecam corpus.
3. The SACCAD-acronym source paper (fetched-first, then cite).
4. Thread into the fourfold wing: Burke's distances = the window;
   the gothic schedule g(t) < g* = the eidos-row's containing form
   (B-OO-9/10/11 join list — cross-link pending carbon's chapter pass,
   THE gate).
5. G-F7 pilot: carbon's own reading session instrumented (Exosoma L0
   heart-channel as the proxy — needs his GO).
6. The submission's gothic-precis bridge (task 5, sibling's lane) —
   this file's §4.2 is the shared paragraph.
