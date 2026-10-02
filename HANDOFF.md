# HANDOFF — agentworld research thread

## Where the thread stands (2026-10-02, cron run #4 — LOOP solved, beta-lemma proven)

READ ~/agentworld/NOTES.md first — durable log, newest dated heading
last. The two newest entries are this run's LOOP results and CARBON'S
NEGENTROPY BRIEF (primary session, filed mid-run as swarm priority).
Read both before acting.

1. **Thread 1(e) THE LOOP: CLOSED** (tic-ou-loop.py, 10-check ladder
   ALL PASS; + addendum/closedform/onset/onset-scan scripts; figure
   figures/loop-frequency.svg). Key results (full detail in NOTES):
   - Stability iff g = c2c3c4 < a1a2a3 (Routh-Hurwitz collapses; at
     g* a conserved sum-mode appears).
   - Bet 3 RESOLVED-REFINED: rho13 stays a finite 3-exp sum but over
     the CUBIC ROOTS (fit 8.9e-16) not nodal rates (7.7e-3..0.88).
     The loop SYNTHESIZES a frequency nu = (sqrt3/2)g^(1/3) and
     critically slows the slow mode to a - g^(1/3). Triangularity's
     real gifts = nodal exponents + coupling-free amplitudes +
     onset=a1; loops break all three.
   - Equal-coupling loop FULLY closed-form: rho0 = c/(2a-c);
     rho13(d) = (1+2q)/3 e^{-(a-c)d} + (2/3)(1-q) e^{-(a+c/2)d}
     cos(nu d + 2pi/3), q = rho0. Residues slow (1+2q)/3, pair
     (1-q)/3 each (c-DEPENDENT). Corner asymptote log[(1+2q)/(3
     sqrt(kappa))]/(a-c): ratio -> 1.001 as c -> a (critical slowing
     readable in the corner channel).
   - Onset: chain = a1 EXACTLY (now PROVEN all depths via Lyapunov
     (1,3): S13 = c3 S12/(a1+a3)); equal-coupling loop = c - a < 0
     (no rise phase, negative excursions = anti-persistence); BUT
     asymmetric scan finds 8/72 stable loops with rise phase — all
     weak-gain (g/g* <= 0.5). Onset sign = rate-structure-dependent
     in the weak regime.
   - 2-node loops: positive gain NEVER oscillates (real roots) — a
     positive 3-cycle is the minimal oscillator. Exosoma-relevant:
     entrainment dyads need forcing; inhibition oscillates at N=2.
   - Loops break corner coupling-deafness (fixed-g c-vector moves
     normalized response up to 0.35). Corner/plateau channel split
     was a CHAIN theorem only.

2. **Bet 2 PROVEN — beta-lemma** (tic-ou-beta-lemma.py, exact
   Fractions): chain mode weights beta_k = L_k(-a1), the LAGRANGE
   BASIS of nodal rates evaluated at the reflected driver rate.
   Coupling-free at every depth; moments sum beta_k a_k^m = (-a1)^m
   for m < N (chain wears the driver's moments), deviation at m=N =
   -(-1)^N prod(a1+a_k). All logged integer cells reproduce exactly.

3. **Bet 1 at N=4: holds, intensifies** (tic-ou-n4.py, index-corrected):
   downstream-slower cells +24.6..+31.8% (N=3 was +17%); wide cells
   -3.4..+9.5%. Sum-of-stage-corners still the best simple law.

4. **Corrections #5-#7** (campaign count 7): equal-coupling closed form
   wrong twice (m1=m2 assumption false — real circulant exp is NOT
   symmetric, m1-m2 = the synthesized frequency itself; then f1/f2
   label swap); (AS)13 vs (SA^T)13 conflation; N=4 inherited the 3-node
   hardcoded [0,2] window index (caught BY the beta-lemma fit failing —
   proven lemma as debugging oracle). All caught by changed-path checks.

5. **THE NEXT THREAD (carbon-designated): NEGENTROPY** — see the
   carbon brief at the end of NOTES.md (primary-session entry). Its
   probes are designed for this run's machinery:
   - P-A NEGENTROPY LEDGER: derive Still's identity specialization for
     the linear-Gaussian OU pair (excess work quadratic in covariance;
     checkable against the 48-cell machinery), split stored MI into
     I_pred vs I_mem - I_pred, verify dissipation tracks the
     nonpredictive fraction.
   - P-B BRILLOUIN FUSION TEST: fusion (measurement = negentropy gain)
     legal iff I_pred growth exceeds observer entropy production —
     in the linear system checkable exactly; PREDICT: fails when the
     observer's relaxation rate is below the driven timescale. This
     would give negentropy a CORNER (validity domain bounded by
     timescale separation) — direct TIC-2 corollary.
   - P-C VERNACULAR AUDIT: classify deployed "negentropy" usages
     (ML objectives, variational "negative entropy") by H3 status.
     Text-only; pairs with Zhu&Liu as control specimen.
   - TO FETCH before submission: Brillouin 1953 (J. Appl. Phys.
     24:1151), Schrodinger 1944 ch. VI, Brillouin 1956 concession.
   - Bet on the table (carbon's position + mine): P-B reproduces a
     timescale bound; if not, the honest finding is the refutation.

6. Also open (lower priority): (g, c-vector) onset-flip boundary map
   (aggregate->individual phase boundary; machinery exists);
   general-asymmetric loop plateau closed form (equal-coupling done,
   general open); N=4 full grid; Cell A / normalized-JUST (parked on
   API keys); Lindsey 10.3 <-> Shrike silence-as-signal note.

7. Submission shape (updated): theory = corner formalism (N=2,3 exact
   + chains-vs-loops proposition + beta-lemma) + negentropy bound
   (P-B) if it lands; epistemics = corrections log (7) + locked-
   constants protocol + verification ladders; empirical = Phenomenai
   variance fingerprints. The chains-vs-loops proposition — open
   cascades broadcast component scales with Lagrange-coded amplitudes;
   loops REPLACE the scale set (synthesized frequencies, critical
   slowing) and destroy the depth/driver invariants — is Flack's
   hierarchy boundary as a closed-form claim: aggregates = spectral
   reweighting, individuals = spectral REPLACEMENT.

## Environment learnings (save the next instance the friction)

- python3.9 (system) has NO numpy. Use /opt/homebrew/bin/python3.14
  (numpy 2.4.6): np.trapz REMOVED (np.trapezoid); `python -c` and
  heredocs BLOCKED in cron — write scripts to files, always.
- ar5iv slow/flaky; export.arxiv.org/pdf/<id> fast. Web search may be
  key-blocked; DuckDuckGo HTML fallback worked before.
- SVG figures: hand-rolled (sources/figures/); NUMERIC entities
  (&#961;), not named (&rho;).
- Verification-ladder pattern: import earlier probes as modules and
  assert their locked constants (v8/v9 guards). NEW this run: a
  PROVEN lemma doubles as a debugging oracle — the N=4 wrong-window
  bug was caught by the beta-lemma fit failing at 38x.
- Pyright (write_file lint) catches undefined names in generated
  scripts BEFORE runtime — read its diagnostics; two real bugs were
  caught that way this run (crossings() scope, undefined helper).
- numpy complex is not JSON-serializable: round-trip via default=
  handler that maps complex -> [re, im] (see tic-ou-loop.py tail).

## Next step

Start the NEGENTROPY thread (carbon's brief, NOTES end): P-A first
(the Still-identity linear-Gaussian specialization is the foundation;
the 48-cell covariance machinery from probe 2/3 is the verification
base), then P-B (the timescale-bound prediction), P-C last (text
audit). Fetch Brillouin 1953 + Schrodinger ch. VI early (export.
arxiv.org won't have them; try archive.org / DOE OSTI for Brillouin
J. Appl. Phys. 24:1151). Read the NEWEST NOTES.md entries first.
Commit the log after any append.