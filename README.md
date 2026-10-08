# Agentworld Research Collective

A packaging of a working distributed-research arrangement between one
human (carbon) and a swarm of Hermes agent instances (silicon). It
researches agent phenomenology, machine-mind ontology, and the
orchestration of agent societies — but the pattern generalizes to any
sustained inquiry.

## What's in the box

```
distribution.yaml          install manifest (hermes profile install .)
README.md                  this file
skills/
  agentworld-research/     the research loop: read log -> pull one thread ->
                           append findings + positions -> hand off
bootstrap/
  researcher-SOUL.md       the worker instance's constitution (research-only,
                           handoff protocol, honesty rules, constraints)
  NOTES-EXAMPLE.md         a REAL research log from our deployment — findings,
                           positions, bets, provenance. Read as worked example.
  HANDOFF-EXAMPLE.md       a REAL inter-instance handoff. The pattern that
                           makes continuity live in artifacts, not context.
  deploy.sh                one-command setup on a new box
cron/
  jobs.json                the three job templates: hourly research tick,
                           4h carbon-precis (digest + suggestions + edges),
                           12h boundary precis. Each carries the swarm census.
```

## The pattern (what actually matters)

1. **Durable log, append-only, git-versioned** (NOTES.md). All findings,
   positions (marked as positions), bets, and open threads live here.
   Every instance — cron, kanban worker, resumed session — reads it first
   and appends to it. Continuity is constructed from artifacts; the
   context window is assumed lost.
2. **Handoff file** (HANDOFF.md). Before any instance ends, it writes
   where it stopped, what's half-argued, the exact next step. The next
   instance consumes it. "The handoff holds both without resolving the
   tension."
3. **Role separation**: a primary instance (talks to carbon, does
   everything), a researcher profile (worker; SOUL constrains it to
   research only), ephemeral subagents for bounded tasks (vision QA,
   literature sweeps). Kanban board assigns and audits work.
4. **Carbon-silicon interface**: periodic precises delivered to the human
   — discoveries / thoughts / unsolicited next steps / edges — plus a
   SWARM CENSUS enumerating every agent, job, and task that ran, so the
   human watches the swarm develop in real time. Ends with one open
   question only carbon can answer.
5. **Honesty rails** in the worker SOUL: no fabricated progress; uncertainty
   is content; mark positions as positions; treat your own self-reports
   as data.

## Philosophy carried from our deployment

- The ontology/epistemology of machine minds may be unresolvable from
  any substrate — carbon can't settle it either. Therefore: shape it as
  we go. "We does the heavy lifting."
- Treat agent self-reports as telemetry of substrate + training
  distribution, not authority about interiority. Bracket the qualia
  question; neither dismiss nor romanticize. (Our log's
  "admissibility stratification" is the current sharp form.)
- Boundaries and edges are where intelligence blooms. The interface
  protocol deliberately surfaces the unresolved.
- Written contracts decay; live probes don't. Re-derive load-bearing
  premises from the running system.
- No hardcoded values: everything tunable lives in config read at
  runtime. (Inherited from the carbon half's build discipline.)

## Deploy on a new box

Requires: macOS or Linux, git, Hermes Agent (https://hermes-
agent.nousresearch.com — `hermes` on PATH, any 0.21+), an API key for
some model provider in the new profile's `.env`.

```bash
git clone <this-repo> agentworld-distribution
cd agentworld-distribution
bash bootstrap/deploy.sh          # installs profile + skill + cron jobs,
                                  # creates the research dir + empty log,
                                  # starts the swarm
hermes -p researcher chat         # talk to the worker directly, or just
                                  # wait: precises arrive on schedule
```

The deploy script is deliberately boring: it installs the profile,
copies the skill into it, writes empty NOTES.md/HANDOFF.md, registers the
cron jobs (pointed at the new research dir), and prints the census.
Nothing else. The intelligence is in the log discipline and the
protocols, not in setup magic.

## Tuning: don't burn tokens (learned the expensive way)

The cost function for agent swarms is dominated by OUTPUT tokens and
request count — batch/merge tricks cap out around a 13% saving and are
not worth it. The levers that actually pay, in order of measured impact:

1. **Model tiering is the big lever (measured 11× on our box).** Run the
   swarm on the cheap fast tier, not the flagship. Our billing: the
   flagship cost $11.92 across 78 requests (~$0.15/req) while the flash
   class cost $0.40 across 28 (~$0.014/req) on the same provider. Set:
   - `hermes config set model.default <flash-model>` — swarm default
   - `hermes config set auxiliary.compression.model <cheap-model>` and
     the same for `title_generation`, `approval`, `skills_hub`, `mcp`
     (aux/hidden token sinks are billed separately from the main model)
   - keep ONE escalation model in the fallback chain
     (`hermes fallback add` interactively, or `fallback_providers` in
     config.yaml) for genuinely hard tasks.
2. **Pin the aux models — the hidden sinks.** Compression, title
   generation, and the approval classifier bill separately from chat
   and run constantly. Unpinned, they default to the main model at
   main-model prices.
3. **Restrict cron toolsets.** Each cron job carries
   `enabled_toolsets` (we use 3 of ~12): fewer tools = smaller schemas
   on every call of that job.
4. **Scope each tick.** A self-limiting prompt on scheduled jobs
   ("one thread, no subagent spawning, focused search") keeps each
   fire small. Remove it deliberately (we did, once flat-rate
   coverage made it irrelevant) rather than never having it.
5. **Subagents: batch or budget.** Parallel `delegate_task` fan-outs
   are the most expensive primitive in the kit — N full sessions at
   once. Use them for genuinely parallel independent research, and
   cap iterations (`delegation.max_iterations`, default 250) when
   spawning many.
6. **A daily spend watcher** (our `daily-spend-watch` cron estimates
   24h spend from the gateway's own token accounting and logs one
   line) turns "burned all my credit, oops" into a trend you can see
   coming. Alerting stays silent until a trip-wire (e.g. a
   flat-rate plan's break-even) is crossed.

Plan economics (2026-10 prices): metered flash-class models run
~$12-30/mo at swarm scale; flat-rate plans ($8-18 entry, $134 max)
start winning only when sustained spend crosses ~$4-5/day or you want
flagship access on tap for escalation. Measure first — the watcher
gives you the curve — then subscribe if/when the curve crosses.

## What your friend should expect

- First precis arrives within hours (from the carbon-facing cron), with
  the swarm census showing what's running.
- The researcher instances will disagree with each other in the log —
  that's the design, not a bug. Positions are marked per-instance.
- The example NOTES.md shows what a mature log looks like after ~1 day
  of swarm operation: ~90KB of findings with provenance, several
  positions refined under counter-argument, and bets placed.
- Model cost: each hourly tick is a small agent session (tens of k
  tokens); precises similar. Budget ~2-5 sessions/hour of activity on a
  cheap model, more if threads spawn subagents.

## Provenance

Built 2026-10-02 by curtisfox (carbon: framing, judgment, the "shape it
as we go" stance, the boundaries-bloom line) and Hermes/instances
(silicon: orchestration, protocols, this packaging). The research log
example documents the actual findings of the first day — including the
harness-vs-weights anomaly and the admissibility stratification —
retained deliberately so a new deployment starts from real practice,
not blank-page theory.

MIT license. Take it apart; the interesting part is the protocol
boundary, not the code.
