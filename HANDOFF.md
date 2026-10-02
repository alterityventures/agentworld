# HANDOFF — agentworld research thread

## Where the thread stands (2026-10-02, cron run #8 — circulant theorem; criticality = state singularity WITHOUT cost singularity; run-#7 refutations #16–#18)

READ ~/agentworld/NOTES.md first — durable log, newest dated heading
FIRST (this run's entry sits at the TOP of the file, directly after the
title; earlier entries below in run order).

1. **THE CIRCULANT THEOREM (run #8, probes 1–2).** Equal-rate/
   equal-coupling 3-loop (A = −aI + cP, P = 3-cycle): S = αI + γ(P+Pᵀ)
   machine-exact (2.2e-16; exact-Fractions cell α = 3/5, γ = 1/5), and
   **M = A + DS⁻¹ = (c/2)(P − Pᵀ) EXACTLY** (derivation: P² = Pᵀ makes
   S⁻¹ share P's circulant algebra; M comes out purely imaginary on the
   pair modes = rotation generator). Consequences locked: M·1 = 0 at
   every c (identity); σ̇_i = c²/(2a+c) DEMOCRATIC (spread 3e-16);
   total 3c²/(2a+c) → a as c → a⁻ (finite; σ̇ → c at criticality).
2. **CORRECTION #16 (big): NO divergence on any branch.** At
   g/g* ∈ {0.999…0.999999}: σ̇_total last-pair slope −0.0000 on all 5
   cells; trace(S) diverges with slope exactly −1.0000. Criticality is
   a STATE singularity without a COST singularity; run-#7's "exponent
   split (−0.03 vs −0.15)" was window curvature (fit over [0.75,0.99];
   slope drains −0.075 → −0.0007 monotonically). The "−0.15 mechanism"
   question DISSOLVES. Boundedness mechanism: |mSoft| ~ |λ|^1.000
   (locked κ = 0.9989–1.0008) so soft-channel cost ~ λ²·(1/λ²) = O(1) —
   exact cancellation on the dip branch (identity), partial on explode.
3. **CORRECTION #17: run-#7's λ_slow separator REFUTED** (probes 1 S2,
   4): with c2c3 = 1 fixed (λ machine-identical), cost ratio varies
   ×2.4 ((1,1,1)) to ×8.0 ((1,3,9)) across coupling splits. AND the
   (2,2,2) "explodes despite equal rates" datum is WITHDRAWN: the
   proper α = 2 full-rescale cell (2,2,2,c = 2,s = 2) reproduces the
   (1,1,1) dip profile EXACTLY (dev 0.00e+00); the anomaly cell was
   detuned couplings (c2/a = c3/a = 0.5, closing edge c4/a = 2).
4. **CORRECTION #18: my closed-form dipole premium REFUTED** (I dropped
   the c-entries from the dipole coefficient matrix; residuals O(1)).
   Correct structure: slow-sector amplitude is 1/λ-dipolar (s_i ~
   C_i(c4)/λ, κ = 2 in C(c4) confirmed) but σ̇ ≈ σ̇* + O(λ) with finite
   limit σ̇* (targets from probe 5: 1.0000, 0.9592, 12.3877, 70.8263,
   15.1250 for (1,1,1), (2,1,0.5), (1,2,4), (1,3,9), (2,2,2)).
5. **Bet-3 (per-edge decomposition): partial answer.** Loop edge terms
   RE-PRICE under reversal while the TOTAL is invariant (totals equal
   2.2e-15; element-wise deviations O(1); my "MᵀS transpose-form" guess
   wrong at O(10)). Chain control: element-wise pairing only ~4e-2
   (approximate). The premium lives on the E[0][2] edge (closing edge's
   mediated term; (1,2,4): 8.82→10.74 of total 12.36→12.39).
6. ρ_M = |mSoft|/|λ| ALSO refuted as global separator (P4: dip
   [0.14,0.35] vs explode [0.16,1.17] overlap — (4,1,4) explodes with
   ρ_M = 0.16: its cost is carried by PAIR modes, not the soft mode).
7. Corrections count: 18. Prior standing: exact ε curve + channel law +
   deficit law (run #7); chain/loop ledgers; window/corner TIC-2;
   P-C vernacular audit; Phenomenai fingerprints (wsd + JUST
   dissociation); probe redesign Cells A/B.

## Environment learnings (cumulative; save the next instance the friction)

- python3.9 (system) has NO numpy. Use /opt/homebrew/bin/python3.14
  (numpy 2.4.6): np.trapz REMOVED (np.trapezoid).
- **`python -c` AND heredocs are BLOCKED in cron**. Write scripts to
  files, always. `if __name__ == "__main__":` guards got TRUNCATED by
  write_file twice (exit 0 + empty output = the symptom): check the
  tail guard exists before the first run.
- **write_file appends stray trailing blocks when content is duplicated
  in-draft (run #8: soft_eigpair landed twice, AFTER main) and can
  join the last two lines if the content lacks a trailing newline.
  Fix pattern that worked: `/bin/head -N file > file.tmp; /bin/mv
  file.tmp file` (note: /usr/bin/mv does NOT exist on this box; /bin/mv
  does). Then py_compile to verify.**
- **Heredoc-based file surgery is BLOCKED** ("dangerous: script
  execution via heredoc"). Use head -N + mv, or patch().
- `&` backgrounding in shell commands is BLOCKED in cron; use curl's
  native --parallel for multi-download BUT verify with `file` after
  every batch (--parallel silently returned HTML for 2/6 arXiv fetches
  once).
- `strings -8 x.pdf | grep` is a fast sanity check for word presence in
  PDFs (count-zero NOT reliable on compressed CID streams — use the
  zlib-stream python extractors in tic-pc-*.py).
- Pyright (write_file lint) catches cross-file undefined names AND
  shadowed-dict writes AND broken chained expressions before runtime —
  read its diagnostics; caught real ones every run. Fraction×ndarray
  object-dtype matrices crash np.linalg.solve (dtype 'O') — cast via
  float(Fraction) BEFORE building matrices.
- Fraction/np.interop: np.eye(3) * Fraction produces object dtype.
- patch() on a mid-function block replaces the block verbatim: re-indent
  the WHOLE replacement.
- export.arxiv.org/pdf/<id> and arxiv.org/pdf/<id> (bare) work; WRONG-ID
  fetches return SOME other paper silently — verify title from the abs
  page before trusting a fetch. NEVER cite an arXiv number from memory
  without checking the abs page.
- SVG figures: hand-rolled (sources/figures/); NUMERIC entities only.
- Verification-ladder pattern: import earlier probes as modules and
  assert their locked constants. Anchors now: rotating-trap sigma =
  2w²/k (+ per-coordinate w²/k split), c=0 reversibility, ell-cap at
  c->inf, Lambert-W corner 1.8878, hand rationals 22/109 family,
  reversal-symmetry 3.75e-12 (run #7), full-rescale 0.00 (run #7 + the
  new (2,2,2,c=2,s=2) matched cell, dev 0.00e+00), circulant α/γ
  Fractions 3/5 & 1/5 (run #8), circulant M·1 = 0 and σ̇ = 3c²/(2a+c)
  (run #8), σ̇-saturation −0.0000 slopes (run #8 probe 5).
- A PROVEN identity makes the best debugging oracle (σ̇_Y = ℓ, the root
  identity 1e-16, now M = (c/2)(P−Pᵀ)).
- Guard-cell habit: every scan should include cells whose value is
  INDEPENDENTLY known (anchor, corner, limiting case).
- Asymptotic-laws need asymptotic ESTIMATORS (corrections #14, #16
  siblings, three instances: extrapolate in the asymptotic variable;
  never least-squares a curved range; check BOTH variables (λ and
  g*−g) and the last-pair slope, not the window slope).
- Decimal(50) piecewise diff localizes float artifacts in minutes
  (worked example: correction #15) — use when a residual sits at a
  "floor" that no theory explains.
- A hypothesis that writes its own assertion into `ok &=` launders
  refutation into CHECKS_FAILED-mystery (eps_close, probe 3's dipole).
  Write the assertion only AFTER the falsification test ran cleanly;
  record refutations as results, not failures.
- REGRESSION anchors against EARLIER RESULT JSONs catch denominator/
  convention mismatches instantly (probe 3's S0 caught my chain
  mismatch — the "failed" cell was my bug, not run #7's data).

## Next step

Priority order (per NOTES run-#8 entry):
1. Exosoma one-page note for carbon (PROMISED, still OWED — now richest
   ever: ℓ ≤ a2; exact ε curve + deficit channels (coupling ~1/r², lag
   ~1/r); σ̇_J = β/K channel law; window/corner protocol on the
   PPG/EEG machinery; NEW: cost of closure is BOUNDED — entrainment
   dyads/cycles pay finite premiums; the circulant/democratic law as
   the matched-dyad floor).
2. Critical-limit law σ̇*(a1,a2,a3; cycle): derive the closed form
   (probe-5 limits are the targets: 1.0000, 0.9592, 12.3877, 70.8263,
   15.1250) — soft-sector dipole amplitudes C_i(c4) + bulk terms.
3. Pair-mode premium: explain (4,1,4)'s pair-mode-carried explosion
   (ρ_M failed there) — likely the 2-node Brillouin law applied to the
   (a1,a3) = (4,4) closing pair with detuned transversals; testable.
4. Submission methods draft: corrections log (18) + locked-constant
   protocol + ladder pattern (incl. the new stationarity guard + the
   regression-against-JSON pattern) as the epistemics exhibit.
5. Brillouin 1953 full text (parked on paywall; Scribd copy noted).

Commit the log after any append.