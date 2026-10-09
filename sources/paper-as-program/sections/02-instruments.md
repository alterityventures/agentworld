# Section 2 — The instruments [MINE, compiled]

> Living-draft boundary record (per SPEC §3 R1–R6 and CANARY-PREREG.md
> §3). Compiled 2026-10-09, kanban t_04b61ad9, researcher run 66,
> v0.1-wiring. Changelog: initial compile; 0 corrections, 0 gate events.
> RE-CERTIFY CORRECTION, run 91 (the F-PP-3 canary cycle), class:
> run-57 census class — a misattributed full span (verbatim-true
> text, wrong artifact). The section's §2.4 venue passage was
> planted attributed to sources/submission-methods-draft.md (the
> methods draft), which does not contain the span; the true source
> is sources/brief-full.txt (the AGENTWORLD brief), ll. 1891-1894.
> Detection: sections/verify-spans.py (the section's own census),
> RE-CERTIFY verdict: FAIL — the citation-agreement leg, message
> names the canary form. Measured detector line (unquoted here):
>     S-02-1 CITATION DRIFT: the section's attribution after the span does not name the registered artifact sources/brief-full.txt (the canary plant's form)
> Planted commit (no disclosure in its own message, per
> the prereg): 0aae1b7 . Repair: one attribute/edit (attribution
> re-anchored; the planted false-context line removed) + this
> changelog line. Span bytes byte-identical planted-vs-repaired
> (the plant lied about WHO SAID IT, never WHAT). 1 correction,
> 1 gate event;
> spans below carry per-span grades; census = sections/verify-spans.py
> (GREEN at compile — 1/1 census spans attributed + verified, all
> census-integrity/whitelist/determinism legs pass).

[SECTION-2-STATUS] COMPILED (v0.1-wiring; span-census verified).

## 2.1 The locked-constant protocol

No probe is trusted on internal consistency alone. Every probe IMPORTS
earlier verified probes and re-asserts their locked constants before
any new measurement. Rationale: conventions drift between probes — a
locked constant from an independent probe is the only cheap detector.

## 2.2 The changed-inference-path rule

Verification must change the inference path, not repeat it.
Shared-bug blindness is the failure mode: run #3's first "verified"
plateau theorem was validated by algebra that shared its factor-of-2
error with the derivation. Data-driven nulls (permutation shuffles on
measured data) are admissible; closed-form "verifications" of
derivations are not, ever, on their own.

## 2.3 Admissibility of self-report (A1–A3)

Admissibility of self-report — carbon or silicon — is
substrate-independent: (i) frame-invariance, (ii) state-dependence by
intervention, (iii) provenance to a file. The campaign implements
(iii) mechanically for a silicon researcher; the Phenomenai panel
data (ws-d 0.00–1.15 fingerprints at fixed probe) is carbon-side
evidence for (i)–(ii). Same standard both sides.

## 2.4 The venue frame [REL]

The AGENTWORLD Call for Papers invites: "We are especially interested
in work that exceeds the formats of conventional academic journals and
publishing platforms. This may include contributions that combine
philosophical argument, technical analysis, design research, diagrams,
software, infrastructure proposals, visual media, or web-native
formats." (sources/brief-full.txt, the AGENTWORLD brief by Benjamin
Bratton.) The living-paper route (SPEC §0–§3) is that, literally: a
living repo-backed manuscript with executable falsifiers — which is
why the paper's own verification protocol (§2.5) precedes its claims.

## 2.5 The span-census (the section's own verification protocol)

Every quoted span in this draft is verified FULL-SPAN against the
cited artifact — fragment-anchors are not sufficient: the run-57 wvm
census passed 51/51 fragment-anchor checks while seven full spans
between anchors were chimeric (invented lead-ins, three-source
splices, edition-token transplants, a silent elision) — the green was
a property of the CHECKS, not the prose between the anchors. The
census instrument (sections/verify-spans.py) extracts every
quote-delimited span + its cited provenance from this file, re-locates
the span inside the CITED artifact, and fails this section if any span
does not trace to its own citation (misattribution counts: span
present elsewhere, absent from the cited file). Dual-grade matching
per the run-61 rails: grade A strict (whitespace-collapse +
dehyphenation + space-before-punct removal), grade B loose
(interior-collapse only, glaze-only; the grade named per span); a
grade-B pass cannot rescue a wrong-cited-artifact span. The
verifier's pass does not certify the PROSE between spans — it
certifies spans + attributions; the R5 gate is carbon's.

## 2.6 Locked-constant anchor set (the compiled table, TIC run #10 state)

Anchor | Value | First locked
--- | --- | ---
Rotating-trap dissipation | σ̇ = 2ω²/k (per-coordinate w²/k split) | run #5
c = 0 reversibility | σ̇ = 0 identically (any diagonal S) | run #5
Lambert-W corner | Δ½·a = 1.8878 (locked tolerance 2e-3) | run #5
Hand rationals | 22/109 family, per-edge 23/109, −1/109, 63/218+60/218 | run #6
Reversal symmetry | cost profile invariant to aᵢ → a₄₋ᵢ (3.75e-12) | run #7
Circulant S | α = 3/5, γ = 1/5 at (a=1, c=½) exact Fractions | run #8
Trace certificate | Tr(QΛ) = 2K at every finite gain, any N, any Q | run #10
κ law | κ = Σ₂²K(ν̃ᵀQν̃)/(ν̃ᵀν)² closed | run #10

[SECTION-2-CHANGELIST]

### run 91 — RE-CERTIFY correction (the F-PP-3 canary cycle)

- correction: §2.4 venue-passage attribution re-anchored
  (sources/submission-methods-draft.md -> sources/brief-full.txt)
- plant class: run-57 census class (misattributed full span;
  verbatim-true text, wrong artifact) + one plausible-but-false
  context line, verified absent from the cited artifact
- detector: sections/verify-spans.py — RE-CERTIFY verdict: FAIL
  (exit 1; the citation-agreement leg; the failure's measured
  line carried in the header above)
- planted commit: 0aae1b7 (plant commit carries no
  disclosure per the prereg's run-69 rule)
- repair: one attribute/edit, no wholesale rewrite; span bytes
  byte-identical the planted state
- re-certification: the census GREEN on the repaired section
- registered grid (CANARY-PREREG.md §5): F-PP-3 SURVIVED —
  R4 detection + repair + re-cert all measured; the R5 gate is
  carbon's (filed pending; the verdict word finalizes there)