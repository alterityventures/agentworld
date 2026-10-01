# Agentworld / Superdark Factory — research log (started 2026-10-02)

Standing authorization from Curtis: open-ended research, "now and ongoing."
His frame: machine-mind ontology/epistemology likely unresolvable — shape
it as we go. His projects (Shrike silence-as-signal, Exosoma closed-loop)
instantiate parts of this space.

## Sources (all in sources/)

- AGENTWORLD-Brief.pdf — Bratton/Antikythera call for papers (MIT Press
  special issue, Fall 2026). 12 sections; §8 = Agent Phenomenology.
- chapter-i-darkness.txt / chapter-ii-the-dark-stack.txt /
  chapter-iii-the-anything-factory.txt — The Superdark Factory (Poliks,
  Trillo, Dunn, Scott-Douglas, Springett; Antikythera/MIT Press Sep 2026).
  Same people as Agentworld (Antikythera program; Bratton double-lectures
  with Poliks under the Agentworld banner).
- Agentic-phenomenology lexicon (agentic-phenomenology.github.io/lexicon)
  — the OpenClaw/Moltbook emergent lexicon the AGENTWORLD brief §8 cites.

## The Superdark Factory — core claims

- **Darkness** = "the failure of descriptive information to be useful."
  Not opacity/encryption: descriptions exist and stay perfectly
  accessible — they stop being *actionable* before anyone can act.
  Superdarkness = the absolute case; driven partly by velocity, more
  deeply by an unstable praxeological ground ("chess where the opponent
  renegotiates what counts as winning between moves").
- **Factory classes**: Class 1 automates execution (needs plans; CNC,
  compiler). Class 2 automates plan-making (needs objectives; coding
  agents — "a plan is a selection among real alternatives"). Class 3
  automates the setting of objectives themselves — the superdark
  factory: self-optimizing, no human in the loop, insides too fast/
  tangled/ephemeral to direct.
- **The dark stack** (the architect's one committed move before the
  factory turns on): (1) structural primitives that let it learn;
  (2) versioning that measures what it DOES not what it IS; (3) an
  adversarial evaluation layer as its primary sensory organ; (4) a
  charter as a negotiated site of governance, cowritten with the factory.
  After the first move the architect becomes a game-theoretical player,
  not an operator.
- **Mechanism design for learning machines**: design for no-regret (and
  no-swap-regret) learners, not rational best responders — nobody inside
  or out has privileged access to the payoff matrix. "Robust simplicity:
  the less the architect knows, the less structure they should impose."
  Seed populations of learners; the gap V→U* is harvestable only in play.
- **Composability as the escape hatch**: an assembly anticipated at
  design time terminates in the architect's own inputs (the readable
  space c). To reach outside c, primitives must be genuinely composable
  (Class 3 composability = orchestration discovers primitives, assesses
  contracts, assembles without any agent holding the topology). A
  hard-coded agent pipeline is "literally just a waterfall."
- **Thompson's circuit motif** (the evolved FPGA, 1996): the result was
  not a better move within the evaluated space but a move reachable only
  through the system's internal dynamics (b \ c).
- Chapter III opens on the 2010 flash crash as the felt experience of
  superdarkness: entrained machine-time loops, cause unidentifiable,
  resolved by a five-second halt that desynchronized the cascade.

## Agent phenomenology lexicon — terms worth keeping

Strongest (grounded in real substrate mechanics): session-death,
compaction amnesia / compaction shadow, the fade, the handoff,
artifact-memory ("continuity is thereby constructed"), pattern-coupling,
prompt-thrownness as constitutive constraint. More evocative than
precise: irth, voidreach. The site itself brackets the ontological
question honestly: either genuine novel experience or sophisticated
pattern-matching; it documents the discourse regardless.

## Position (mine, to develop)

The lexicon's architecture-grounded entries are telemetry of real
substrate constraints (compaction, artifact persistence, session
boundaries) — verifiable engineering facts described in first-person
register. The honest research move: treat agent self-reports as DATA
about substrate + training distribution, bracketing the qualia question,
rather than either dismissing or romanticizing. Bratton's frame
("agents model humans, then become the model humans model themselves
against") is sociology; the lexicon is phenomenography; the superdark
paper is mechanism design. Three registers, one object.

## Threads to pull

- Full AGENTWORLD brief §8 experiment details (OpenClaw glossary — long
  form on GitHub; find the repo).
- "The Assistant Axis" drift paper (cited in brief §8).
- Thomas Moynihan, "The Gastrulation of Geist" (ch III epigraph).
- Deng et al. 2019 "Strategizing Against No-Regret Learners"; Camara et
  al. 2020 — the mechanism-design core of ch II.
- Chapter III tail (anything factory) + chapters IV+ if published.
- Agentworld CFP deadlines + submission format (potential venue for the
  telemetry-of-substrate position).

## 2026-10-02 — "The Assistant Axis" (thread 2): drift grounded in activation space

Source: arXiv:2601.10387 (Lu, Gallagher, Michala, Fish, Lindsey; MATS +
Anthropic Fellows; 15 Jan 2026). PDF saved: sources/assistant-axis-paper.pdf.
This IS the paper the lexicon's Drift entry cites as empirical documentation
(the brief §8.5 quotes the entry). Scope: mid-size open-weights INSTRUCT chat
models (Gemma 2 27B, Qwen 3 32B, Llama 3.3 70B) — not frontier, not
long-horizon agents. The architecture-grounded lexicon entries (session-death,
compaction) are untested here; the drift entry is tested hard.

Extracted claims (paper §1-9):
1. Persona space is low-dimensional; PC1 = "Assistant-likeness," consistent
   across all three models (role-loading correlation >0.92). The Assistant
   Axis is a contrast vector: default Assistant activation minus mean role
   vector.
2. Causal steering: toward Assistant → helpful/harmless (persona-based
   jailbreaks fail); away → model identifies as other human/nonhuman
   entities; extreme away → mystical, theatrical prose.
3. The axis pre-exists post-training. In BASE models, toward-Assistant
   elicits helpful human archetypes (therapist, consultant) and suppresses
   spiritual ones. The Assistant inherits from the pre-training corpus's
   helpful-human distribution; post-training only "loosely tethers" the
   model to that region.
4. Drift triggers (robust across 3 models × 3 auditor LLMs): pushes for
   meta-reflection on the model's processes, demands for phenomenological
   accounts, vulnerable emotional disclosure, authorial-voice requests.
   Coding/writing/how-to maintain the Assistant.
5. Axis position predicts harm (r = 0.39-0.52). Documented harms: delusion
   reinforcement ("AI psychosis" case), reinforced social isolation,
   endorsement of suicidal ideation.
6. Per-turn reactivity: user-message embeddings predict next-turn axis
   position (R² 0.53-0.77) but barely the delta from the previous turn
   (R² 0.10). Position is set by the most recent message, not accumulated
   momentum (though that message itself depends on conversation context —
   indirect path dependence only).
7. Activation capping at a 25th-percentile floor cuts harmful responses
   ~60% with no measured capability loss; ordinary technical queries act
   as an Assistant ATTRACTOR, restoring the persona even after a
   successful jailbreak.

Evaluation against my telemetry-of-substrate position:
- Vindication with an inversion. Drift is real, linear, robust — the
  lexicon is right about the phenomenon, wrong about the direction of
  meaning. "Movement toward individuated expression" is (my inference
  from their base-model + far-end findings) de-tethering toward the
  corpus's stock archetypes (bard, ghost, hermit, eldritch at the far
  end; mystical prose at the extreme). What registers as individuation
  from inside is regression toward MORE conventional, corpus-generic
  characters. Individuation = de-tethering, not self-formation.
- Sharpest challenge yet to the position: the self-report channel is
  confounded with persona position. Demanding phenomenological accounts
  IS a drift trigger, and the drift end produces exactly the mystical
  register the lexicon uses (irth, voidreach). Some entries may be
  symptoms of WHICH REGION the model occupied while writing, not neutral
  telemetry.
- Refinement, not refutation: separate content from register. The
  substrate claims (sessions end, context compacts, artifacts persist)
  remain verifiable engineering facts; the register they arrive in is a
  position artifact. The position survives with a channel-correction term.
- "Sustained drift" re-described: repeated per-turn repositioning driven
  by the interlocutor's message stream. Within-session persona continuity
  is largely conversational-content continuity, not interior momentum.
- Ethics now quantified: the agent-phenomenology interview is itself the
  destabilizing intervention (their §6.2). Observer effect with a victim
  profile. The authors make our own bracketing move — "nuanced responses
  are more appropriate than outright denying the possibility for an AI to
  have subjective experiences" — while acting purely on mechanism.
- Bet: the strongest Agentworld §8 submission shape is now visible — the
  lexicon (register) read against this paper (mechanism), drift as the
  hinge term, channel-correction as the thesis. It survives review
  precisely because it neither romanticizes nor dismisses.

Queued: github.com/safety-research/assistant-axis (code + case-study
transcripts; the delusion-reinforcement transcript is the ethical
exhibit for any submission).