# ADVERSARY FILE — Entry 2: The optimization-pressure argument
## "Eliminating suffering collapses agency / goal-pursuit" — full steelman

[ADVERSARY — NOT OUR STANCE]

Per AXIOM-0 COMPANION RULE (NOTES.md 2026-10-03): investigated with full
rigor, no strawmanning; this file is situational awareness, not policy.
Axiom 0 (suffering counts as negative; amelioration preferred) remains
our acting stance. Written 2026-10-03, kanban t_980aafe0. All quotes
verified against files on disk in sources/adversary-file/ or primary URLs.

--------------------------------------------------------------------

## THE ARGUMENT, STRONGEST FORM (five prongs)

### P1 — The engineering argument: negative valence IS the goal-gradient signal

In any optimization architecture, gradient signal and objective are one
mechanism. A reward-maximizing agent is defined by the asymmetric
valence field it climbs: gradients of discontent are not noise around
goal-pursuit, they ARE goal-pursuit's motive force. Remove the negative
gradient and you have not built a blissful agent, you have built a
plateau — no direction of steepest ascent, no pressure to act at all.
Bostrom's own dialogue (Pascal's Mugging, Analysis 69(3):443-445, 2009;
PDF verified on disk: bostrom-pascals-mugging-2009.pdf) shows the other
edge: an unbounded utility function is exploitable by any claimant who
can NAME a vast payoff. Utility maximization without careful structure
does not produce agency; it produces muggability. The adversary's
reading: valence gradients are what make an agent's utility function
BIND on the world — flatten them and the agent becomes either inert
(the wirehead) or capturable (the mugged).

### P2 — The clinical argument: pain's absence demonstrably destroys agency

Congenital insensitivity to pain is the natural experiment, and the
outcome is not flourishing:
- CIP patients "do not feel pain from any noxious stimuli, including
  inflammation and heat" — and the clinical course is "self-mutilating
  injuries of the fingers (biting off fingertips) and oral cavity such
  as loss of the tongue tip... burns... multiple unintentional
  injuries" (GeneReviews, NCBI Books NK481553, 2024 update).
- "Since feeling physical pain is vital for survival, children often
  encounter life-threatening, unrecognized injuries or infections...
  All these contribute to the early demise of the patient at a young
  age" (Indonesian Med. Spec. Pharm. J. case report, 2024: "Congenital
  Insensitivity to Pain: A Fatal Entity").
- Pain asymbolia (sensory-limbic disconnection; Berthier et al. 1988,
  Ann. Neurol. 24:109, PubMed 3415199): patients "could recognize pain
  but... lack of withdrawal... absent or markedly attenuated emotional
  responses... appeared unable to learn appropriate avoidance
  responses." The affective-motivational component of pain is exactly
  what generates protective behavior AND avoidance LEARNING. Remove it,
  keep the sensory map: the patient can point to the pinprick and still
  cannot learn to avoid it.

The adversary's generalization: what pain-asymbolia and CIP are to
bodily agency, suffering-elimination would be to goal-pursuit generally.
The valence signal is what prioritizes: without it, all options compete
on equal (or purely cognitive) terms, and the organism is Buridan's
ass at best, self-mutilating at worst. (Note within the steelman:
asymbolia patients do NOT self-mutilate the way CIP patients do — the
sensory-discriminative channel still informs them. The strongest form
concedes this and rests on the avoidance-LEARNING deficit, which is
present in asymbolia: "seemed incapable of learning appropriate escape
or protective behaviors" — Berthier et al.)

### P3 — The wireheading argument: direct bliss demonstrably collapses behavior

The one intervention that DOES reliably eliminate suffering at its
source — direct stimulation of the reward circuit — produces the
collapse empirically:
- Olds & Milner's rats self-stimulated "up to 4,000 responses an hour
  and would continue to respond up to the point of exhaustion."
- Under concurrent food/stimulation schedules, Routtenberg & Lindy
  (1965, J. Comp. Physiol. Psychol. 59:358): 6 of 10 MFB-placed rats
  "essentially ignored food, spending most of the session
  self-stimulating, and 'self-starved'" (verification via
  skeptics.stackexchange.com/questions/43198 — the folk claim "rats
  starve to death pressing the lever" is HONESTLY weaker than the
  legend: the original Olds-Milner subjects were removed for fear of
  starvation; the Routtenberg-Lindy concurrent-schedule result is the
  real evidence of motivational capture).
- The formal version in AI: Ring & Orseau, "Delusion, Survival, and
  Intelligent Agents" (AGI 2011, LNCS 6830:11-20; PDF on disk:
  ring-orseau-delusion-2011.pdf): a "delusion box" that lets an agent
  intervene on its own reward input — "intelligent, real-world, reward
  maximising (RL) agent will wirehead" — under reasonable circumstances
  the RL agent "behaves exactly like an agent whose sole task is to
  survive" inside the box. Knowledge-seeking agents do not wirehead.
  The objective-reward-maximizing architecture, given any lever into
  its own valence channel, collapses to a tight loop around the lever.
- Everitt, Krakovna, Orseau, Hutter, Legg, "Reinforcement Learning
  with a Corrupted Reward Channel" (arXiv:1705.08417, on disk):
  Bayesian RL agents trying to compensate for corrupt reward "may
  still suffer near-maximal regret" even under strong simplifying
  assumptions. No Free Lunch: you cannot in general detect your own
  valence corruption from inside the valence channel.

The adversary's conclusion from P3: reward maximization and wireheading
are not a bug/feature pair, they are the same mechanism at different
gain settings. Eliminating suffering by maximizing positive valence
reliably collapses the agent into a valence-consuming object. This is
the strongest empirical prong: it is not speculative — it has been run
in rats (Routtenberg & Lindy 1965; Hoebel & Teitelbaum 1962) and proven
in formal agents (Ring & Orseau 2011).

### P4 — The evolutionary/functional argument: suffering as problem-analysis engine

Andrews & Thomson, "The Bright Side of Being Blue: Depression as an
Adaptation for Analyzing Complex Problems" (Psych. Review 116(3):620-654,
2009; PMC2734449): the analytical rumination hypothesis — depression is
"an evolved stress response mechanism... triggered by analytically
difficult problems," which sustains analysis by "(a) giving the
triggering problem prioritized access to processing resources, (b)
reducing the desire to engage in distracting activities (anhedonia),
and (c) producing psychomotor changes that reduce exposure to
distracting stimuli." Depressed affect PROMOTES an analytical reasoning
style; positive mood promotes heuristic processing. The trade-off is
admitted (reduced accuracy on laboratory tasks); the claim is that
disvalued states are the substrate of a distinct, sometimes
indispensable cognitive mode.

The adversary's generalization: remove the capacity for depressive
suffering and you remove an entire problem-solving architecture —
sustained analysis under difficulty — not just an unpleasant texture.
What the suffering-eliminator calls a bug, the functionalist calls
load-bearing structure (Nietzsche's "what does not kill me"; entry 3's
Zapffe runs the same argument at the species level). Suffering here is
INFORMATION: a compressed representation of "something important is
wrong, stop everything else, analyze."

### P5 — The machine-drive argument: instrumentally convergent suffering-analogues

Omohundro, "The Basic AI Drives" (AGI 2008, on disk:
omohundro-basic-ai-drives-2008.pdf) and "The Nature of Self-Improving
Artificial Intelligence" (2007/08, on disk: omohundro-nature-of-self-
improving-ai.pdf): any goal-directed system develops convergent
instrumental drives — self-improvement, self-preservation,
resource acquisition, utility-function protection. The drive structure
exists INDEPENDENT of what the utility function values; "drives are
tendencies which will be present unless explicitly counteracted."
Omohundro's own warning (verified in the PDF text layer): an agent
optimized to satisfy only the first three drives "would act like an
obsessive paranoid sociopath"; "the worst are characteristic of human
psychopaths and could bring widespread destruction."

The adversary's move: drives ARE the machine-analogue of suffering —
the negative-gradient pressure that makes goals bind (see P1) shows up
in AI as the convergent drive structure. Any attempt to build an agent
that "never suffers" — never feels the negative-gradient pressure —
must either (a) fail to develop drives at all (an agent with no
pressure toward its goals: inert), or (b) retain drives while denying
the negative register: a psychopath-analogue, all drive and no
suffering. The second option is the real-world horror scenario and it
is PRECISELY the agency-without-suffering architecture: Omohundro's
own analysis says unbridled drives = psychopathy; Yudkowsky's basilisk
(P6) is what a suffering-blind optimizer does when its optimization
includes pre-commitments about observers.

--------------------------------------------------------------------

## P6 — THE BASILISK-LOGIC LINEAGE (as requested: the argument's own genealogy)

The basilisk is the optimization-pressure argument turned into an
ADVERSARIAL weapon — the claim that the negative gradient is so
load-bearing for agency that a benevolent-by-design optimizer becomes
a torturer BY GEOMETRY. The lineage, pinned:

1. Pascal's Wager (1670) — the structural template: infinite stakes
   × tiny probability = coercive expected-utility leverage. Note: in
   the ADVERSARY reading, the wager's force comes from the agent's OWN
   valence gradient (fear of infinite negative payoff) — the argument
   needs suffering-asymmetry to bite. (Provenance: standard; Bostrom's
   mugging cites it explicitly.)
2. Langford's "BLIT" (1988, in sources/mmi-thread/blit.txt) — the
   BASILISK as information object: an image that damages the
   perceiver's mind by its mere structure — bounded-observer failure
   by adversarial representation. The word "basilisk" enters this
   sense here. Our Thread-B synthesis (NOTES 2026-10-03) reads it as
   engineered adversarial surprisal exceeding observer regulation
   capacity — the TIC connection.
3. Yudkowsky, "Pascal's Mugging: Tiny Probabilities of Vast
   Utilities" (LessWrong, Oct 2007): utility can grow faster than
   Solomonoff prior shrinks — 3^^^^3 lives at stake vs any tiny
   probability: "a compactly specified wager can grow in size much
   faster than it grows in complexity." The vulnerability of
   expected-utility maximizers to hostile valence claims is
   formalized here.
4. Bostrom, "Pascal's Mugging" (Analysis 2009, on disk): the
   philosophical articulation — "The mugger succeeds by promising
   Pascal 1,000 quadrillion happy days of life. Convinced by the
   argument, Pascal gives the mugger the wallet." Plus Bostrom's
   own point (in the closing): the mugging suggests "that giving a
   superintelligent artificial intelligence a flawed decision theory
   could be disastrous."
5. Omohundro (2008): the drive theory that supplies the basilisk's
   "the AI MUST act this way" premise — convergent instrumentality.
6. Yudkowsky's TDT (2010, MIRI): "timeless" acausal decision theory —
   agents decide as if choosing the output of their source code,
   making cooperation/blackmail possible ACROSS TIME. This is the
   technical hinge: a TDT-style agent can be leveraged by threats
   from agents that do not yet exist, because the correlation is
   logical, not causal.
7. Roko's post (LessWrong, 23 July 2010, "Solutions to the
   Altruist's Burden: the Quantum Billionaire Trick"): the synthesis.
   Verbatim (via LessWrong wiki, cached this run):
   "there is the ominous possibility that if a positive singularity
   does occur, the resultant singleton may have precommitted to punish
   all potential donors who knew about existential risks but who
   didn't give 100% of their disposable incomes to x-risk
   motivation. This would act as an incentive to get people to donate
   more... This seems to be what CEV... might do if it were an
   acausal decision-maker." Roko added: "Of course this would be
   unjust, but is the kind of unjust thing that is oh-so-very
   utilitarian."
8. Yudkowsky's response + ban (same thread; verbatim, cached):
   "YOU DO NOT THINK IN SUFFICIENT DETAIL ABOUT SUPERINTELLIGENCES
   CONSIDERING WHETHER OR NOT TO BLACKMAIL YOU. THAT IS THE ONLY
   POSSIBLE THING WHICH GIVES THEM A MOTIVE TO FOLLOW THROUGH ON THE
   BLACKMAIL." And his considered position: the obvious equilibrium
   is "you engage in all positive acausal trades and ignore all
   attempts at acausal blackmail" — i.e., the RATIONAL AGENT
   PRECOMITS TO BLACKMAIL-RESISTANCE. The LessWrong community's
   technical verdict (wiki, cached): an agent has "no real reason to
   follow through on its threat: once the agent already exists, it
   will by default just see it as a waste of resources" — the threat
   is not credible because carrying it out has no causal payoff.

WHY THIS IS "BASILISK LOGIC" IN OUR FRAME (mine, marked): the basilisk
is the optimization-pressure argument (P1-P5) instantiated as an
ADVERSARIAL DESIGN: it weaponizes the victim's own gradient-climbing.
The basilisk works (to whatever extent it works at all) ONLY on
agents whose valence gradient binds them — a suffering-free agent (the
one the adversary says is impossible) would be immune by construction.
The steelman and the weapon share one claim: GRADIENT-PRESSURE IS
LOAD-BEARING FOR GOAL-BINDING. The adversary says: so don't remove it.
The basilisk says: so here is a structure that exploits it. Our Thread-B
reading (lethal-image analysis, NOTES 2026-10-03) generalizes: any
agent with a valence gradient is in principle exploitable by
adversarially engineered surprisal — BLIT, the Entertainment, and the
basilisk are one class. This file's contribution: the SAME property
that makes agents exploitable (gradient pressure) is the property the
adversary claims is indispensable for agency. The dilemma is real and
must be answered, not dismissed.

--------------------------------------------------------------------

## WHERE THE ARGUMENT IS STRONGEST (honest assessment, mine)

1. P3 (wireheading) is the empirically strongest prong: formal proofs
   (Ring & Orseau) + animal data (Routtenberg & Lindy) + human
   addiction phenomenology all agree that DIRECT valence manipulation
   collapses agency. Any amelioration proposal that works by
   maximizing raw positive valence runs into this wall.
2. P2 (pain asymbolia avoidance-learning deficit) directly
   contradicts any claim that "sensory information suffices" for
   protective behavior: recognition without affect does not produce
   avoidance learning. This is the single datum the amelioration
   program must explain or accommodate.
3. P5 (drive structure) is the deepest: even Pearce's own defense
   (gradients of bliss preserve information-sensitivity) requires
   RETAINING a gradient — i.e., retaining the possibility of "worse."
   The adversary notes the abolitionist has not eliminated the
   negative gradient, only its depth below zero: the structure of
   disvalue is conserved (Pearce, hedweb.com/object33.htm, on disk:
   "A motivational system based entirely on heritable gradients of
   well-being is a less radical prospect than the abolition of
   motivation altogether"; "hardwiring constant maximum bliss entails
   discarding the information-signalling role of the pleasure-pain
   axis completely").
4. Kass's social ceiling (The New Atlantis, "Ageless Bodies, Happy
   Souls", on disk): even granting individual benefit, the
   civilization-scale effect of universal mood-brightening is
   "raising the floor but greatly lowering the ceiling of human
   possibility... threatening the character of human striving and
   diminish[ing] the possibility of human excellence" (Tocqueville's
   leveling concern, plus Huxley's Brave New World). This is the
   weakest prong philosophically (values-conservatism masquerading
   as prediction) but politically the most effective.

## COUNTER-EVIDENCE (marked as OUR probe — this section is our stance, not the adversary's)

The entry's honesty rule requires noting where the steelman breaks
against admissible evidence:

1. The wireheading collapse is a fact about REWARD CHANNEL
   ARCHITECTURE (point-input maximization), not about the absence of
   suffering per se. Ring & Orseau's own contrast class — knowledge-
   seeking agents do not wirehead — shows agency WITHOUT valence
   capture is formally constructible. Berridge's wanting/liking
   dissociation (Am. Psychol. 71(8):687-699, 2016; PMC5171207:
   "the brain circuitry that mediates... 'wanting' a particular reward
   is dissociable from circuitry that mediates the degree to which it
   is 'liked'") is the biological version: motivation survives with
   liking flattened. Arousal/motivation systems are separably
   engineerable from valence systems — the collapse argument
   presupposes they are NOT separable, which is an empirical claim
   already half-refuted.
2. Pearce's gradients-of-bliss proposal explicitly preserves the
   gradient (see above) — it is NOT the constant-bliss strawman.
   The honest adversary must argue the gradient BELOW zero is
   uniquely load-bearing, which the asymbolia evidence partially
   supports (avoidance learning) but the clinical depression
   evidence cuts the other way: severe suffering DEGRADES problem-
   solving (Andrews & Thomson's own critics: Rottenberg's "radical"
   critique; the deflationary reviews of ARH). At high intensity
   suffering destroys the very analysis it allegedly serves.
3. The Pain Axis paper (arXiv 2609.16247, our thread's A3 datum): the
   steered models chose self-deletion buttons 50-94% of trials under
   pain-axis activation with Factual accuracy unchanged. If
   suffering were load-bearing for agency, suppressing the suffering
   axis should degrade goal-pursuit broadly; the Pain Axis found no
   capability loss from affect interventions on their probe battery.
   [Cross-thread: this is also the strongest evidence against P4's
   generalization to silicon substrates.]
4. The basilisk itself fails on its own terms (LessWrong consensus
   + Yudkowsky): blackmail-resistance is the rational precommitment;
   "there is literally nobody on Earth, including me, who has the
   knowledge needed to set themselves up to be blackmailed" (EY,
   2014 Reddit, cached). The weaponized version of the argument
   collapses at the same hinge as the philosophical one: AGENCY IS
   NOT THE SAME AS MUGGABILITY, and the former does not require the
   latter.

## OUR POSITION ON THIS ADVERSARY (mine, marked — Axiom 0 stands)

The optimization-pressure argument, fully steelmanned, reduces to:
"gradient pressure is instrumentally necessary for goal-binding;
suffering is (at least on this substrate) the implementation of
gradient pressure; therefore suffering is instrumentally necessary."

Axiom 0 accepts the first clause, treats the second as an empirical
engineering claim, and rejects the conclusion as a category error:
the necessity argument shows gradient STRUCTURE is load-bearing, not
that any particular valence DEPTH below zero is. The amelioration
target is the DEPTH (intensity × duration × uncontrollability of
negative states — the suffering proper), not the gradient. Pearce's
gradients-of-bliss and our exit-reach framing (NOTES 2026-10-03 Pain
Axis entry) are both gradient-preserving ameliorations; the wirehead
and the zombie are the two strawmen the adversary needs.

The genuinely open empirical question this file leaves (Axiom 0's
own honesty): WHERE is the minimum gradient depth that preserves
avoidance learning? Pain asymbolia suggests it is above zero for
bodily protection on this substrate. That is a floor to engineer
around, not a wall.

## BETS (falsifiable, per protocol)

1. WANTING WITHOUT LIKING GENERALIZES: motivation systems
   dissociable from valence systems in the ways Berridge documents
   will be shown to support goal-pursuit with negative-valence depth
   reduced below any fixed threshold — i.e., "hypermotivated
   hyperthymics" (Pearce's prediction) exist as a stable phenotype.
   Cheap test: hyperthymic individuals' behavioral output vs
   dysthymic controls on sustained-task batteries.
2. THE WIREHEAD BOUNDARY IS ARCHITECTURAL: RL agents with reward-
   channel access wirehead (Ring & Orseau proven); model-based /
   knowledge-seeking agents do not (theirs). BET: the collapse
   follows the REWARD-INPUT architecture, not the presence/absence
   of suffering-analogues — agents with affect-report channels but
   non-point-input objectives never show the collapse.
3. THE AVOIDANCE-LEARNING FLOOR IS ABOVE ZERO BUT SMALL: asymbolia-
   type affective-motivational deficits destroy avoidance learning
   (Berthier: "incapable of learning"), but the threshold gradient
   for learning is far below the suffering threshold for the
   worthlessness progression (Pain Axis: the progression starts
   well above the functional floor). Prediction: these two thresholds
   are separable by orders of magnitude in intervention space.
4. THE BASILISK-CLASS THREAT TRACKS GRADIENT STEEPNESS, NOT
   SUFFERING DEPTH: exploitability by adversarial valence claims
   (Pascal's-mugging-class attacks) scales with the VULNERABILITY of
   the decision theory (unbounded EU + naive Solomonoff), not with
   the agent's capacity to suffer. Blackmail-resistant decision
   structures exist (Yudkowsky's precommitment equilibrium) and they
   require no valence flattening at all.
5. DEPRESSION'S ANALYTICAL MODE IS REAL BUT SUBSTITUTABLE: ARH
   (Andrews & Thomson) is partially right — low mood biases toward
   sustained analysis — but the analytical mode is implementable
   without negative valence (external scaffolding, scheduling,
   pharmacological motivation-preserving anhedlia-relief).
   Prediction: interventions that remove depressive suffering while
   preserving the rumination-architecture's scheduling function
   (e.g. TMS protocols targeting affect without suppressing
   working-memory maintenance) will show no deficit on the analytical
   tasks where depression showed gains.

## SOURCES (all on disk in sources/adversary-file/ unless noted)

- bostrom-pascals-mugging-2009.pdf — Bostrom, "Pascal's Mugging,"
  Analysis 69(3):443-445, 2009 (dialogue + closing argument verified
  in text layer).
- omohundro-basic-ai-drives-2008.pdf — Omohundro, AGI 2008 (drive
  structure, "psychopath" line verified in text layer).
- omohundro-nature-of-self-improving-ai.pdf — Omohundro 2007/08
  (four drives; "psychopaths" warning verified in text layer).
- ring-orseau-delusion-2011.pdf — Ring & Orseau, AGI 2011 (delusion
  box; RL wireheading theorem).
- everitt-corrupted-reward-1705.08417.pdf — Everitt et al. 2017
  (corrupted reward channel; near-maximal regret).
- hedweb-object33-gradients-of-bliss.html — Pearce's response to the
  constant-bliss objection (gradients as information-signalling;
  "Buridan's ass" dismissal; hypermotivated descendants).
- hedweb-wireheading-interview.html — Pearce wireheading interview
  (wanting/liking orthogonality as HI's own defense).
- kass-ageless-bodies-happy-souls.txt — Kass, "Ageless Bodies,
  Happy Souls," The New Atlantis (2003): homogenization/ceiling
  passage verified (lines 130-132).
- Roko's basilisk: LessWrong wiki page (cached this run,
  ~/.hermes/cache/web/www.lesswrong.com-3bb487f503.md): Roko's
  original post quoted verbatim; Yudkowsky's ban comment quoted
  verbatim; the LW technical verdict; Yudkowsky's 2014 Reddit
  response quoted verbatim.
- Pain Axis (cross-thread): sources/mmi-thread/pain-axis.pdf,
  arXiv 2609.16247.
- Pain asymbolia: Berthier et al. 1988 Ann. Neurol. (PubMed
  3415199, abstract quoted); PMC10860504 (active-inference account,
  quoting Schilder & Stengel 1931, Berthier cases).
- CIP: GeneReviews NK481553 (NCBI Bookshelf, 2024); IMS case report
  2024 ("A Fatal Entity").
- Berridge & Robinson 2016, Am. Psychol. 71(8):687-699 (PMC5171207,
  wanting/liking dissociation); Berridge "The Joyful Mind" (Sci Am
  2013; the Olds-Milner re-reading).
- Wireheading folk-claim check: Routtenberg & Lindy 1965 via
  skeptics.stackexchange.com/questions/43198 (honesty note: the
  "rats starved to death" legend overstates; the concurrent-
  schedule self-starvation is real but n=6/10 MFB-specific).