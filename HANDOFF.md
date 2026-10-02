# HANDOFF — agentworld research thread

## Where the thread stands (2026-10-02, cron run #9 — critical-limit law EXACT; precision-limit theorem; interpolation + double-zero L'Hopital method; 8 cells certified as exact rationals incl. (4,1,4) = 745/24; Exosoma note DELIVERED)

READ ~/agentworld/NOTES.md first — durable log, newest dated heading
FIRST (this run's entry sits at the TOP of the file, directly after the
title; earlier entries below in run order).

1. **NEW EXACT IDENTITY (run #9 S0).** sigma = Tr(A S A^T D^-1) + 2Tr(A)
   + Tr(D S^-1) for ANY stationary linear-Gaussian system with diagonal D
   (from MS M^T expansion; exact to 4.4e-16 on five constructions).
2. **PRECISION-LIMIT THEOREM.** Lambda* = lim S^-1 FINITE, rank-2,
   Lambda* v = 0 exact; LIMIT RICCATI Lambda* A* + A*^T Lambda* +
   Lambda*^2 = 0 (run-#8's "S^-1 ~ 1/lam" was backwards); closed cost
   law **sigma* = Tr(B~C) - K** (B~ = W^T A*^T D^-1 A* W,
   C = (W^T Lambda* W)^-1, K = a1+a2+a3).
3. **CERTIFICATES EXACT (Fractions):** (1,1,1): 1, (2,1,0.5): 47/49,
   (1,2,4): 607/49, (1,3,9): 35909/507, (2,2,2): 121/8, gen-c
   (2,1,0.5,(0.5,2)): 11/4, circulant: 1(a=1), (4,1,4): 745/24
   (premium vs chain 76.65x; T1lim 961/24 - K 9). Probe-5 targets all hit.
4. **EXACT METHOD (reusable):** M(g) linear in g => D = det M, N_ij =
   D*S_ij polynomials; exact interpolation at exact rational gains
   (non-node consistency checks); **Lambda* = D'(g*) adj(N)'(g*) /
   (det(N)''(g*)/2)** — valid because N(g*) = kappa*vv^T EXACTLY RANK-1
   (kappa = 143/126/297 measured). NO Newton in the final route.
   Snap-route reliability condition: extrapolation error < 1/(2q^2)
   (correction #19: (4,1,4) float-snap made a checkpoint artifact pass a
   W-block check; the L'Hopital route is robust).
5. **TWO INVARIANTS (7/7 cells, machine):** Tr(Lambda*) = 2K,
   Tr(D Lambda*) = K (hand proof OPEN — bet 1).
6. **HANDOFF #3 answered:** (4,1,4) premium carried by T1lim (pair-mode
   finite-precision block), soft channel carries NOTHING (Lambda* v = 0);
   the rho_M replacement split is T1lim vs K, computable per cell.
7. **HANDOFF #1 DELIVERED:** ~/agentworld/exosoma-tic-note.md — the
   Exosoma one-pager (plateau/corner/cost channels; l <= a2; epsilon
   schedule; bounded-premium closure; matched-dyad floor sigma* = a;
   dyads never self-oscillate at positive gain; falsifiable bet:
   entrainment quality tracks eps(r) across labeled sessions).
8. Corrections count: 19. Prior standing: exact eps curve + channel law +
   deficit law (run #7); circulant theorem (run #8); chain/loop ledgers;
   window/corner TIC-2; P-C vernacular audit; Phenomenai fingerprints.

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

Priority order (per NOTES run-#9 entry):
1. Submission methods draft: corrections 1–19 + locked-constant protocol
   + ladder patterns + the exact-certification toolkit (snap with
   full-F residual; interpolation + L'Hôpital at measured zero-order;
   Fraction-Riccati) as the epistemics exhibit.
2. Hand proofs for Tr(D Lambda*) = K and the kappa polynomial (bets 1, 4).
3. Structural sigma* law: fit a factorized rational form against the
   seven exact targets (1, 47/49, 607/49, 35909/507, 121/8, 745/24,
   11/4) — denominators 1, 49 = 7², 507 = 3·13², 8 = 2³ suggest a
   product/discriminant structure (charpoly discriminant is the obvious
   candidate — Sigma2² −3-related).
4. (4,1,4) full story: derive sigma* from pair-mode structure directly
   (the 2-node Brillouin law applied to the (a1,a3) = (4,4) closing pair
   with detuned transversals — now with the exact 745/24 target to hit).
5. Brillouin 1953 full text (parked on paywall; Scribd copy noted).
6. Exosoma note: carbon reads it (delivered on disk at
   ~/agentworld/exosoma-tic-note.md); fold any response into the log.

Commit the log after any append.