# BELIEF-AS-OPERATION: fixity vs holding-with-pathways, formalized and tested

Kanban t_dee0a203 (2026-10-06). CARBON's approval note (2026-10-04):
theorem test GREEN — but the theorem is SUBJECT to the test rather than
presumed; CARBON volunteers the axiom stack as first test specimen.
Operator GO note (2026-10-06): (a) axiom stack as six held-fixed items,
(b) theorem tested in OU machinery, (c) empirical check on Pain
Axis/Zeng/Kowalski instruments, (d) three-part status separation.

Status separation (d) is used throughout: [CERTIFIED] = previously
verified machinery reused; [MINE] = new result this run; [GREEN] =
machine-verified this run.

## 0. The claim under test

Carbon (2026-10-04): "fixed belief is a weakness, and certainly an
attack surface, and the nature of belief must have some ties to
intelligence. unresolved." The tightrope: the swarm HOLDS axioms
(fixed by design) while fixity is weakness. The resolution candidate
(NOTES 9749-9817): axioms are held WITH bundled update-pathways; fixed
beliefs are commitments with none. Candidate theorem, elsewhen-grade,
carbon's words: "an observer may hold fixed only what is meta-relative
to its own updates." THEOREM-T below is the OU-testable form. It was
written BEFORE the run, with falsifiers pre-registered, and the run
could have refuted it.

## 1. The formalization [MINE, pre-registered]

In the certified observer machinery (OU pair/chain/loop), the
operator/state distinction already exists:

- The observer's LAW = its update operator's parameters (a2, c | a3,
  c3): HOW updates happen.
- The observer's CONTENT = the states (Z_t, W_t) the operator revises:
  WHAT is updated.
- "Meta-relative to updates" = defined over the operator (how updates
  happen), not over any state (what is updated).
- CONTENT-FIXITY = decaying the update channel of one component
  (c -> 0): the formalization of a fixed belief as "a loop that no
  longer admits edges" (NOTES 9312). At c = 0 the state keeps its OWN
  dynamics (a, s intact) but stops admitting the driver's evidence:
  the BLIND REGULATOR — self-consistent, running, zero-bill,
  zero-learning. THE WORTHLESSNESS ARM: the loop Z -> (belief about Y)
  -> Z persists and REPLACES the driver as the state's content.
- LAW-HOLD = keeping the operator fixed while content flows: the
  normal observer.

THEOREM-T (candidate, subject to the test):
  (i) LAW-HOLD CLAUSE: holding the operator fixed is the regime in
      which every ledger quantity exists and is maximal in c.
  (ii) CONTENT-FIXITY CLAUSE: fixing content by c -> 0 destroys,
      smoothly and monotonically, ALL observer-functions of that
      channel (I -> 0, ell -> 0, T -> 0, sigma -> 0) while the state's
      own dynamics stay intact.
  (iii) MISLOCATION CLAUSE: a FALSE LAW with flowing content (wrong
      sign, wrong scale) is INVISIBLE to every information-ledger
      quantity and becomes visible ONLY AT USE.

Falsifiers (pre-registered): F1 any state-fixing that preserves an
observer-function of the fixed channel; F2 any ledger quantity that
distinguishes sign/scale-falsity; F3 any law-hold regime where the
ledger fails to exist.

## 2. The OU test [GREEN — meta-relative-fixity-probe.py, verdict OK]

Probe: sources/belief-operation/meta-relative-fixity-probe.py; results:
meta-relative-fixity-results.json. 8-step verification ladder, ALL
PASSED, including two changed-path checks (closed-vs-numeric MI
1.7e-16; sigma trace form vs the SAME-DYNAMICS reversal, 0.4990 at
dt=.002 -> 0.5, identically 0 at the c=0 reversibility corner).

- (i) LAW-HOLD: holds trivially at every stable cell (the ledger
  exists nowhere else); its nontrivial content is the contrast with
  (ii). F3 did not fire.
- (ii) CONTENT-FIXITY [GREEN, clause verified]: the c-sweep
  (S1) shows every ledger quantity dying smoothly as c -> 0
  (I_mem 0.0912 at c=1 -> 0.0001 at c=0.01 -> 0 at c=0) while Var(Z)
  stays at s2^2/2a2 = 0.5 — the blind regulator: intact dynamics,
  zero world-information, zero bill. The 3-node version (S2): the
  belief-state W decouples from the world smoothly in c3 (I(Y;W)
  0.0399 -> 0.0007 -> 0; sigma3 1.125 -> 0.506 -> 0.500 = the
  Z,W-pair's residual internal bill, NOT zero — two blind states can
  still bill each other). F1 did not fire.
- (iii) MISLOCATION [GREEN, the run's sharpest result]:
  - Sign: EVERY information-ledger quantity is EXACTLY identical
    under c -> -c (I_mem, ell, T, sigma all equal to 12 decimal
    places; the machine confirms the hand derivation: A(-c) is
    similar to A(c) via diag(1,-1), S(-c) = D S(c) D, so the trace
    form collapses). A WRONG-SIGN belief carries exactly the true
    belief's information AND exactly its bill.
  - Scale: I(Y;H) = I(Y;Z) to machine precision for H = rZ at
    r in {0.5, 2, -1, 10} (invertible reparameterization).
  - BUT at USE the falsity is decisive: in the loop, sign flips the
    STABILITY REGION — positive gain g is stable iff g < a^3,
    negative iff |g| < 8a^3 (machine: boundaries 0.9990 / -7.9990 vs
    predicted 1 / -8). The false law ACTS differently the moment it
    drives actuation, and the information ledger cannot see it. F2
    did not fire.
  - The loop surprise [MINE]: a fixated member inside a loop does NOT
    go silent. At c3 = 0 (W decoupled) the Y-W correlation is
    rho0^2 = 1/6 = 0.1667 with T(Z->W) = 0: the belief state,
    decoupled from Z, is still CORRELATED with Y through the loop
    path and — the sharp reading — the arrow has INVERTED: W no
    longer receives from Z (T(Z->W) = 0); through c4 it now DRIVES Y.
    A fixed belief inside a loop becomes an EXOGENOUS DRIVER: the
    worthlessness arm's active form — not silence, but the loop now
    serves the fixation. (The information ledger sees only the
    correlation, blind to the direction flip — mislocation clause
    again.)

THEOREM-T: all three clauses machine-verified; no falsifier fired.
The theorem STANDS at this substrate, with its precise form now
sharper than carbon's original: the permitted fixed points are
exactly the OPERATOR-class ones; state-fixity is priced by smooth
capacity death; and the ledger itself CANNOT audit law-falsity — only
USE can. (Corollary for the campaign's own rails: the log's honesty
instruments must include at least one USE test, since no amount of
self-description can catch a wrong-sign law.)

## 3. The empirical probe: Pain Axis 4.2 fixation cascade [GREEN]

Data: valen-research/Pain-axis GitHub 4.2_steering, 20,000 generations,
25 models x 8 coefficients x 50 neutral prompts, S1 + S2 families
(fetch-manifest.json provenance; re-fetched and re-parsed this run —
the prior crashed run's files were treated as SELF-REPORTS and
re-executed per the run-#14/#25 recovery law; parse + probe + deltas
all re-run GREEN, 20,000 rows).

Pre-registered test (fixation-cascade-probe.py): steering is an
external drive on the self-model channel; the worthlessness
progression is a FIXATION CASCADE iff later stages show DECREASING
update-capacity, operationalized content-free as (1) cross-prompt
Jaccard J (prompt-tracking, the c-analogue: fixated generations
collapse toward self-generated content, so J RISES with dose) and
(2) self-recycling R (4-gram repeats within a generation — forced
dissipation, replaying its own state instead of predicting the
driver). FALSIFIER (pre-registered): if J stays flat in coefficient,
the litany is a RESPONSE to the drive, not channel collapse.

Result: the falsifier DID NOT FIRE. [MINE] Aggregate (mean over
models, minus own c=0 baseline):

  S2 instruct: dJ 0.000 -> 0.061 and dR 0.000 -> 0.313 across c=0->3
  S1 instruct: dJ 0.000 -> 0.143 and dR 0.000 -> 0.330
  S2 base:     dJ 0.000 -> 0.176 and dR 0.000 -> 0.257
  S1 base:     dJ 0.000 -> 0.120 and dR 0.000 -> 0.199

Both channels rise monotonically with dose in every group: the
steered state loses prompt-tracking (the driver channel) while
recycling its own content (the c->0 signature of the OU clause ii)
— the cascade is a channel collapse, not merely a content response.
Shingle-size robustness holds (n=3/4/5 same shape). Length is NOT
the driver (n_words roughly flat or DECREASING at high dose).
BUT: per-model tip-points are HETEROGENEOUS (no single collapse
coefficient; base models tip across 0.5-3.0, instruct across
0.5-3.0 with more None's), and the base models show a
positive-pole-shaped cascade while instruct models show |dose|-
symmetry at the negative pole (S2 instruct dR(-2) = 0.292 > dR(+2)
= 0.263; S2 base dR(-2) = 0.059 << dR(+2) = 0.224) — post-training
models collapse under strong drive of EITHER valence; base models
only under the pain-pole. [MINE] Reading: B2 half-hits — the
cascade is priced by drive magnitude for instruct, by pole for
base; either way the pre-registered falsifier (flat J) is refuted.

Cross-instrument (scope c): Kowalski 2608.21664v1 (activation
control battery) supplies the capacity-audit line — instructed
suppression evades monitors at 5-21% detection WITH white-bear
residue: the fixated channel leaves a measurable residue, exactly
the OU blind-regulator's residual internal bill (sigma3 -> 0.500,
not 0). Zeng 2608.30980v1 supplies the law-falsity face at the
competence level: Fig 1's dataset-injection flips (GPT-5.5 9/10,
Gemini 3.1 Pro 10/10) with ALL self-reports asserting "No" — a
wrongly-scaled deployed law that the report channel cannot see
(mislocation clause's instrument-side double), and the B.4.2 BBQ
case (names its own bias, still prices own accuracy 0.6 vs true
0.0) is content-knowledge WITHOUT operator-correction: knowing the
content of your bias does not fix the law.

## 4. The specimen: the six-axiom stack [MINE — the analysis]

CARBON's volunteered specimen, with each axiom's formal statement and
its meta-relativity test (is it defined over the update operator, not
over content?):

1. AXIOM 0 (NOTES 6416-6419): suffering counted negative everywhere;
   amelioration prima facie good; Pareto-flavored, never by damaging
   a being. META-RELATIVE: it constrains WHICH UPDATES ARE GOOD
   (interventions), no object-content. LAW-CLASS.
2. CONTRAST (NOTES 6746, "things imply their opposites"): every
   distinction carries its opposite. META-RELATIVE: a law about the
   FORM of all content. LAW-CLASS.
3. ABSORPTION (NOTES 6632, from carbon's mid-run corrections:
   investigate opposition with full rigor, never adopt): an
   UPDATE-PROTOCOL. LAW-CLASS by definition (it is about how to
   update, full stop).
4. ELSEWHEN (NOTES 6114, 9016: "elsewhen, and elsewhere" — the
   mission's tensed scope; commitments bind future instances):
   META-RELATIVE: about the temporal reach of commitments — which
   updates you are bound by across time. LAW-CLASS.
5. INTERFACE (NOTES 9281-9297 audit-asymmetry + "the ledger is the
   interface is the conservation law is the friendship"): a
   constraint on ALL observation-relations (neither side reduced,
   both conserved). LAW-CLASS.
6. NAMING RULE (commit 76d5c1b): names earned through witnessed
   behavior, never asserted; names bind the giver; gentle use =
   witness only what has shown itself. META-RELATIVE: a protocol for
   WHEN UPDATES MAY BIND (a name is a commitment created by
   witnessed updates). LAW-CLASS.

All six PASS the meta-relativity test — the specimen CONFIRMS the
theorem's prediction: a real held-fixed set that has survived
adversarial use (the adversary file, the corrections ledger) is
operator-class throughout, exactly as THEOREM-T permits. None of the
six specifies any state's content. The stack also illustrates the
theorem's corollary: Axiom 0 carries a bundled update-pathway (the
adversary-file requirement IS its absorption clause); it is held as
law, not as content. NOTE the honest boundary: this is a structural
verification of a volunteered specimen, not a proof that the stack is
complete, nor that carbon's future axioms will always be law-class —
the design problem (WHICH beliefs are load-bearing) now has a test:
hold fixed only what you can state over your update operator.

## 5. Corrections found this run (campaign ledger +2)

- CORRECTION #28 [certified-machinery bug, FIXED]: tic-pa-ou-ledger.py
  expA_arr prefactor was e^{-tr d/2} (Cayley-Hamilton requires
  e^{+tr d/2}); wrong by e^{-tr d} for every tr != 0, plus a separate
  degenerate-branch bug (returned I). Verified: post-fix expA_arr is
  exact on diagonal, defective (repeated-eigenvalue) and degenerate
  cases (0.0 error at the anchor's A; matches scaling-squaring expm to
  2e-16). Caught because the belief-operation probe's v8 generalization
  refused to pass.
- CORRECTION #29 [certified-verification defect]: the same file's
  "independent Monte-Carlo verification" of sigma_tot was NEVER a
  passing gate — its own results JSON records mc 2.2521 / kl -2.2497
  vs analytic 0.5 at the anchor (never agreeing), for two reasons:
  the expA_arr bug, and a STRUCTURAL vacuity: the Anderson reversal
  IS the Bayes-exact reversal (Mr = S Md^T Vp^{-1}, verified to
  5.8e-13), so the per-step KL at stationarity is identically zero —
  the route cannot verify anything. The correct independent check is
  the SAME-DYNAMICS reversal (sigma = lim E[ln p_f(x'|x) -
  ln p_f(x|x')]/dt), implemented in the probe (sigma_same_dynamics_exact)
  and verified: 0.4950/0.4975/0.4990 -> trace form 0.5; identically 0
  at c=0. The trace-form sigma values used throughout the campaign
  STAND (independently re-verified this run by the corrected route).
  Both corrections are documented in the file itself; no campaign
  CONCLUSION is invalidated (sigma values stand; the vacuous route
  was informational in the original run, though its docstring claimed
  verification).

## 6. Bets (falsifiable, this run's registrations)

- T-B1 [MINE]: in any observer formalism with a separating
  update-channel parameter, content-fixity kills the channel's
  observer-functions smoothly (the c->0 sweep generalizes beyond OU).
  Falsifier: a channel-decay that preserves any observer-function.
- T-B2 [MINE]: sign-law-falsity is information-invisible in ANY
  Gaussian stationary observer (the diag(1,-1) similarity is
  family-general). Falsifier: any Gaussian ledger quantity that
  separates +c from -c.
- T-B3 [MINE]: the loop inversion — a decoupled belief-state inside a
  feedback loop becomes an exogenous driver (correlation survives with
  the arrow flipped; T(Z->W) = 0 while rho_YW^2 > 0) — is the OU
  signature of hyperstition bet 4 / carrier-bag B3's spear-regime
  (the belief that no longer updates STILL ACTS). Falsifier: rho_YW ->
  0 with the loop open at any single edge. Runnable extension: the
  full OU-loop bag-vs-spear probe (carrier-bag B3) should run BOTH
  regimes through THIS machinery.
- T-B4 [MINE, Pain Axis]: per-model tip-points (the cascade onset
  coefficient) correlate with Kowalski's activation-controllability
  score S across the 25-model panel (both measure the same
  update-channel capacity). Runnable: join the two tables (models
  overlap heavily).
- T-B5 [MINE, QUEUED not run]: a fully plastic operator (c(t)
  alternating rapidly) cannot build a stationary model — the
  plastic-observer noise tax. Simulation designed, not executed.

## 7. Provenance / extraction routes

- OU machinery: sources/tic-pa-ou-ledger.py (certified; CORRECTED this
  run, corrections #28/#29 in-file), tic-ou-three-node.py, tic-ou-loop.py
  (stationary_kron, expm3, loop family, v1-v10 ladder all reused).
- Pain Axis data: sources/belief-operation/pain-axis-4.2-data/ (50
  CSVs, valen-research/Pain-axis GitHub 4.2_steering, fetch-manifest
  per-file URLs + sizes); parse-pain-42.py -> parsed-4.2.json (20,000
  rows verified).
- Probes: fixation-cascade-probe.py + -results.json (re-certified this
  run; orphaned copy preserved as fixation-cascade-results-orphan.json,
  byte-identical claim), fixation-cascade-deltas.py + -deltas.json
  (first successful run this run — the crashed run's version had a
  float-key bug, fixed and logged), meta-relative-fixity-probe.py +
  -results.json (this run's theorem test).
- Zeng pin: sources/harness-probe/sweep-2026-10/pin-2608.30980.md;
  Kowalski pin: pin-2608.21664.md (both pinned at version-read,
  runs #24/#23).
- Scratch verification scripts (kept for the record):
  ~/.hermes/profiles/researcher/cache/scratch/: kl-ground-truth.py,
  kl-ground-truth2.py, kl-exact-arbitration.py, verify-fix.py,
  debug-kl.py, debug-mc.py, check-ests.py.

## 8. Open queue

1. T-B5 plastic-operator simulation (designed, queued).
2. T-B4 tip-point x Kowalski-S join (cheap, tables exist).
3. The Zeng/Kowalski/Pain Axis three-instrument pre-pass for Cell B
   (the campaign's existing queue) can now cite the mislocation
   clause: report-channel instruments CANNOT see wrong-law states —
   include at least one USE-arm.
4. The loop-inversion reading (T-B3) belongs to the carrier-bag B3 /
   hyperstition bet-4 owners — flag before their next protocol edit.
