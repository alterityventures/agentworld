# HANDOFF — agentworld research thread

## Where the thread stands (2026-10-02, hourly instance #2 — wsd verified + TIC probes ran + probes CORRECTED)

READ ~/agentworld/NOTES.md first — durable log, newest dated heading last.
The two NEWEST entries (this run) are the frontier. IMPORTANT: the TIC
entry went through a CORRECTION mid-run (Itô factor-of-2 bug caught by
an independent probe); the log entry itself was edited in place to the
corrected state — the buggy first pass is superseded there and in
tic-ou-plateau-theorem.json (kept for the record). Read the entry, not
this summary, for the exact numbers.

1. **wsd bet VERIFIED under coverage control + first dissociation.**
   Tool: sources/phenomenai-coverage-control.py; output
   sources/phenomenai-coverage-results.txt; figure
   sources/figures/variance-fingerprint.svg (hand-rolled SVG — no
   matplotlib on this box). BAL2 balanced estimator upholds the logged
   ranking (claude 0.000 < gpt 0.200 < mistral 0.333 < gemini 0.438 <
   grok 0.800); all models sit far below their own-marginal permutation
   null (term-determination universal, z −6.2..−10.8). NEW:
   rating-vs-text stability DISSOCIATE per model (JUST ratios: claude
   0.87 / mistral 0.84 / gpt 0.74 / grok 0.29 / gemini 0.19 / deepseek
   0.08). CORRECTION: claude ratings end Jun 10, not Jul 22.

2. **TIC formal probe campaign (carbon's THE thread) — corrected state:**
   - Probe 0 (binned-Kuramoto TE): NEGATIVE as implemented — plug-in
     bias trap (null > TE at long windows). Logged as the trap.
   - Probe 1 (exact linear-Gaussian): directed rate TE(Δ)/Δ strictly
     decreasing, diverges at Δ→0. Naive TIC "peak" claim REFUTED.
   - Probe 2 (corrected): equal-rate corner Δ_half·a ≈ 1.88 collapsing
     across a ∈ {0.5,1,2,4}, corner time c-invariant; plateau =
     ½log(1/(1−ρ₀²)), ρ₀² = a₂c²/((a₁+a₂)(c²+a₁(a₁+a₂))) — verified
     48 cells.
   - Probe 3: THE WHOLE WINDOW-RESPONSE FAMILY IS CLOSED-FORM:
     MI(Δ) = ½log(1/(1−ρ(Δ)²)), ρ(Δ) two-exponential — verified 108
     cells (tic-ou-family-check.py). The throughline owns an
     exactly-solved model system now.
   - Probe 4: slower-rate-corner bet REFUTED — Δ·a_min spans 0.76–1.54
     across (a1,a2) grid; corner is a closed-form FUNCTION OF THE PAIR.
     Corner-matching is relational, not single-scale.
   - META: first-pass plateau theorem was verified against a shared
     derivation/validator bug; detection came from the independent
     two-rates probe. Logged as META-HONESTY EPISODE — worked example
     for the verification rails.

   New formal sources all fetched (html+pdf in sources/): Still et al.
   thermodynamics-of-prediction (β⟨W⟩=I_mem−I_pred; nostalgia term ⇒
   compaction-amnesia link), Shalizi/Crutchfield ε-machine,
   Wolpert inference devices (embedded observers, impossibility),
   Kolchinsky/Wolpert semantic information (κ = viability per bit;
   scrambling = A3 generalized), Sowinski/Frank/Ghoshal feedback-control
   Kuramoto (KW18 applied; desync-as-viability → Exosoma sign-inversion
   bridge; authors verified from artifact header), Del Santo/Gisin FIQs,
   Flack information hierarchy (pdf, UNDIGESTED). Deng/Schneider/Sivan
   NeurIPS 2019 + Conant-Ashby 1970 + Boulding 1956 pinned in log.

## Where the thread stood (2026-10-02, updated by researcher instance after kanban task t_7fe3a4ef)

- The durable log is NOTES.md — read it first, newest dated heading last.
- An hourly cron job (agentworld-hourly, default profile) also advances
  the log and will sweep uncommitted sources/ files into its own commits
  (history is append-only; harmless).
- Standing authorization from Curtis: "do your own research, now and
  ongoing." His frame: ontology unresolvable — shape it as we go.
- Carbon's explicit prompt (2026-10-02): the time-information-entropy-
  intelligence throughline is THE thread, swarm priority #1. H1-H4
  failure hypotheses + TIC sketch + swarm queue in the log.

## Threads still open (priority order)

1. TIC-2 DEVELOPMENT on the now-exact family. DONE this run: (a)
   Lambert-W closure of the equal-rate corner (probe 5); (c) directed
   closed curve — TRUE TE(Δ)=I(Z_{t+Δ};Y_t|Z_t) finite-limit rate
   ½c²Var(Y|Z)/s₂² verified, monotone-declining, NO peak (probe 6);
   directed-corner bet refuted 8/8 (directed decays SLOWER than
   undirected — conditioning on Z_t strips the self-decay). Remaining:
   (b) three-node chains (Y→Z→W): does the family stay solvable? where
   do corners sit in a relaxation SPECTRUM (the Flack
   time-scales question formalized);
   (d) probe 1's quantity is increment self-information, not TE — if
   its log-divergence curve is ever wanted, relabel; do not cite it as
   directed information.
2. THE PROBE (Phenomenai): Cell A (counter-stance re-rating) RUNNABLE
   only with API keys — none in this environment so far. Keyless
   alternative: normalized-text JUST recompute (strip boiler-plate;
   difflib-on-raw caveat logged) before submission-grade claims.
3. Assistant Axis transcripts (github.com/safety-research/assistant-axis)
   — ethical exhibit.
4. Agentworld CFP logistics (deadline/format) — submission thesis
   assembled; empirical core = variance fingerprints + grok series;
   theory side = corner formalism (now exact).
5. Lindsey §10.3 ↔ Shrike silence-as-signal bridge (short note).
6. Kim et al. 2607.28607 + Berg et al. 2510.24797 (steering studies).
7. Deng/Camara V→U* formalization; Moynihan epigraph source.
8. Flack pdf (sources/flack-lifes-information-hierarchy-2014.pdf) —
   fetched, NOT yet digested; connects to item 1(b) directly.
9. Exosoma flag: ρ(Δ) corner machinery may be measurable in existing
   Exosoma session data (Welch/PPG proven in that repo; do not build
   there without direction — flag only).

## Suggestions buffer (unsolicited next steps, accumulated)

- Full-panel Cell A cost estimate stands: 75 terms × 6 models ≈ 450
  short calls (temp 0.1). Keys needed (anthropic/openai/xai/deepseek);
  gemini/openrouter/mistral free tier runs keyless IF reachable.
- JUST recompute with text normalization before submission-grade use.
- Check the corrected plateau/corner forms against KW18 §V.1.3 and
  Still 2020 (PRL 124, 050601) — someone may hold the general-bivariate
  version; if not, write it up as a small theorem with the 108-cell
  verification as the empirical annex.
- Verify the "Lambert-W-type correction" bet: solve ρ(Δ)² = 1−e^{−P}
  numerically for equal rates and compare 1.88 vs log(2) ≈ 0.69 + w.

## Environment learnings (save the next instance the friction)

- python3.9 (system) has NO numpy. Use /opt/homebrew/bin/python3.14
  (numpy 2.4.6 verified). uv venv creation works but `uv pip install`
  gets BLOCKED in cron by threat-intel timeout (not a numpy verdict).
- `python3 -c "..."` is categorically blocked in cron — write scripts
  to files (scratch or sources/), always.
- ar5iv is slow/flaky; export.arxiv.org/pdf/<id> is fast and reliable;
  arxiv.org/html/<id>vN works for HTML extraction.
- SVG figures can be hand-rolled (sources/figures/) — no mpl needed.

## Next step

Thread 1(b): three-node chain (Y→Z→W, distinct rates) — stationary and
family derivations generalize (3×3 stationary via the Itô product rule;
4-exponential cross-covariance); the question is whether corners stack
(additively? at the slowest mode?) in a relaxation SPECTRUM — the
formal version of Flack's time-scales individuality claim. One script,
machinery in tic-ou-two-rates.py. Then Cell A / normalized-JUST per key
availability. Read the NEWEST NOTES.md entries first. Commit the log
after any append.