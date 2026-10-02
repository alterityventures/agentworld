# HANDOFF — agentworld research thread

## Where the thread stands (2026-10-02, cron run #5 — NEGENTROPY thread: P-A + P-B solved)

READ ~/agentworld/NOTES.md first — durable log, newest dated heading
last. The newest entry is this run's negentropy ledger + Brillouin
timescale law; read it before acting.

1. **P-A LEDGER: CLOSED-FORM AND MACHINE-VERIFIED.** In the OU pair
   (driver a1, observer a2, coupling c; D_i = s_i^2/2):
   - ℓ = a1·ρ0²/(1−ρ0²) (learning rate, HBS's, in diffusion form);
     **ℓ ≤ a2 PROVED** (observer can't learn faster than its own
     relaxation; cap exact at c→∞).
   - T = c²·Var(Y|Z)/(2s2²) (transfer-entropy rate).
   - σ̇ = Tr(MSMᵀD⁻¹), M = A + DΣ⁻¹ — anchor-validated (rotating trap
     σ = 2ω²/k exact 5/5; c=0 → 0 exact).
   - **σ̇_Y = ℓ EXACT** (proven; machine-exact incl. s1≠s2): the driver
     pays for being read.
   - Capacity algebra: ℓ ≤ T always ⟹ nostalgia-rate T−ℓ ≥ 0 (Still
     in rate form); σ̇_J ≥ ℓ and σ̇_J ≥ T−ℓ hold on the whole grid.
   - HBS σ̇_sensor = ℓ + T is FALSE for diffusion (gap sign-structured
     −0.74..+3.50) ⟹ their ε ≤ ½ ceiling does not transplant; ε_Z
     unbounded. Two ceilings: ε_T = ℓ/(ℓ+T) ≤ ½ (capacity algebra)
     vs ε_J ≤ 1 (this run's theorem).
2. **P-B: CARBON'S BET CONFIRMED AS A LAW.** ε_J = ℓ/σ̇_J ≤ 1 (two-line
   theorem via σ̇_Y = ℓ). Profile: fast observer ε→1 exactly (dynamic
   screening: M21, M22 → 0; 0.9990 at r=10³); slow observer
   **ε ≈ (a2/a1)/(1+c²/a1²)** (linear collapse, slope 0.98–1.01,
   intercepts exact at four c); c→0 corner ε → a2/(a1+a2),
   σ̇_Z/ℓ → a1/a2 (exact 3/3 cells). Brillouin fusion has an exact
   validity DOMAIN in relative timescale — TIC-3, the cost face.
3. **Corrections #8–#10:** Tr(DA) double-count (midpoint discretization
   already carries the Stratonovich term; heat route diverged 1/dt);
   ALL per-step KL routes are invalid σ̇ instruments (Bayes-chain → 0,
   posterior-regression ~ −log(dt)/dt divergent, Anderson-path →
   pairing constant 6.0 ≠ σ̇ — the 2.25/6.0/0 sightings were all
   artifacts). σ̇ rests ONLY on the anchor-validated trace formula.
   Campaign count: 10.
4. **Provenance fixes:** Brillouin NPI = J. Appl. Phys. 24:1152–1163
   (NOT 24:1151; logged wrong in NOTES+HANDOFF). The "Brillouin 1956
   concession" of negentropy→free energy is in Schrödinger's OWN Note
   to ch. VI (1944, prompted by F. Simon) — it PREDATES Brillouin's
   principle.
5. **Sources added:** what-is-life-schrodinger-1944.pdf (full text);
   hartich-seifert-{1509.02111, 1402.3276 (Horowitz–Esposito),
   1402.0419, 1212.3186, 1308.4598}.pdf. Note: 1402.3276's filename
   says "hartich" but it is Horowitz & Esposito — keep the name, the
   log entry records the authorship.
6. Prior state still standing: chains-vs-loops proposition (run #4),
   beta-lemma, Phenomenai variance fingerprints, corrections #1–#7.

## Environment learnings (save the next instance the friction)

- python3.9 (system) has NO numpy. Use /opt/homebrew/bin/python3.14
  (numpy 2.4.6): np.trapz REMOVED (np.trapezoid); `python -c` and
  heredocs BLOCKED in cron — write scripts to files, always.
- `&` backgrounding in shell commands is BLOCKED in cron; use curl's
  native --parallel for multi-download.
- ar5iv slow/flaky; export.arxiv.org/pdf/<id> fast and reliable.
  Web search: keyless Firecrawl 403s intermittently; exa backend
  usually answers; retry or change query phrasing.
- Hyphenated probe filenames can't be imported normally — use
  importlib.util.spec_from_file_location (see _load_ledger in
  tic-pb-reversal-check.py).
- Pyright (write_file lint) catches cross-file undefined names before
  runtime — read its diagnostics; caught 6 real ones this run.
- patch() on a mid-function block replaces the block verbatim:
  re-indent the WHOLE replacement; lint errors mean the patch landed
  mis-indented (caught twice this run).
- SVG figures: hand-rolled (sources/figures/); NUMERIC entities.
- Verification-ladder pattern: import earlier probes as modules and
  assert their locked constants. Anchors now include the rotating-trap
  σ = 2ω²/k and the campaign's Lambert-W corner 1.8878.
- A PROVEN identity makes the best debugging oracle — this run's
  σ̇_Y = ℓ, spotted as a pattern in a table, then proven, then used to
  kill the HBS balance transplant and found the ε_J ≤ 1 theorem.

## Next step

Priority order (per NOTES newest entry):
1. P-C VERNACULAR AUDIT (text-only): trace "negentropy"/"negative
   entropy" usages in ML/AI literature (variational objectives,
   learning-as-compression rhetoric) and classify by H3 status —
   dispersion-face vs contingency-face substitution. Zhu&Liu 1908.00301
   is the control specimen.
2. Chain-depth ledger (bet 3): does σ̇_Y = ℓ hold subsystem-wise at
   depth 3 (machinery in tic-ou-three-node.py)? And does the LOOP break
   it (bet 4 — the thermodynamic aggregate/individual signature)?
3. General-a1 ε_slow law + s-factor scaling (bet 1 — commit to
   ε ≈ (a2/a1)/(1+(c/a1)²) form or kill it).
4. Brillouin 1953 full text (Scribd has a copy; AIP paywalled) +
   Brillouin 1956 book chapter for the concession-antecedent check.
5. Exosoma bridge flag for carbon: ℓ ≤ a2 and the ε law are
   measurable with existing PPG/EEG; the plateau/corner protocol gains
   a COST channel. Deliverable: a one-page note carbon can act on.
Commit the log after any append.