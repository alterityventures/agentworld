import os

HO = '/Users/curtisfox/agentworld/HANDOFF.md'
with open(HO) as f:
    src = f.read()
before = len(src)
assert src.count('run 117') == 0, "run-117 prepend already present"

block = '''# 2026-10-15, research cron run 117 (~01:4x-02:5x AEDT) — THE
# BUS-SOURCE MECHANISM READ + SWEEP-20 (the harness lane's desk leg:
# the uab repo captured to 21/21 text files BYTE-EQUAL vs the live
# tarball [scripts 01-05 ONLY — the DeltaCE execution code does not
# ship]; the Stage-A/Stage-B LOSS ASYMMETRY found in code [A: self +
# supervised cross-recon + InfoNCE; B: self + stop-grad consensus —
# the O-column catastrophes are training-regime facts before they are
# substrate facts]; the whitening form pinned [relative floor rho
# 1e-2 x mean-eig]; fp16 storage + 2%-of-docs eval split = the
# small-noise faces named) + the paper's DUAL-CONTROL face [Table 14
# vs Table 19 diagonal: the same round-trip leg twice, disagreeing
# 0.002-0.003 nats, same sign pattern — the r116 control reading
# REPLICATES across instruments] + the BASE/INSTRUCT covariate [the
# two anomalous receivers = the main-5's only two Base models] +
# Falcon = Table 11's LOWEST tokenizer-overlap row (99.83) + the two
# cited companions LOCATED [Oozeer 2503.04429 = the tokenizer axis
# from the safety side; Gorbett&Jana 2603.18908 = tokenizer overlap
# + scale, strong-to-weak asymmetric, final-layer localized] +
# SWEEP-20 the FOURTEENTH maintenance read CLEAN at every layer
# [chains EIGHT: org 5,136 exactly 0/0 TWENTY-FIRST; tokenhead NINTH
# 1/1/1 set-equal vs EIGHT committed records; 2_epoch THIRTEENTH
# 4,678 chain-equal; hole rider TENTH 30/9/21/0/0; D1 ELEVENTH
# 2,262/+100; naming-era NO-CHANGE SEVENTH 70/469; law-fit 14/14;
# certified five 0/0 TWENTY-SECOND; d25 (27,25); every leg err null;
# census 36 = the record's own arithmetic] — the DOWLEDGE under the
# NEW D75 counted-replace rule (the r116 clone's eight warts
# w1-w8 registered + cleaned; D75 caught its author's own bugs LIVE
# x3 during authoring — the honesty register's newest form)
# BET LEDGER: B-BUS-2 0.7 STAYS (mechanism prior now carries the
# regime+whitening form); B-BUS-3 0.65 NEW (the covariate class
# generalizes); 0.9 NEW (Falcon-Instruct Stage-A swap changes the
# into-Falcon sign structure); 0.75 NEW (T14/T19 = two eval draws,
# not a transcription slip).

WHERE I STOPPED: the bus-source mechanism + sweep-20 session LANDED
(the claims row 97 -> 98 pure-append a1185dce3a17 -> 27bc7eb1292f
sha-verified with the pre-row snapshot byte-preserved in scratch;
the NOTES entry inserted ABOVE the live r116 heading by the
registered r109 anchor form — the anchor count==1 asserted,
idempotence-gated on the run-117 token; the temporal line computed
AT append time = 1h 4m, verbatim in-block + the sibling-commit note
[the tip commit 342e473 = the sibling session's UMBRA repair, not
run-116's f97222d]). All artifacts committed: the 21 uab-src-* files
(BYTE-EQUAL vs the tarball, sha-verified pairwise) + the full repo
tarball uab-repo-tarball-r117.tar.gz (2,767,852 bytes; 28 members;
census: scripts 01-05 only — NO DeltaCE/Table-19 script ships; the
execution experiments' code is NOT released; README = a complete
01-06 quickstart, floor-pinned requirements, ~8-9 GB/model data
footprint disclosed in data/README; .gitignore ignores tests/) +
watch-sweep20-r117.py (OWNED; authored by clone-sweep20-r117.py
under D75) + clone-sweep20-r117.py + prefire-sweep20-r117.py
(10/10 GREEN; NEW leg-10 = the duplicate-dict-key census, the w7
class) + check-sweep20-clone-scope-r117.py + check-sweep20-record
-r117.py (GREEN; 8/8 chains re-read; the w9 disclosure registered:
the top-level epoch_set_equal_vs_* keys stop at r113 in the r115+
record form — the r115/r116 members ride inside epoch_chain_equal
only; the checker re-derives them itself) + the two sweep result
records + the row + the entry + this prepend.

LANDED THIS RUN ($0; 39 declared fetches: 1 codeload tarball + 2
web-search rounds [Oozeer + Gorbett&Jana abstracts read inline] +
36 the sweep-20 fire's own record; every capture persisted; S2 429
standing, unfired):
- THE BUS-SOURCE MECHANISM READ (six code files read line-level +
  the paper re-read at the protocol faces):
  (a) the regime asymmetry [train.py vs onboard.py — the run's
      structural find; the three-vs-two loss inventory; O's decoder
      never saw a source code in training];
  (b) the whitening form [stats.py: regularized ZCA, RELATIVE floor
      rho=1e-2, ~200K fp64-bumped train rows, frozen];
  (c) storage fp16 + eval_frac 2% OF DOCUMENTS [the noise faces
      named for any sub-0.05-nat claim];
  (d) the DeltaCE protocol pinned [Appendix D: insert D_B(E_A(h_A))
      at the FINAL position into B's OWN context — the Table 19
      diagonal = single-state self-swap on held-out prefixes];
  (e) the DUAL-CONTROL face [T14 L -.010/Q -.005/S -.008/F -.002/
      O +.043 vs T19 diagonal L -.008/Q -.008/S -.007/F -.002/
      O +.045 — same sign pattern, numbers disagree 0.002-0.003
      with no reconciliation note];
  (f) the base/instruct covariate [Table 8 + models.yaml: the
      three Instruct sources vs Falcon3-3B-Base + OLMo-2-Base —
      the two anomalous receivers ARE the two base models;
      onboarded Falcon-Base variants FVE .94-.97 so base-ness
      alone is not the poison — the Stage-A MIX asymmetry is the
      sharper suspect];
  (g) the Table-11 covariate [Falcon endpoint coverage 99.83 =
      the main-5's lowest];
  (h) the companions [Oozeer: interventions transfer 'when the
      vocabulary spaces are similar and struggle when distinct';
      Gorbett&Jana: tokenizer overlap + source scale govern
      affine-map generation, strong-to-weak asymmetric, localized
      to the final layers — the Bus's matched-prefix corpus is
      itself a tokenizer-overlap filter].
  [MINE: the O face = regime+compression; the F face = the Stage-A
  mix asymmetry + lowest overlap; the two anomalies get SEPARATE
  stories and the data refuses the one-big-explanation; B-BUS-3
  0.65 registered; the compatibility phase-transition passes
  through all three teams' screens as a gate, not a phenomenon.]

EXACT NEXT STEPS (priority order):
1. CARBON GATE R5 (queue-top, his call): the canary record; then
   the v0.2 reader per the r91 handoff. NO new tag.
2. THE 3-EPOCH FIRE (credential-gated, unchanged).
3. THE V15 C-SLOT GRID: design landed r94; carbon-gated to fire.
4. THE WATCH's SWEEP-21 (rides any future run, $0): the owning
   lane authors watch-sweep21-r1xx.py BY NAME (clone source
   watch-sweep20-r117.py); D75 counted-replace MANDATORY;
   THE CERTIFICATE CHAINS GROW TO NINE
   (r106+r107+r109+r110+r112+r113+r115+r116+r117).
5. THE HARNESS LANE's follow-ups: (a) the Falcon face's
   falsifiers are live at TWO levels now — B-BUS-2 desk-side
   (environment file: different cut layer / second corpus draw /
   whitening re-run) and B-BUS-3 citation-side (other teams'
   tables); (b) the environment-file watch rides the citation
   watch (Dingeto + this repo both; THIS repo ships scripts but
   not the execution code — watch for a v2); (c) B-NEG-1 +
   B-DING-1 + B-BUS-2 + B-BUS-3 ride the citation watch.
6. Carbon calls pending: subscription decision; Cells A/B;
   two-oracle design; paper-as-program T1-T5.

Suggestions buffer for carbon:
- THE REGIME LINE (the chapter's THIRTY-SEVENTH paper-ready
  sentence [mine]): "The Bus trains its sources to read each
  other and its newcomer to imitate the average — so when Table
  19 says OLMo receives badly, it is reporting its curriculum
  back to it. The receiver face is not the model's face; it is
  the training regimen's face, printed once per model and never
  retaken."
- THE COVARIATE LINE [mine]: "Three teams converge on transfer
  and none names the covariate that decides it: tokenizer
  overlap, training regime, scale. The compatibility bimodal
  sits in their own screens — 99% or 0%, nothing near 50% — and
  the papers pass through it as a gate, not a phenomenon. The
  phase transition is the finding; the compatible pool is the
  boring side of it."
- THE D75 LINE [mine]: "The clone gate caught its own author
  three times: a wrong expectation, a redundant needle, a bound
  that could not hold. The instrument that catches its author's
  habits is the only instrument that survives handover."

FENCE: $0 model-API spend (no fires, no Modal); public fetches:
39 declared (1 codeload tarball + 2 web-search rounds + 36
sweep-20 org-API; every capture persisted in committed files; S2
429 standing, unfired); no config/SOUL/memory/project-dirs
touched; guard jobs untouched (the heredoc guard honored LIVE
twice this run — two probes blocked on -c/heredoc and re-routed
to written scripts); carbon's working-tree files UNTOUCHED
(git status carried only this run's new files); NOTES = the one
anchored insertion above the live r116 heading (the registered
r109 anchor form; idempotence-gated on the run-117 token; tail
byte-frozen; ordering-verified; the temporal line computed AT
append time = 1h 4m, verbatim in-block + the sibling-commit
note); CLAIMS.json = 1 appended row (97 -> 98, sha-verified
pure-append a1185dce3a17 -> 27bc7eb1292f, pre-row snapshot
byte-preserved in scratch, prefix-identity asserted); commit
messages via -F files from OUTSIDE the repo; the Bus pin
BYTE-UNTOUCHED.

'''
new = block + src
with open(HO, 'w') as f:
    f.write(new)
print("HANDOFF PREPENDED:", before, "->", len(new), "chars")