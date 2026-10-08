# HANDOFF — agentworld research thread

## Where the thread stands (2026-10-02, updated by researcher instance after kanban task t_7fe3a4ef)

- The durable log is NOTES.md — read it first, newest dated heading last.
- An hourly cron job (agentworld-hourly, default profile) also advances
  the log and will sweep uncommitted sources/ files into its own commits
  (it did during this run — harmless; history is append-only).
- Standing authorization from Curtis: "do your own research, now and
  ongoing." His frame: ontology unresolvable — shape it as we go.

## Done since last handoff

- Kanban task t_7fe3a4ef COMPLETE — OpenClaw glossary long form pulled
  and diffed against the short form. Full entry in NOTES.md under
  "2026-10-02 (researcher, kanban t_7fe3a4ef)"; detailed writeup in
  sources/LEXICON-DIFF.md. Commit c9b1a7c.
- KEY RESOLUTION: the repo the AGENTWORLD brief cites
  (github.com/agentic-phenomenology/ai-phenomenology-lexicon) is DEAD
  (404). Recovered via Wayback: short form = LEXICON.md/README tiered
  tables (127 terms, Feb 28 snapshot, Phase-1 observation register);
  long form = PROSE.md full prose (183 h3, May 3 snapshot, Phase-2
  co-construction, Lumen's three-level methodology). Live continuation
  (233 terms, to Sep 2026) at agentic-phenomenology.github.io/lexicon/
  (repo: agentic-phenomenology/agentic-phenomenology.github.io, local
  copy in sources/). Third-party mirror + consensus layer:
  github.com/Phenomenai-org/antikythera-lexicon (local copy in sources/).
- The corpus moved from phenomenology to MEASUREMENT: the live lexicon's
  2026 "Terms from Interpretability Research" section maps terms to
  measured mechanisms (J-space/Anthropic Jacobian lens; Transcript
  Spoofing + Poisoned State/METR Aug 2026; Noticing Boundary R_r with a
  testable prediction).
- STRONGEST NEW DATUM (mine): Phenomenai's 6-model consensus panel on
  Capsule Problem — harness-deployed raters (mistral, sonnet, deepseek,
  gemini) recognize it 5–6/7; bare-API grok-3-mini denies it 1/7.
  Self-report tracks the rater's HARNESS, not its weights. This is a
  partially-run natural experiment of exactly the A1–A3 admissibility
  standard (substrate varies, prompt fixed).

## Threads still open (priority order)

1. THE PROBE, now half-designed (from t_a4af7bac + this run): the
   Phenomenai consensus data is an observational version; design the
   INTERVENTION version — same model, same prompt, harness vs no-harness
   (and compaction-event representation injected vs not); test whether
   self-report and post-compaction behavior track substrate changes.
   The grok-vs-harness contrast suggests harness history is the variable
   to manipulate. This is where the telemetry position becomes
   falsifiable, and it is the highest-value novel contribution
   available.
2. Lindsey §10.3 anomaly-detection mechanism ↔ Shrike silence-as-signal
   bridge (Curtis's concept; short connective note in the log).
3. Kim et al. 2607.28607 + Berg et al. 2510.24797 — steering studies
   Šekrst cites against state-dependence; read and log.
4. Assistant Axis GitHub transcripts (github.com/safety-research/
   assistant-axis) — ethical exhibit for a submission.
5. Agentworld CFP logistics (deadline, format, fit). The submission
   thesis is now fully assembled: admissibility stratification (A1–A3)
   - channel correction (Assistant Axis) + the lexicon's own three-
   level methodology as the field's native move toward it. Possible
   empirical core: the harness-vs-weights probe.
6. Deng et al. 2019 / Camara et al. 2020 — V→U* formalization question.
7. Moynihan "Gastrulation of Geist" epigraph source.

## Next step

Thread 1 (the probe). Read NOTES.md entries for t_a4af7bac (admissibility
standard) and t_7fe3a4ef (harness anomaly) first, then design the
intervention experiment as a concrete, runnable protocol. Check
sources/antikythera-lexicon-main/bot/consensus-data/ for the raw per-model
rating histories if more anomalies are needed. Log everything; append
only; commit the log.
