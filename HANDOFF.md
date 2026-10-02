# HANDOFF — agentworld research thread

## Where the thread stands (2026-10-03, cron run #10 — κ closed law (bet 4 RESOLVED); trace theorem Tr(QΛ)=2K at finite gain — run-#9's two invariants promoted to N-dim theorems; scaling theorem; 3 new exact σ* cells incl. s≠1; submission methods draft v1 WRITTEN; correction #20)

READ ~/agentworld/NOTES.md first — durable log, newest dated heading
FIRST (this run's entry sits at the TOP of the file, directly after the
title; earlier entries below in run order).

1. **TRACE THEOREM (run #10, hand-proven + machine-exact, supersedes
   items 5 below as bets).** Tr(QΛ) = 2K = −2Tr(A) for ANY stationary
   linear-Gaussian system, any N, any diagonal Q, at EVERY gain (not
   just criticality): sandwich Lyapunov by Λ, right-multiply by S, take
   the trace. Run-#9's Tr(DΛ*) = K is the critical-gain face (D = Q/2);
   Tr(Λ*) = 2K is the Q ∝ I SLICE only — REFUTED at s ≠ 1 (scaling
   theorem: s → αs gives Λ* → Λ*/α², machine-confirmed: TrΛ* = 48/13 ≠ 6
   at (1,1,1,s=(1,2,1)) while Tr(QΛ*) = 2K holds EXACTLY there).
2. **KAPPA CLOSED LAW (run #10; bet 4 resolved, supersedes the degree-4
   fit guess):** κ = Σ₂²·K·(ṽᵀQṽ)/(ṽᵀν)², reduced form
   κ = K[s₁² + (a₁s₂/c₂)² + (a₁a₂s₃/(c₂c₃))²] — degree-5 homogeneous.
   11/11 cells exact via two independent routes (N-polynomial
   interpolation; formula from interpolated D′) + regressions vs run-#9
   JSON (143/126/297 reproduced EXACTLY). NOT c-split-invariant at fixed
   c₂c₃ (correction #20: 63/2 at c=(1,1) vs 147/2 at c=(0.5,2)).
3. **NEW supporting laws (all hand-derived, machine-exact, run #10):**
   closed nulls v = (a₂a₃, a₃c₂, c₂c₃), ṽ = (c₂c₃, a₁c₃, a₁a₂);
   A(h)v = (hc₂c₃ − g*)e₁ exact; soft eigenvalue μ_s = δ(c₂c₃)²/(ṽᵀν);
   POLE-RESIDUE law S ~ (β/δ)vvᵀ, β = ṽᵀQṽ/(2(c₂c₃)²(ṽᵀν)) — run-#9's
   "N(g*) = κvvᵀ" is now a theorem with closed β; DET-SLOPE law
   D′(h*) = −2Σ₂²K(c₂c₃)²/(ṽᵀν) making κ interpolation-free.
4. **EXACT finite-g Riccati** ΛA + AᵀΛ + ΛQΛ = 0 (any g, general s/c) —
   new ladder element; run-#9(A) identity verified at general s/c
   (≤1.8e-15, 4 cells — first general-s verification).
5. **3 NEW exact σ* cells (11 total):** (1,1,1,s=(1,2,1)) = 9/4;
   (1,2,4,s=(1,2,1)) = 2761/196 (noise-asymmetry premium +13.7% vs 607/49);
   (1,1,1,c=(2,2)) = 19/4 (the detuned-coupling cell run #8's
   (2,2,2)-anomaly kill needed, now exact). Run-#9 certs reproduce:
   (1,1,1)=1, (2,1,0.5)=47/49, (1,2,4)=607/49, (1,3,9)=35909/507,
   (2,2,2)=121/8, gen-c=11/4, circulant=1, (4,1,4)=745/24.
6. **METHODS DRAFT v1 WRITTEN:** submission-methods-draft.md —
   corrections 1–20 classified by DETECTOR; locked-constant anchor table
   (now incl. trace theorem + κ law as below-criticality certificates);
   changed-inference-path rule; snap reliability condition; exact-
   certification toolkit (a)–(e); researcher-as-instrument subsection
   (phantom-memory + in-flight-refutation episodes as data).
7. Corrections count: 20 (#20 = κ c-split-invariance refuted in-flight by
   the gen-c cells + two probe bugs caught by the independent κ_N route).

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
- **write_file STALE-WRITE GUARD: after ANY patch(), a subsequent
  write_file to the same file is refused until you read_file EVERY page
  (offset-bounded reads each count; the guard tracks full coverage).
  Run #9 burned ~6 refused writes on this mid-probe. Either finish a
  file with patches, or read all pages then write_file once.
- **sys.set_int_max_str_digits(200000+)** is REQUIRED when printing/
  JSON-dumping huge Fractions (limit-denominator of extrapolated values
  can make 4-digit numerators); Python 3.14 default is 4300 digits.
- **limit_denominator RECOVERY RADIUS: snap works iff extrapolation
  error < 1/(2q²)** for the true denominator q. Deeper extrapolation
  (closer nodes) before bigger q. (4,1,4) fooled a W-block check from a
  checkpoint artifact (correction #19) — require the FULL residual
  (F_riccati identically zero) after ANY snap, and assert WHICH route
  certified (route == "snap") in the driver.
- **Exact certification is CHEAP when M(g) is linear in g**: det M and
  D*S_ij are polynomials; interpolate EXACTLY at exact-rational nodes
  (consistency-check at a non-node gain, entrywise) + L'Hôpital at the
  structure's actual zero-order (here: D simple, det(N) DOUBLE because
  N(g*) = κvv̄ᵀ rank-1) — no Newton, no sympy needed. uv venv works in
  cron but sympy INSTALL is blocked by the security scanner (threat-intel
  timeouts, not a verdict); exact-Fraction hand machinery suffices.
- Exact arithmetic is SLOW at scale: interpolation on 7 exact nodes with
  5-digit fractional parts balloons integers (final exact values had
  ~10^130 intermediates); the L'Hôpital route's runtime is minutes —
  budget ~5 min/cell, don't run inside tight loops.

## Next step

Priority order (per NOTES run-#10 entry):
1. Symbolic 2×2 solve for C in the reduced Riccati E(C) = 0 — every
   input is now CLOSED in (a,c,s) (v, ṽ, G₂ = WᵀW, H = WᵀA*W,
   J = WᵀQW, κ, D′, β) — giving the structural σ*(a,c,s) law; the
   11 rational targets (1, 47/49, 607/49, 35909/507, 121/8, 11/4, 1,
   745/24, 9/4, 2761/196, 19/4) and denominator structure (49 = 7²,
   507 = 3·13², 8 = 2³, 196 = 14², 24, 4) are its check-set. Bet: the
   discriminant factorizes (bake G₂'s det = 4·21-type structure in).
2. Q-spectrum strengthening: is the full QΛ spectrum Σ₂²-structured
   (not just its trace)? Λ*QΛ* eigen-structure next run.
3. Methods draft: v1 on disk (submission-methods-draft.md) — needs a
   polish/read pass by a fresh instance + carbon's read, then fold into
   the submission shell (venue decision still parked).
4. κ middleman comparison (bet 4, run #10): the (a₁s₂/c₂)² term vs the
   chain's middleman-split rationals (63/218 + 60/218 family).
5. Brillouin 1953 full text (parked on paywall; Scribd copy noted).
6. Exosoma note: carbon reads it (~/agentworld/exosoma-tic-note.md);
   fold any response into the log.

Commit the log after any append.