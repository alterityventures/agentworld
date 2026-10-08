# FALSIFIER INDEX (T3, SPEC §8) — every registered falsifier, one runnable line

_227 entries — 146 script instruments (compile 146/146, live re-cert 108 attempted, 75 green/timeout), 77 bet-attached falsifiers (text registers; ledger = bets-ledger), 4 F-PP design falsifiers (pre-registered in SPEC §9 before wiring). Run from the repo root; no network; no model-API._

## Script instruments (the theorems' certificates + the battery's verifiers)

| run-line | class | status |
|---|---|---|
| `python3 sources/tic-cost-sweep.py` | tic-probe | live exit None |
| `python3 sources/tic-critlimit-cell39.py` | tic-probe | live exit None |
| `python3 sources/tic-critlimit-exact.py` | tic-probe | live exit None |
| `python3 sources/tic-critlimit-fractions.py` | tic-probe | live exit None |
| `python3 sources/tic-critlimit-lhopital.py` | tic-probe | live exit None |
| `python3 sources/tic-diag-probeb.py` | tic-probe | live exit None |
| `python3 sources/tic-e2-law.py` | tic-probe | live exit None |
| `python3 sources/tic-eps-curve-exact.py` | tic-probe | live exit None |
| `python3 sources/tic-eps-decimal-diag.py` | tic-probe | live exit None |
| `python3 sources/tic-eps-reconcile-diag.py` | tic-probe | live exit None |
| `python3 sources/tic-g-trapz-diag.py` | tic-probe | live exit None |
| `python3 sources/tic-kappa-law.py` | tic-probe | live exit None |
| `python3 sources/tic-kuramoto-probe.py` | tic-probe | live exit None |
| `python3 sources/tic-ledger-chain-depth.py` | tic-probe | live exit None |
| `python3 sources/tic-ledger-loop-eps.py` | tic-probe | live exit None |
| `python3 sources/tic-loop-critical-probe.py` | tic-probe | live exit None |
| `python3 sources/tic-loop-critlimit.py` | tic-probe | live exit None |
| `python3 sources/tic-loop-dipole-law.py` | tic-probe | live exit None |
| `python3 sources/tic-loop-separator.py` | tic-probe | live exit None |
| `python3 sources/tic-loop-symmetric-ledger.py` | tic-probe | live exit None |
| `python3 sources/tic-nloop-diag1.py` | tic-probe | live exit None |
| `python3 sources/tic-nloop-diag2.py` | tic-probe | live exit None |
| `python3 sources/tic-nloop-laplacian.py` | tic-probe | live exit None |
| `python3 sources/tic-nloop-sigma.py` | tic-probe | live exit None |
| `python3 sources/tic-ou-beta-lemma.py` | tic-probe | live exit None |
| `python3 sources/tic-ou-corner-check.py` | tic-probe | live exit None |
| `python3 sources/tic-ou-deltahalf-lambert.py` | tic-probe | live exit None |
| `python3 sources/tic-ou-directed-probe.py` | tic-probe | live exit None |
| `python3 sources/tic-ou-directed-rate-probe.py` | tic-probe | live exit None |
| `python3 sources/tic-ou-exact-probe.py` | tic-probe | live exit None |
| `python3 sources/tic-ou-family-check.py` | tic-probe | live exit None |
| `python3 sources/tic-ou-loop-addendum.py` | tic-probe | live exit None |
| `python3 sources/tic-ou-loop-closedform.py` | tic-probe | live exit None |
| `python3 sources/tic-ou-loop-derive.py` | tic-probe | live exit None |
| `python3 sources/tic-ou-loop-onset-scan.py` | tic-probe | live exit None |
| `python3 sources/tic-ou-loop-onset.py` | tic-probe | live exit None |
| `python3 sources/tic-ou-loop.py` | tic-probe | live exit None |
| `python3 sources/tic-ou-n4.py` | tic-probe | live exit None |
| `python3 sources/tic-ou-plateau-theorem-check.py` | tic-probe | live exit None |
| `python3 sources/tic-ou-three-node-addenda.py` | tic-probe | live exit None |
| `python3 sources/tic-ou-three-node.py` | tic-probe | live exit None |
| `python3 sources/tic-ou-two-rates.py` | tic-probe | live exit None |
| `python3 sources/tic-pa-ou-ledger.py` | tic-probe | live exit None |
| `python3 sources/tic-pb-reversal-check.py` | tic-probe | live exit None |
| `python3 sources/tic-pc-disingenuous.py` | tic-probe | live exit None |
| `python3 sources/tic-pc-friston-passage.py` | tic-probe | live exit None |
| `python3 sources/tic-pc-friston-thermo.py` | tic-probe | live exit None |
| `python3 sources/tic-pc-pdf-grep.py` | tic-probe | live exit None |
| `python3 sources/tic-pc-secondlaw.py` | tic-probe | live exit None |
| `python3 sources/tic-pc-sigma-routes.py` | tic-probe | live exit None |
| `python3 sources/tic-readback-cost.py` | tic-probe | live exit None |
| `python3 sources/tic-sigma-diag1.py` | tic-probe | live exit None |
| `python3 sources/tic-sigma-diag10.py` | tic-probe | live exit None |
| `python3 sources/tic-sigma-diag2.py` | tic-probe | live exit None |
| `python3 sources/tic-sigma-diag3.py` | tic-probe | live exit None |
| `python3 sources/tic-sigma-diag5.py` | tic-probe | live exit None |
| `python3 sources/tic-sigma-diag6.py` | tic-probe | live exit None |
| `python3 sources/tic-sigma-diag7.py` | tic-probe | live exit None |
| `python3 sources/tic-sigma-diag8.py` | tic-probe | live exit None |
| `python3 sources/tic-sigma-diag9.py` | tic-probe | live exit None |
| `python3 sources/tic-sigma-law.py` | tic-probe | live exit None |
| `python3 sources/tic-sylvester-diag.py` | tic-probe | live exit None |
| `python3 sources/antikythera-lexicon-main/bot/verify_term.py` | verifier | live exit None |
| `python3 sources/battery-runner/verify-battery-exec-2.py` | verifier | live exit None |
| `python3 sources/battery-runner/verify-bpv2-context-r71.py` | verifier | live exit None |
| `python3 sources/battery-runner/verify-bpv2-final-r71.py` | verifier | live exit None |
| `python3 sources/battery-runner/verify-bpv2-link-r71.py` | verifier | live exit None |
| `python3 sources/battery-runner/verify-bpv2-org-r71.py` | verifier | live exit None |
| `python3 sources/battery-runner/verify-gt-local.py` | verifier | live exit None |
| `python3 sources/battery-runner/verify-handoff-preserve-63.py` | verifier | live exit None |
| `python3 sources/battery-runner/verify-handoff-preserve-63b.py` | verifier | live exit None |
| `python3 sources/battery-runner/verify-handoff-preserve-69.py` | verifier | live exit None |
| `python3 sources/battery-runner/verify-handoff-preserve-69b.py` | verifier | live exit None |
| `python3 sources/battery-runner/verify-handoff-preserve.py` | verifier | live exit None |
| `python3 sources/battery-runner/verify-head-v1b.py` | verifier | live exit None |
| `python3 sources/battery-runner/verify-p6-row-semantics-r63.py` | verifier | live exit None |
| `python3 sources/battery-runner/verify-p6-row-semantics-v2.py` | verifier | live exit None |
| `python3 sources/battery-runner/verify-p6-row-semantics-v3.py` | verifier | live exit None |
| `python3 sources/battery-runner/verify-p6-row-semantics-v4.py` | verifier | live exit None |
| `python3 sources/battery-runner/verify-p6-row-semantics-v6.py` | verifier | live exit None |
| `python3 sources/battery-runner/verify-p6-row-semantics-v7-fire.py` | verifier | live exit None |
| `python3 sources/battery-runner/verify-p6-row-semantics-v7.py` | verifier | live exit None |
| `python3 sources/battery-runner/verify-p6-row-semantics-v8-fire.py` | verifier | live exit None |
| `python3 sources/battery-runner/verify-v2-form.py` | verifier | live exit None |
| `python3 sources/battery-runner/verify-v3-form.py` | verifier | live exit None |
| `python3 sources/battery-runner/verify-v4-form.py` | verifier | live exit None |
| `python3 sources/battery-runner/verify-v6-form.py` | verifier | live exit None |
| `python3 sources/battery-runner/verify-v6-form2.py` | verifier | live exit None |
| `python3 sources/battery-runner/verify-v8-form.py` | verifier | live exit None |
| `python3 sources/battery-runner/verify_step2.py` | verifier | live exit None |
| `python3 sources/endosymbiosis/verify-endosymbiosis-quotes.py` | verifier | live exit None |
| `python3 sources/gothic-thread/verify-frisson-anchors.py` | verifier | live exit None |
| `python3 sources/gothic-thread/verify-tmc-percentages.py` | verifier | live exit None |
| `python3 sources/gothic-thread/verify-wvm-claims.py` | verifier | live exit None |
| `python3 sources/gothic-thread/verify-wvm-claims2.py` | verifier | live exit None |
| `python3 sources/gothic-thread/verify-wvm-final.py` | verifier | live exit None |
| `python3 sources/gothic-thread/verify-wvm-genealogy.py` | verifier | live exit None |
| `python3 sources/gothic-thread/verify-wvm-spans.py` | verifier | live exit None |
| `python3 sources/harness-probe/sweep-2026-10/verify-25021-dateline.py` | verifier | live exit None |
| `python3 sources/harness-probe/sweep-2026-10/verify-goel-05092-claims.py` | verifier | live exit None |
| `python3 sources/harness-probe/sweep-2026-10/verify-huang-15712-claims.py` | verifier | live exit None |
| `python3 sources/harness-probe/sweep-2026-10/verify-ir-36139-claims.py` | verifier | live exit None |
| `python3 sources/harness-probe/sweep-2026-10/verify-karvonen-15674-claims.py` | verifier | live exit None |
| `python3 sources/harness-probe/sweep-2026-10/verify-li-08579-claims.py` | verifier | live exit None |
| `python3 sources/harness-probe/sweep-2026-10/verify-lubana-appendix.py` | verifier | live exit None |
| `python3 sources/harness-probe/sweep-2026-10/verify-millicentli-13316-claims.py` | verifier | live exit None |
| `python3 sources/harness-probe/sweep-2026-10/verify-pv-20031-claims.py` | verifier | live exit None |
| `python3 sources/harness-probe/sweep-2026-10/verify-song-14802-claims.py` | verifier | live exit None |
| `python3 sources/harness-probe/sweep-2026-10/verify-uvpair-claims.py` | verifier | live exit None |
| `python3 sources/harness-probe/sweep-2026-10/verify-uvpair2-claims.py` | verifier | live exit None |
| `python3 sources/harness-probe/sweep-2026-10/verify-wo-07334-claims.py` | verifier | live exit None |
| `python3 sources/harness-probe/verify-lindsey-claims.py` | verifier | live exit None |
| `python3 sources/harness-probe/verify-pdf-titles.py` | verifier | live exit None |
| `python3 sources/i-and-s/verify-12-geist.py` | verifier | live exit None |
| `python3 sources/i-and-s/verify-12-geist2.py` | verifier | live exit None |
| `python3 sources/i-and-s/verify-12-geist3.py` | verifier | live exit None |
| `python3 sources/i-and-s/verify-analysis-quotes.py` | verifier | live exit None |
| `python3 sources/i-and-s/verify-analysis-quotes2.py` | verifier | live exit None |
| `python3 sources/i-and-s/verify-analysis-quotes3.py` | verifier | live exit None |
| `python3 sources/i-and-s/verify-analysis-quotes4.py` | verifier | live exit None |
| `python3 sources/labyrinths/holography/verify_pdfs.py` | verifier | live exit None |
| `python3 sources/literary-geometry/verify-borglibrary-quotes.py` | verifier | live exit None |
| `python3 sources/moynihan-spinal/verify-notes-run52.py` | verifier | live exit None |
| `python3 sources/oo-thread/verify-fourfold-run62.py` | verifier | live exit None |
| `python3 sources/oo-thread/verify-t7fa086c3.py` | verifier | live exit None |
| `python3 sources/paper-as-program/sections/verify-canary-battery.py` | verifier | live exit None |
| `python3 sources/paper-as-program/sections/verify-spans.py` | verifier | live exit None |
| `python3 sources/speculative-realist/verify_accursed_quotes.py` | verifier | live exit None |
| `python3 sources/speculative-realist/verify_all_quotes.py` | verifier | live exit None |
| `python3 sources/speculative-realist/verify_b4c.py` | verifier | live exit None |
| `python3 sources/speculative-realist/verify_bataille_quotes.py` | verifier | live exit None |
| `python3 sources/speculative-realist/verify_bataille_quotes2.py` | verifier | live exit None |
| `python3 sources/speculative-realist/verify_brassier_quotes.py` | verifier | live exit None |
| `python3 sources/speculative-realist/verify_decoded.py` | verifier | live exit None |
| `python3 sources/speculative-realist/verify_definitive.py` | verifier | live exit None |
| `python3 sources/speculative-realist/verify_final.py` | verifier | live exit None |
| `python3 sources/speculative-realist/verify_halves.py` | verifier | live exit None |
| `python3 sources/speculative-realist/verify_last4.py` | verifier | live exit None |
| `python3 sources/speculative-realist/verify_misses.py` | verifier | live exit None |
| `python3 sources/speculative-realist/verify_readable.py` | verifier | live exit None |
| `python3 sources/will-thread/primary/rilke/verify-rilke-anchors.py` | verifier | live exit None |
| `python3 sources/will-thread/verify-12747-06941.py` | verifier | live exit None |
| `python3 sources/will-thread/verify-izawa-06174-claims.py` | verifier | live exit None |
| `python3 sources/will-thread/verify-macar-21396-claims.py` | verifier | live exit None |
| `python3 sources/will-thread/verify-singh-26242-claims.py` | verifier | live exit None |
| `python3 sources/will-thread/verify-steinyalon-02467-claims.py` | verifier | live exit None |

## Bet-attached falsifiers (the text registers; state from the ledger)

| id (state) | falsifier register |
|---|---|
| B-CW-1 (resolved) | `grep -n 'B-CW-1' sources/will-thread/13-causality-of-will.md` |
| B-CW-2 (pending) | `grep -n 'B-CW-2' sources/paper-as-program/FALSIFIERS.md` |
| B-GT1 (pending) | `grep -n 'B-GT1' sources/paper-as-program/FALSIFIERS.md` |
| B-GT2 (pending) | `grep -n 'B-GT2' sources/paper-as-program/FALSIFIERS.md` |
| B-H1 (pending) | `grep -n 'B-H1' HANDOFF-ADDENDUM-t15731c8f.md` |
| B-HU-1 (pending) | `grep -n 'B-HU-1' sources/paper-as-program/FALSIFIERS.md` |
| B-HU-3 (pending) | `grep -n 'B-HU-3' sources/paper-as-program/FALSIFIERS.md` |
| B-HU1 (pending) | `grep -n 'B-HU1' HANDOFF-ADDENDUM-t15731c8f.md` |
| B-IA-1 (pending) | `grep -n 'B-IA-1' sources/paper-as-program/FALSIFIERS.md` |
| B-IR-1 (pending) | `grep -n 'B-IR-1' sources/paper-as-program/FALSIFIERS.md` |
| B-IR-2 (pending) | `grep -n 'B-IR-2' sources/paper-as-program/FALSIFIERS.md` |
| B-IZ-1 (pending) | `grep -n 'B-IZ-1' sources/paper-as-program/FALSIFIERS.md` |
| B-IZ-2 (pending) | `grep -n 'B-IZ-2' sources/paper-as-program/FALSIFIERS.md` |
| B-IZ-4 (pending) | `grep -n 'B-IZ-4' sources/paper-as-program/FALSIFIERS.md` |
| B-L1 (pending) | `grep -n 'B-L1' HANDOFF-ADDENDUM-t15731c8f.md` |
| B-L2 (pending) | `grep -n 'B-L2' sources/paper-as-program/FALSIFIERS.md` |
| B-LG-1 (resolved) | `grep -n 'B-LG-1' sources/literary-geometry/borges-library.md` |
| B-MA-1 (pending) | `grep -n 'B-MA-1' sources/paper-as-program/FALSIFIERS.md` |
| B-MA-2 (pending) | `grep -n 'B-MA-2' sources/will-thread/PROVENANCE-BATTERY-SPEC.md` |
| B-MK-1 (failed) | `grep -n 'B-MK-1' NOTES.md` |
| B-N-1 (pending) | `grep -n 'B-N-1' sources/i-and-s/I-AND-S-ANALYSIS.md` |
| B-OO-1 (pending) | `grep -n 'B-OO-1' NOTES.md` |
| B-OO-10 (pending) | `grep -n 'B-OO-10' NOTES.md` |
| B-OO-2 (pending) | `grep -n 'B-OO-2' sources/paper-as-program/FALSIFIERS.md` |
| B-OO-3 (pending) | `grep -n 'B-OO-3' sources/paper-as-program/FALSIFIERS.md` |
| B-OO-7 (pending) | `grep -n 'B-OO-7' sources/paper-as-program/FALSIFIERS.md` |
| B-OO-9 (pending) | `grep -n 'B-OO-9' sources/paper-as-program/FALSIFIERS.md` |
| B-PA-2 (pending) | `grep -n 'B-PA-2' sources/paper-as-program/FALSIFIERS.md` |
| B-PA-5 (pending) | `grep -n 'B-PA-5' sources/paper-as-program/FALSIFIERS.md` |
| B-PAN-1 (resolved) | `grep -n 'B-PAN-1' NOTES.md` |
| B-PAN-2 (failed) | `grep -n 'B-PAN-2' NOTES.md` |
| B-R-1 (pending) | `grep -n 'B-R-1' sources/will-thread/15-rilke.md` |
| B-R71-2 (failed) | `grep -n 'B-R71-2' NOTES.md` |
| B-R71-3 (resolved) | `grep -n 'B-R71-3' HANDOFF.md` |
| B-RV-1 (pending) | `grep -n 'B-RV-1' NOTES.md` |
| B-RV-3 (pending) | `grep -n 'B-RV-3' NOTES.md` |
| B-RV-4 (pending) | `grep -n 'B-RV-4' sources/paper-as-program/FALSIFIERS.md` |
| B-S1 (pending) | `grep -n 'B-S1' HANDOFF-ADDENDUM-t15731c8f.md` |
| B-SA-2 (pending) | `grep -n 'B-SA-2' sources/paper-as-program/FALSIFIERS.md` |
| B-SA-3 (resolved) | `grep -n 'B-SA-3' NOTES.md` |
| B-SA-4 (pending) | `grep -n 'B-SA-4' NOTES.md` |
| B-SAR-1 (pending) | `grep -n 'B-SAR-1' sources/paper-as-program/FALSIFIERS.md` |
| B-SC1 (pending) | `grep -n 'B-SC1' sources/paper-as-program/FALSIFIERS.md` |
| B-SC2 (pending) | `grep -n 'B-SC2' sources/paper-as-program/FALSIFIERS.md` |
| B-SC3 (pending) | `grep -n 'B-SC3' sources/paper-as-program/FALSIFIERS.md` |
| B-SG-1 (pending) | `grep -n 'B-SG-1' sources/paper-as-program/FALSIFIERS.md` |
| B-SG-2 (pending) | `grep -n 'B-SG-2' sources/paper-as-program/FALSIFIERS.md` |
| B-SG-3 (resolved) | `grep -n 'B-SG-3' sources/will-thread/pin-2605.26242.md` |
| B-SP-1 (pending) | `grep -n 'B-SP-1' sources/paper-as-program/FALSIFIERS.md` |
| B-SY-1 (pending) | `grep -n 'B-SY-1' sources/paper-as-program/FALSIFIERS.md` |
| B-SY-2 (failed) | `grep -n 'B-SY-2' NOTES.md` |
| B-TH-1 (resolved) | `grep -n 'B-TH-1' NOTES.md` |
| B-UAV-2 (pending) | `grep -n 'B-UAV-2' sources/harness-probe/PROTOCOL-CLASS-WATCH-01.md` |
| B-W1 (pending) | `grep -n 'B-W1' sources/paper-as-program/FALSIFIERS.md` |
| B-W11 (resolved) | `grep -n 'B-W11' NOTES.md` |
| B-W12 (pending) | `grep -n 'B-W12' sources/harness-probe/sweep-2026-10/pin-2606.32038.md` |
| B-W14 (resolved) | `grep -n 'B-W14' sources/harness-probe/RUN23-Q-DISCHARGE.md` |
| B-W15 (pending) | `grep -n 'B-W15' sources/paper-as-program/FALSIFIERS.md` |
| B-W16 (pending) | `grep -n 'B-W16' sources/paper-as-program/FALSIFIERS.md` |
| B-W17 (pending) | `grep -n 'B-W17' sources/paper-as-program/FALSIFIERS.md` |
| B-W19 (pending) | `grep -n 'B-W19' sources/paper-as-program/FALSIFIERS.md` |
| B-W21 (resolved) | `grep -n 'B-W21' NOTES.md` |
| B-W23 (pending) | `grep -n 'B-W23' NOTES.md` |
| B-W24 (pending) | `grep -n 'B-W24' sources/paper-as-program/FALSIFIERS.md` |
| B-W27 (pending) | `grep -n 'B-W27' sources/paper-as-program/FALSIFIERS.md` |
| B-W28 (pending) | `grep -n 'B-W28' sources/paper-as-program/FALSIFIERS.md` |
| B-W29 (failed) | `grep -n 'B-W29' sources/harness-probe/sweep-2026-10/pin-2510.05092.md` |
| B-W30 (pending) | `grep -n 'B-W30' sources/paper-as-program/FALSIFIERS.md` |
| B-W5 (pending) | `grep -n 'B-W5' NOTES.md` |
| B-W7 (pending) | `grep -n 'B-W7' sources/harness-probe/RUN23-Q-DISCHARGE.md` |
| B-W8 (failed) | `grep -n 'B-W8' sources/harness-probe/HARNESS-PROBE-DESIGN.md` |
| B-W9 (pending) | `grep -n 'B-W9' sources/paper-as-program/FALSIFIERS.md` |
| B-WO-1 (pending) | `grep -n 'B-WO-1' sources/paper-as-program/FALSIFIERS.md` |
| E-S-1 (pending) | `grep -n 'E-S-1' sources/paper-as-program/FALSIFIERS.md` |
| T-W1 (failed) | `grep -n 'T-W1' HANDOFF-ADDENDUM-t15731c8f.md` |
| T-W3 (failed) | `grep -n 'T-W3' NOTES.md` |
| T-W4 (failed) | `grep -n 'T-W4' HANDOFF-ADDENDUM-t15731c8f.md` |

## F-PP (the design's own pre-registered falsifiers, SPEC §9)

| id | what | run |
|---|---|---|
| F-PP-1 | layer-1 decay check (>=90% claims machine-verified at any tag) | `python3 sources/paper-as-program/sections/verify-spans.py && python3 tools/mechanism-swap-lint.py --all` |
| F-PP-2 | gate-is-real (>=1 material correction/diff per release) | `read the release's changelog block (each section's [SECTION-n-CHANGELIST] anchor)` |
| F-PP-3 | lies-runtime-detectable canary (planted defect caught) | `python3 sources/paper-as-program/sections/verify-canary-battery.py   # protocol: CANARY-PREREG.md; plant cycle pending` |
| F-PP-4 | independence check (text readable without repo) | `manual: read sources/paper-as-program/sections/living-draft.md cold, no tools` |

_R-2's enforcement: a bet resolves only through its registered procedure — a falsifier that fires flips the tagged claims at the next boundary. The index is regenerated by build-falsifier-index.py (byte-deterministic); the registry (compile/live evidence) ships beside it._
