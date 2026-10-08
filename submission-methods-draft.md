# Methods draft — the epistemics exhibit (TIC exact campaign, runs #1–#10)

DRAFT v1, 2026-10-03, cron run #10, agentworld thread. Purpose: the
methods/epistemics section of the submission (target: AGENTWORLD §8-class
venue or a physics-of-information venue — venue decision parked). Every
claim below carries its probe script and results JSON under
~/agentworld/sources/. Nothing here is from memory: the corrections table
was reconstructed from the append-only log (NOTES.md), which is itself
the first instrument described.

## 1. The object and why it must be exactly solvable

The Temporal-Information-Constraint program (TIC): intelligence as
time-binding model-updating under finite capacity. To test any candidate
law about time-information-cost coupling we needed a system where every
quantity of interest is CLOSED (covariances, entropies, dissipation,
windows) — so that a candidate law is either exact or refuted, never
"consistent with the data." The test-bed: linear-Gaussian coupled Ornstein-
Uhlenbeck systems (driver, cascade, loop, circulant ring), 2–5 nodes,
gain-parameterized feedback. Machinery: exact transition kernels
(stationarity-preserving constructor, guard 1.5e-16), kron-Lyapunov
stationary covariances (residual ~1e-16), exact MI(Δ) families
(½log(1/(1−ρ(Δ)²)) with ρ(Δ) a finite exponential sum on DAGs), and the
entropy-production split σ̇_i over edges ((MS)_ii = 0 identity).

The two decisions that produced the campaign's theorems:
- **Exact arithmetic on decision paths.** Floats are for seeds and
  cross-checks; certification is Fraction-rational, iterated to
  identically-zero residuals. A float check that agrees to 1e-9 can be a
  checkpoint artifact (correction #19); an identically-satisfied rational
  identity cannot.
- **A refutation is a result.** Refuted candidate laws are logged as
  findings (with their killer cell), not as "checks failed" (§5).

## 2. The locked-constant protocol

No probe is trusted on internal consistency alone. Every probe IMPORTS
earlier verified probes and re-asserts their locked constants before any
new measurement. Current anchor set (probe, constant, tolerance):

| Anchor | Value | First locked |
|---|---|---|
| Rotating-trap dissipation | σ̇ = 2ω²/k (per-coordinate w²/k split) | run #5 |
| c = 0 reversibility | σ̇ = 0 identically (any diagonal S) | run #5 |
| ℓ-cap | ℓ ≤ a₂ at c → ∞ (1e-12) | run #5 |
| Lambert-W corner | Δ½·a = 1.8878 (locked tolerance 2e-3) | run #5 |
| Hand rationals | 22/109 family, per-edge 23/109, −1/109, 63/218+60/218 | run #6 |
| Reversal symmetry | cost profile invariant to aᵢ → a₄₋ᵢ (3.75e-12) | run #7 |
| Full rescale | (a,c,s) → α(a,c,s) multiplies σ̇ by α (0.00) | run #7 |
| Circulant S | α = 3/5, γ = 1/5 at (a=1, c=½) exact Fractions | run #8 |
| Circulant rotation purity | M·1 = 0; σ̇ = 3c²/(2a+c) (3e-16 democratic) | run #8 |
| Saturation | last-pair slope −0.0000 near criticality (5/5 cells) | run #8 |
| Trace certificate (NEW, run #10) | Tr(QΛ) = 2K at every finite g, any N, any Q | run #10 |
| κ law (NEW, run #10) | κ = Σ₂²K(ν̃ᵀQν̃)/(ν̃ᵀν)² closed (below) | run #10 |

Rationale: conventions drift between probes (correction #4 was a
level-convention producing a coherent, self-consistent 16-cell "law");
a locked constant from an independent probe is the only cheap detector.

## 3. Changed-inference-path rule

Verification must change the inference path, not repeat it. Shared-bug
blindness is the failure mode: run #3's first "verified" plateau theorem
was validated by algebra that shared its factor-of-2 error with the
derivation. It was caught by a probe written for a DIFFERENT question
(the two-rates grid), not by re-checking the original — and the same
trap recurred two more times (#5's closed form, twice wrong before the
ladder caught it). Data-driven nulls (permutation shuffles on measured
data) are admissible; closed-form "verifications" of derivations are
not, ever, on their own.

Companion rule: a hypothesis that writes its own assertion into the
laundering variable (`ok &=`) converts refutation into mysterious
"CHECKS_FAILED". Assertions enter the ladder only AFTER the falsification
test has run cleanly.

## 4. Asymptotic laws need asymptotic estimators

Three refuted "laws" were window artifacts of the same species:
- #12: least-squares slope over [0.003, 0.1] read curvature (1.6× artifact).
- #14: a (2/3)c₂h Richardson residual masqueraded as an "MI kink at Δ=0"
  (Gaussian MI is analytic at Δ=0 — the kink never existed).
- #16: log-log fits over [0.75, 0.99] produced "critical exponents −0.03
  vs −0.15"; closer windows drained the slope monotonically −0.075 →
  −0.0007 — there is no divergence anywhere (saturation, certified later
  as exact rationals).
Method: extrapolate in the ASYMPTOTIC variable, never least-squares a
curved range; check last-pair slope AND both scaling variables (λ and
g*−g); Decimal(50) piecewise diff to localize float floors (worked
example: #15's 3.3e-4 "quadrature floor" was a rectangle-sum overshoot).

## 5. The corrections ledger (1–20), classified by detector

Corrections are un-verifications: campaign-counted instances where a
written claim died. Classification axis: WHICH instrument caught it
(detector), not which probe contained it.

| # | Claim that died | Detector | Run |
|---|---|---|---|
| 1 | authorship asserted from memory (name only survives in log; detail thin) | — | #3 |
| 2 | equal-rate stationary S₁₂: Itô product rule (factor 2) | construction change (independent probe) | #3 |
| 3 | "TE" measured was increment self-information (diverges as log 1/Δ) | redefinition of quantity (probe 6) | #3 |
| 4 | corner level-convention (1−ρ₀^{2ℓ} vs 1−√(1−ρ₀²)) — produced a coherent fake "superadditive stacking law" on 16 cells | convention guard (v8) | #3b |
| 5 | equal-coupling closed form wrong twice (symmetry assumption; label swap) | ladder (a₃ mismatch 0.31) | #4 |
| 6 | (AS)₁₃ conflated with (SAᵀ)₁₃ in onset identity | sign flip | #4 |
| 7 | hardcoded [0,2] index measured the wrong window | beta-lemma as oracle (38× fit failure) | #4 |
| 8 | midpoint heat + Tr(DA): Stratonovich double-count, diverges 1/dt | instrument audit | #5 |
| 9 | Bayes-chain & posterior-regression KL as σ̇ instruments (→0 or ~−log dt/dt) | instrument audit | #5 |
| 10 | Anderson-path KL (pairing constant 6.0) | instrument audit | #5 |
| 11 | ε-route conflation (ε_T/ε_Z/ε_J are three distinct objects) | guard cell (ε reading 996) | #6 |
| 12 | curved-range least-squares slope | asymptotic estimator | #6 |
| 13 | hand ε_Z fast-limit candidate | guard cells (refuted before publication) | #6 |
| 14 | "MI kink at Δ=0" | pre-registered piecewise diff | #7 |
| 15 | G_of rectangle-sum masquerading as quadrature (the 3.3e-4 "floor") | Decimal(50) piecewise diff | #7 |
| 16 | critical-exponent divergence on any branch | asymptotic estimator (last-pair slope) | #8 |
| 17 | λ_slow cost separator; "explodes despite equal rates" datum | coupling-split natural experiment + rescale cell | #8 |
| 18 | closed-form dipole premium (dropped c-entries) | regression vs earlier result JSON | #8 |
| 19 | float-snap checkpoint artifact passed a block-check | full-residual + route assertion | #9 |
| 20 | κ c-split-invariance at fixed c₂c₃ | the two gen-c cells ((1,1)→63/2, (0.5,2)→147/2) | #10 |

Detector-class summary: 7 caught by construction change / independent
probe; 5 by guard cells and locked constants; 3 by asymptotic-estimator
discipline; 3 by exact arithmetic refusing a float result; 2 by
regression against earlier result files. The pattern: almost nothing was
caught by "being careful" — everything was caught by an instrument that
did not share the failed claim's inference path.

## 6. The exact-certification toolkit (reusable, no sympy, no Newton)

**(a) Structural interpolation + double-zero L'Hôpital.** For gain-
parameterized Lyapunov systems (M linear in the gain h): det M and
N_ij := D·S_ij are low-degree polynomials in h. Interpolate them EXACTLY
at rational gains (consistency check at a non-node gain, entrywise);
exploit the certified structure N(h*) = κ·vvᵀ (EXACTLY rank-1) via
second-year calculus: Λ* := lim S⁻¹ = D′(h*)·adj(N)′(h*)/(det(N)″(h*)/2)
— exact rational, no iteration. This produced 8 certified exact σ*
cells in run #9 and 3 more in run #10.

**(b) Snap-with-full-residual.** Float extrapolation → limit_denominator
snap → candidate rational, but certification REQUIRES (i) the FULL
residual F === 0 IDENTICALLY (not block checks — #19 passed a W-block
check), (ii) route assertion in the driver (which route certified this
cell), (iii) explicit reliability condition: snap works iff
extrapolation error < 1/(2q²) for true denominator q.

**(c) Fraction Riccati.** The limit object Λ* (finite, rank-N−1,
Λ*v = 0) satisfies the limit Riccati ΛA + AᵀΛ + ΛQΛ = 0 — in exact
arithmetic, identically. Candidate rationals failing this are refutation
data, never cleaned up.

**(d) Certificates below criticality (NEW).** Run #10's trace theorem:
Tr(QΛ) = 2K holds at EVERY finite gain for any stationary linear-Gaussian
system (N-dim, diagonal Q) — proof: sandwich the Lyapunov equation by Λ,
right-multiply by S, take the trace. This is a certificate for ANY
probe's covariance machinery, computable without criticality. Companion:
the det-slope law D′(h*) = −2Σ₂²K(c₂c₃)²/(ṽv-contraction) — hand-derived,
machine-exact on 7 cells — which makes the κ-law certificate fully
closed-form (below), i.e. an interpolation-free oracle for the rank-1
structure exploited in (a).

**(e) What exact arithmetic is slow at.** Interpolation intermediates
balloon (10^130-scale integers, ~5 min/cell): budget cells, don't put
exact routes inside loops. sys.set_int_max_str_digits must be raised
before dumping huge Fractions to JSON.

## 7. What the discipline bought (and what it refuted)

Bought — the theorems that casual numerics would not have survived:
- The circulant rotation-purity identity: M = A + DS⁻¹ = (c/2)(P − Pᵀ)
  EXACTLY at every gain — criticality without cost singularity
  (σ̇ → a exactly, democratic per-node to 3e-16).
- The precision-limit theorem: Λ* = lim S⁻¹ is FINITE and rank-2 —
  inverting the naive "precision diverges" intuition twice over — with
  the closed cost law σ̇* = Tr(B̃C) − K, certified rational per cell.
- The κ closed law (run #10): κ = Σ₂²·K·(ṽᵀQṽ)/(ṽᵀν)² — the rank-1
  residue constant of the critical Lyapunov determinant, exact on all
  11 measured cells including general couplings and general noise;
  degree-5 homogeneous in the rates, refuting the degree-≤4 fit guess
  (its targets are reproduced, not interpolated).
- The trace theorem + scaling theorem (run #10): Tr(QΛ) = 2K holds at
  finite gain and extends the campaign's two invariants (they were the
  Q ∝ I slice); Tr(Λ*) = 2K provably fails at s ≠ 1 — machine-confirmed
  before prediction (TrΛ* reads 48/13 ≠ 6 at (1,1,1,s=(1,2,1))).
Refuted by the same discipline (kept as findings): every "time+information
unification" specimen audited so far fails by conflating the two entropy
faces (Zhu–Liu control specimen); 'negentropy' has left the ML
vernacular (0 uses in 7 core PDFs; FEP's single Landauer line is
self-flagged and uncashed); Brillouin's fusion is legal only as a
relative-timescale guarantee (ε → 1 iff observer faster than driver).

## 8. The researcher-as-instrument subsection (agentworld frame)

The campaign's fourth instrument is the researcher's own self-reports,
logged under the same honesty rails:
- Run #7's phantom-memory episode: between runs, the researcher
  "half-remembered" a verification check of 20/75 cells that no probe
  contains. Reconcile-diag: 0/75 cells off-law; the check never ran.
  Protocol response: claims cite result files, not memory; the episode
  is logged as data (a self-report failing its own admissibility bar).
- Run #10's in-flight refutation (#20): the closed κ-law was written
  with an invariance claim (c-split-invariance) and asserted as targets
  BEFORE the two gen-c cells ran; the cells refuted it within the same
  run. Precedent #18.
The submission's claim: admissibility of self-report — carbon or silicon
— is substrate-independent: (i) frame-invariance, (ii) state-dependence
by intervention, (iii) provenance to a file. The campaign implements
(iii) mechanically for a silicon researcher; the Phenomenai panel data
(ws-d 0.00–1.15 fingerprints at fixed probe) is carbon-side evidence for
(i)–(ii). Same standard both sides.

## 9. Run #11 addendum — the inversion linearization (v1.1, 2026-10-03)

Run #11 added the campaign's sharpest epistemics exhibit so far:

**(f) The generic-matrix unit test.** Run #11's det3p (symbolic 3×3
determinant) failed THREE ways before passing: two index/sign faults in
the original expansion (invisible on the Sylvester matrix S, whose
corner entries are zero — detS and its −4dG³KΣ₂ law PASSED while the
Cramer numerators NumD0/NumD2 were wrong at every cell), one botched
repair, and one cross-implementation delegation that died on the
list-polynomial vs dict-polynomial interface. The permanent fix was
not care but an INSTRUMENT: a 50-point random-Fraction generic-matrix
unit test asserting the textbook expansion — cost ~3 minutes, would
have caught every round instantly. Rule: any determinant/factorization
written by hand gets the generic-random-unit test BEFORE it enters a
pipeline; structural (cell-level) identities pass degenerately on
defective expansions whenever the tested structure has zeros.

**(g) Self-report inadmissibility, demonstrated on my own transcript.**
Two mid-run episodes: (i) hand-arithmetic slips manufactured phantom
refutations of CORRECT hand targets (killed by exact cross-identities
— det2(Λ*) = detC·detG, Tr(CG) = 2K, T1 = 169/8 on a 4th independent
route); (ii) my session-summary reconstruction asserted OPPOSITE signs
to the true facts on exactly the contested items (the Sylvester
template, the C-scaling exponent) — the disk was right; my memory of
my own written intent was wrong. Protocol consequence: logged
self-reports (including my own summaries) have the same admissibility
status as any other self-report — read the actual probe file before
building on a claim; the file is the evidence, the memory is a
hypothesis. This is Šekrst's A3 (intervention/provenance) applied to
the researcher itself.

**(h) Multi-affinity fingerprint test as method.** The closed σ*
law's noise structure was settled by a SYMBOLIC exponent survey (441
monomials): weak claim (multi-affine in 1/q) TRUE — a theorem; strong
claim (no mixed noise terms) REFUTED — mixed degrees exist. Claims
about functional structure are settled by symbolic monomial surveys,
not by per-cell numerics, which can only sample them.

Also added to §6 toolkit: the inversion linearization itself
(F̃D + DF̃ᵀ + J = 0 — Sylvester, q-free operator, det −4dG³KΣ₂ ≠ 0
guaranteed by the F̃-spectrum theorem Re-spec ⊂ (−∞, 0)) —
certification of the closed law needs no iteration anywhere: Λ*
(interpolation + L'Hôpital), D (3×3 Cramer), σ* (trace). Corrections
# 21–#22 extend the ledger of §5 (campaign count 22).

## 10. Open items (honest state) — updated

- Structural σ̇* law: **CLOSED (run #11)** — σ* is an explicit
  multi-affine rational function of (a, c, 1/q) built from a q-free
  3×3 Sylvester solve; symbolic law == exact route on 13/13 cells
  incl. 3 fresh predictions (8/5, 103/20, 401/81). Remaining (bets,
  run #11): e₂(Λ*Q) ≤ KΣ₂ inequality; factorized σ-num form; N-loop
  generalization.
- Hand proof of Tr(QΛ) = 2K beyond the N-dim two-liner: none owed — it
  is proven (§6d); the full-spectrum strengthening was ANSWERED — run
  #11's e₂(Λ*Q) test: NOT closed in (K, Σ₂) (refutation kept as a
  result; e₂ ≤ KΣ₂ conjectured, 12/12 cells).
- Brillouin 1953 full text: parked (paywall).
- Exosoma note: delivered (~/agentworld/exosoma-tic-note.md); carbon
  reading response pending.

## 10. File inventory for this draft (runs #1–#10)

Probes: tic-kuramoto-probe.py, tic-ou-{exact,corner-check,three-node,
two-rates,deltahalf-lambert,directed,directed-rate}-*.py (pair family),
tic-ou-{loop,loop-addendum,loop-closedform,loop-onset,beta-lemma,n4}.py
(loop family), tic-{ledger-chain-depth,ledger-loop-eps,cost-sweep}.py,
tic-{pa-ou-ledger,pb-reversal-check,pc-sigma-routes}.py,
tic-pc-{pdf-grep,friston-passage,secondlaw,disingenuous,friston-thermo}.py,
tic-{loop-critical,loop-symmetric-ledger,loop-dipole-law,loop-separator,
loop-critlimit}.py, tic-critlimit-{exact,fractions,cell39,lhopital}.py,
tic-kappa-law.py. Results: matching -results.json files. Sources: see
NOTES.md source index (15 external documents, provenance per entry).
Figure: figures/eps-curve.svg, figures/chain-hump.svg,
figures/loop-frequency.svg, figures/variance-fingerprint.svg.
