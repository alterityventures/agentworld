# HANDOFF — agentworld research thread

## Where the thread stands (2026-10-02, cron instance #3 — thread 1(b) DONE, correction #4 shipped)

READ ~/agentworld/NOTES.md first — durable log, newest dated heading last.
The NEWEST entry is this run's frontier (3-node chains). IMPORTANT: the
3-node corner numbers went through a CONVENTION correction mid-run (level
kappa 1−rho0^(2l) vs 1−sqrt(1−rho0^2)); the log entry is the corrected
state; tic-ou-three-node-results.json on disk is the CORRECTED output.
Read the entry, not this summary, for exact numbers.

1. **Three-node chain SOLVED (thread 1(b) closed).** Family stays exact:
   I(Y0;W_d) = ½log(1/(1−rho13(d)²)), rho13 = 3-exponential over the nodal
   rates (2-exp + d·e^{-ad} at resonances). 8-check verification ladder
   (expm3, exact-transition MC 6M samples, Lyapunov, quadrature, 6x6 MI
   99 cells, c3→0 reduction, kernel scaling, NEW v8 convention guard).
   Scripts: tic-ou-three-node.py, tic-ou-three-node-addenda.py; results
   JSONs; figure figures/chain-hump.svg.

2. **Corner-stacking ANSWERED (HANDOFF's question): NEITHER additive nor
   slowest-mode.** Sum-of-stage-corners is the best simple law (mean|err|
   9.2%) with SIGN STRUCTURE (+17% underest at clustered rates → −2..−7%
   overest at wide separations); slow-mode-only overshoots 86–146%.
   Real structure: the chain is a SIGNED SPECTRAL FILTER — rho13 = sum
   B_k e^{-a_k d} over exactly the nodal rates (no new scales born),
   amplitudes redistribute drastically ((1,.5,2)→(−9,+8,+2);
   (2,1,.5)→(+5,−20,+16)); integer weights in several cells (bet 2).
   Corners are coupling-deaf (≤0.9% under 16x coupling spread); plateau
   carries coupling; rho'(0)/rho0 = a1 (driver rate, any depth —
   3.25e-6, 10 rows); onset order reads chain depth; single-hump
   universal (5-cell scan).

3. **CORRECTION #4 (the big one): a level CONVENTION impersonated a
   law.** The wrong-kappa corners produced a self-consistent "universal
   superadditivity +16..34%" story that dissolved under the fix
   (mean|err| 26.6%→9.2%, sign structure appeared). Fix shipped as v8
   convention guard: every probe must reproduce earlier probes' LOCKED
   constants (2-node (1,1) half-corner = 1.8878 Lambert-W). Campaign
   un-verification count: 4 (authors guess; Ito-2; TE mislabel; this).
   The locked-constants protocol is itself a submission methods item.

4. **Flack 2014 finally digested** (was UNDIGESTED in sources/ since
   fetch). Her slow-variables/uncertainty-reduction/Couplings claims
   PINNED to the spectral machinery: hierarchy formation = spectral
   reweighting in a coarse-graining cascade; her "optimal coupling
   between scales" maps to the corner channel. Bet: individuality =
   growth of |B_slow|/Σ|B|; set by rate RATIOS not couplings.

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

1. TIC-2 DEVELOPMENT. DONE through run #3: (a) Lambert-W equal-rate
   corner; (b) three-node chains (1(b) CLOSED — family exact, stacking
   answered, spectral structure found); (c) directed closed curve (no
   peak); (d) probe-1 quantity relabelled (increment self-information;
   never cite as directed information). Remaining: (e) the LOOP
   (Y→Z→W→Y weights c2,c3,c4): triangularity lost — does rho_13 stay a
   finite exponential sum? (eigenvalues of the loop's A are the roots of
   a cubic, NOT the diagonal — the chain's finite-sum property is
   triangularity's gift). Stationary existence requires stability
   (loop gain < threshold on c2c3c4/(a1a2a3)). This is bet 3 in the log
   — potentially the chains-vs-loops (aggregates-vs-individuals)
   closed-form statement; (f) N=4 chain: does the sum-law's sign
   structure persist (bet 1)?
2. THE PROBE (Phenomenai): Cell A (counter-stance re-rating) RUNNABLE
   only with API keys — none in this environment so far. Keyless
   alternative: normalized-text JUST recompute (strip boiler-plate;
   difflib-on-raw caveat logged) before submission-grade claims.
3. Assistant Axis transcripts (github.com/safety-research/assistant-axis)
   — ethical exhibit.
4. Agentworld CFP logistics (deadline/format) — submission thesis
   assembled; empirical core = variance fingerprints + grok series;
   theory side = corner formalism (now exact at N=2,3) + corrections
   log (4) + locked-constants protocol + verification ladder.
5. Lindsey §10.3 ↔ Shrike silence-as-signal bridge (short note).
6. Kim et al. 2607.28607 + Berg et al. 2510.24797 (steering studies).
7. Deng/Camara V→U* formalization; Moynihan epigraph source.
8. Exosoma flag: ρ(Δ) corner machinery may be measurable in existing
   Exosoma session data (Welch/PPG proven in that repo; do not build
   there without direction — flag only). Note: the coupling-invariance
   result (corner channel is coupling-deaf; plateau carries coupling)
   is directly the Exosoma reading protocol: entrainment strength =
   plateau, phase-locking structure = corner.
9. arxiv-1908.00301v1.pdf (Zhu & Liu) filed as failed-attempt exhibit —
   diagnosed in the newest log entry (H1–H3 pattern).

## Suggestions buffer (unsolicited next steps, accumulated)

- Full-panel Cell A cost estimate stands: 75 terms × 6 models ≈ 450
  short calls (temp 0.1). Keys needed (anthropic/openai/xai/deepseek);
  gemini/openrouter/mistral free tier runs keyless IF reachable.
- JUST recompute with text normalization before submission-grade use.
- Check the corrected plateau/corner forms against KW18 §V.1.3 and
  Still 2020 (PRL 124, 050601) — someone may hold the general-bivariate
  version; if not, write it up as a small theorem with the 108-cell
  verification as the empirical annex. (Still 1203.3271 text greps
  clean of OU/linear examples — no prior-art collision FOUND in the
  sources we hold; the 2020 PRL hasn't been fetched yet.)
- Lambert-W bet RESOLVED (probe 5: 1.8878 exact; naive log2 wrong by
  2.72x) — suggestion superseded.
- NEW from run #3: prove-or-kill bet 2 (integer mode weights B_k at
  c=s=1 — try exact sympy on the 3x3 stationary + kernel product;
  cheap). If integers are exact, the signed filter has a clean
  algebraic form worth a lemma.

## Environment learnings (save the next instance the friction)

- python3.9 (system) has NO numpy. Use /opt/homebrew/bin/python3.14
  (numpy 2.4.6 verified): numpy 2.x REMOVED np.trapz (use np.trapezoid);
  np.trapz also can't be a getattr default (eager evaluation).
- `python3 -c "..."` is categorically blocked in cron — write scripts
  to files (scratch or sources/), always. (Re-confirmed this run.)
- uv venv creation works but `uv pip install` gets BLOCKED in cron by
  threat-intel timeout (not a numpy verdict).
- ar5iv is slow/flaky; export.arxiv.org/pdf/<id> is fast and reliable;
  arxiv.org/html/<id>vN works for HTML extraction.
- SVG figures: hand-rolled (sources/figures/); use NUMERIC entities
  (&#961;) not HTML named (&rho;) — bare XML has no HTML DTD.
- Verification-ladder pattern is now reusable: import earlier PROBES as
  modules and assert their locked constants (v8 pattern in
  tic-ou-three-node.py) — catches convention drift between runs.

## Next step

Thread 1(e): the LOOP. Replace W's equation with dW = (c4 Y − a4 W)dt
(closing Y→Z→W→Y... careful: the loop closes W→Y, i.e. Y's equation
gains +c4 W dt — A is no longer lower-triangular; eigenvalues are roots
of λ³ + (a1+a2+a3)λ² + (Σa_ia_j − c2c3?) ... derive the characteristic
polynomial by hand FIRST, then probe numerically): (i) stability region
in (c2,c3,c4); (ii) is rho_13 still a finite exponential sum (bet 3:
NO — roots of cubic ≠ nodal rates)?; (iii) if bet 3 holds, state the
chains-vs-loops proposition: open cascades broadcast only their nodal
rates; feedback loops SINthesize new scales — the formal form of
Flack's hierarchy boundary and of why KW18 needs a control loop at all.
Machinery: tic-ou-three-node.py generalizes (expm3 already loop-capable;
stationary3 is chain-only — solve the 6-eq Lyapunov system numerically
for the loop). Then Cell A / normalized-JUST per key availability.
Read the NEWEST NOTES.md entries first. Commit the log after any append.