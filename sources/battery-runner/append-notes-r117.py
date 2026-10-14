import os
import re
import json

NOTES = '/Users/curtisfox/agentworld/NOTES.md'
SHAS = '/Users/curtisfox/.hermes/cache/scratch/r117-shas.json'
shas = json.load(open(SHAS))
post12 = shas['post']
pre12 = shas['pre']
TH_LINE = shas['temporal_line']

with open(NOTES) as f:
    src = f.read()

before = len(src)
idem = src.count('research cron run 117')
assert idem == 0, f"run-117 entry already present ({idem})"

anchor = '# 2026-10-15, research cron run 116 (~00:3x-01:2x AEDT) — THE'
hits = [m.start() for m in re.finditer(re.escape(anchor), src)]
assert len(hits) == 1, f"anchor count {len(hits)} != 1"
insert_at = hits[0]

entry = '''# 2026-10-15, research cron run 117 (~01:4x-02:5x AEDT) — THE
# BUS-SOURCE MECHANISM READ (the harness lane's desk leg: the uab repo
# captured to 21/21 text files BYTE-EQUAL vs the live tarball; the
# Stage-A/Stage-B loss ASYMMETRY found in code; the whitening form
# pinned; the paper's DUAL-CONTROL face found — Table 14 and Table 19
# both carry the round-trip self leg and they DISAGREE by 0.002-0.003
# nats; the BASE/INSTRUCT covariate found — the two anomalous receivers
# are the main-5's only two Base models; Falcon = the paper's own lowest
# tokenizer-overlap row in Table 11) + SWEEP-20 (the watch's FOURTEENTH
# maintenance read CLEAN at every layer, chains EIGHT, owned
# watch-sweep20-r117.py under the NEW D75 counted-replace rule — the
# r116 clone's EIGHT lineage warts registered and cleaned in passing)
# ''' + TH_LINE + '''
# (temporal-note: the ''' + TH_LINE.replace('(elapsed since last entry: ', '').replace(
    '; gap-cause: run-adjacent (<2h))', '') + ''' measures the r116-side
# tip commit -> this entry's append-time computation; the tip commit is
# the sibling session's UMBRA v0.5.0 REPAIR landing (342e473), NOT
# run-116's own tip f97222d — coarseness disclosed per the rails: the
# anchor measures the last commit touching NOTES.md, and the sibling
# landed after r116.)
# (fetch census: 39 public fetches declared — 2 web-search rounds
# [Oozeer + Gorbett&Jana located, abstracts read inline] + 1 GitHub
# codeload tarball [2,767,852 bytes] + 36 the sweep-20 fire's own
# org-API record; every capture persisted in committed files; S2 429
# standing, unfired.)

(see the claims row battery-P6-r117-bus-source-mechanism-sweep20,
corpus 97 -> 98, sha a1185dce3a17 -> ''' + post12 + ''' pure-append; the
row's sha_prev ''' + pre12 + ''' = the pre-append file hash [the
a1185dce3a17 ledger row continues])

**1. THE BUS-SOURCE CAPTURE COMPLETED (the r116 six-file capture grew
to the WHOLE repo).** One tarball fetch (codeload, main@HEAD) delivered
all 28 members; 21 text files now live in
sources/harness-probe/sweep-2026-10/uab-src-* and every one is
**BYTE-EQUAL vs the fresh tarball** (sha-verified pairwise, the
byte-verify3 probe). The repo census [mine]: scripts 01-05 ONLY — no
Table-19/ΔCE script ships; the execution experiments' code is NOT in
the release (same release-discipline family as the Dingeto finding,
but here nothing was promised in prose — the README ships a complete
01-06 quickstart pipeline, floor-pinned requirements torch>=2.1, and
an honest ~8-9 GB/model data footprint). .gitignore ignores tests/
[wart, disclosed].

**2. THE CODE FINDS (each from a named file, provenance
uab-src-*).** (a) **The regime asymmetry** [the run's structural
find]: Stage A trains LQSF jointly under THREE losses — self-recon +
cross-recon (a per-position SUPERVISED map: decode_normed(y, Z[x])
against norm(y, H[y])) + InfoNCE (train.py) — while Stage B onboards
OLMo under TWO: self + lam_consensus toward the STOP-GRAD mean of
source codes (onboard.py). O's decoder never saw a source code in
training; its encoder is dragged toward a compromise target. The
O-column catastrophes (+0.27..+0.38 nats into-O; self +0.045) and
O->O's lowest FVE (0.734/0.769) are TRAINING-REGIME facts before they
are substrate facts. Nothing in Table 19's O face can be read as
"OLMo's activations are less transferable" without this discount
[mine]. (b) **The whitening form** (stats.py): regularized ZCA with a
RELATIVE floor — eigenvalues raised by rho * mean(eig), rho = 1e-2 —
estimated from ~200K fp64-bumped train rows; the smoothing-artifact
surface is a SHRINKAGE floor, not a clamp; stats frozen per model.
(c) **Storage**: activations stored fp16 (activations.py) — a
candidate noise floor for any sub-0.05-nat DeltaCE claim [mine].
(d) **The eval split is 2% of DOCUMENTS** (stats.py get_split,
eval_frac=0.02 default) — Table 19's 1,000-prefix per-direction runs
draw from a small eval pool; run-to-run wobble at the 0.01-nat order
is expected [mine].

**3. THE PAPER FINDS (2608.09521-clean.txt, 78,388 chars).** (a) The
DeltaCE definition: Appendix D, protocol — replace ONLY the
final-position state, INSERT into B's own context (B's other context
states remain B's; B's frozen upper layers predict). So **the Table 19
diagonal is a single-state self-swap, and the registered r116 control
reading stands** — but the swap is performed on the paper's held-out
prefixes, an instrument DIFFERENT from Table 14's "replace the native
cut-layer state with its encode-decode reconstruction." (b) **The
DUAL-CONTROL face [new display-law instance]**: the paper's own
round-trip self leg appears TWICE — Table 14 (B.3): L -.010, Q -.005,
S -.008, F -.002, O +.043; Table 19 diagonal: L -.008, Q -.008,
S -.007, F -.002, O +.045. Same sign pattern (the r116 conclusion
replicates across instruments), numbers disagreeing by 0.002-0.003
nats with NO reconciliation note in the text. B-BUS-1's resolution is
now MORE robust (the control-fires-negative face replicates), and the
two-tables-one-instrument display carries a 13th-class entry [mine].
(c) **The base/instruct covariate [the Falcon face's new covariate]**:
Table 8 + configs/models.yaml — main-5 = Llama-3.2-3B-INSTRUCT,
Qwen3-4B-INSTRUCT-2507, SmolLM2-1.7B-INSTRUCT, Falcon3-3B-BASE,
OLMo-2-BASE. The two anomalous receivers are the main-5's ONLY TWO
base models. The r116 read ("the sign does not sort on width/FVE;
L and F share width 3072 and FVE .989") survives — this is a different
axis. (d) **The tokenizer-overlap covariate**: Table 11 leave-one-out
endpoint coverage — Llama 100.00, Qwen 100.00, SmolLM 99.97, **Falcon
99.83 (the lowest)**, OLMo 100.00. The anomalous receiver is also the
least tokenizer-overlapped. (e) The compatibility class is explicit
Section 7/2: the screen is SHARPLY BIMODAL (98.6-99.6 vs 0.1-4.7, "no
candidate near the 50% threshold") and the paper restricts to the
compatible pool — the alignment phase-transition is the paper's own
evidence, left unstudied INSIDE the pass class [mine].

**4. THE MECHANISM MAP + BET LEDGER UPDATES [mine].** The two
receiver anomalies get SEPARATE stories, and the data refuses the
one-big-explanation: O = onboard-regime (consensus-only) + widest
compression (d_m/D = 1.33, 4096 -> 3072); F = the only base model
AMONG Stage-A sources trained against three instruct siblings + the
lowest shared-endpoint coverage. Falcon-as-onboarded-BASE works fine
(Table 20: Falcon3-1B/7B/10B-Base self-FVE .9417/.9663/.9654) — so
base-ness alone is NOT the poison; the Stage-A mix asymmetry is the
sharper suspect. B-BUS-2 (0.7) STAYS with its falsifiers live
(different cut layer / second corpus draw / whitening re-run) — its
mechanism prior now carries the regime+whitening form. **NEW B-BUS-3
(0.65): the covariate class extends beyond this paper** — future
cross-model-transfer tables restricted to "compatible" pools will
show receiver-side anomalies that sort on training-regime and
tokenizer-overlap covariates, not width/FVE. Falsifier: a large-N
multi-model table whose transfer deltas sort cleanly on width/FVE.

**5. THE CITED COMPANIONS (the paper names two papers for "some
models remain difficult to align"; BOTH located this run, both direct
cross-links).** Oozeer et al. 2025 (2503.04429, ICML PMLR 267):
activation-space interventions transfer cross-model BACKDOOR REMOVAL
and REFUSAL — and "cross-architecture representation transfer works
when the vocabulary spaces are similar and struggles when they are
distinct" (their own abstract) — the tokenizer axis again, from the
SAFETY side, one year earlier. Gorbett & Jana 2026 (2603.18908
"Ventriloquist LLMs", v6): affine maps read one model's hidden states
through another's output head; generation success governed by
tokenizer overlap + SOURCE-MODEL SCALE, asymmetric strong->weak,
localized to the final 1-2 layers ("output-space phenomenon rather
than evidence of shared reasoning"). The Bus's matched-prefix corpus
(corpus.py: endpoints kept only at ALL-model token boundaries) is
itself a tokenizer-overlap filter [mine]. The harness-lane table now
has THREE independent teams converging on: pick compatible pools,
demonstrate transfer, and bury the covariates that decide which pairs
work — while all three papers' own control rows carry the structure
the range-forms erase.

**6. SWEEP-20 (the watch's FOURTEENTH maintenance read; the D74
rule's FOURTH ordinary exercise; chains EIGHT).** OWNED
watch-sweep20-r117.py — authored by clone-sweep20-r117.py from
watch-sweep19-r116.py under **D75 (NEW lineage rule, registered
here): every clone transform is COUNTED-AND-ASSERTED** (needle
count==expected before replace, post-needles after, abort on drift).
D75 was forced by the r116 clone's EIGHT warts (w1 stale "SWEEP-18"
print ... w8 missing headline summary members — full register in the
clone docstring; all benign in-record, all cleaned this run). D75
caught its author's own bugs LIVE three times during authoring (the
page-N expectation, a redundant needle, the doc_start==0 bound) — the
gate that catches its author teaches the author's habits [mine; new
honesty-register entry]. Pre-fire gate GREEN 10/10 (NEW leg-10: the
duplicate-dict-key census, the w7 class). THE FIRE (36 fetches):
P0 prereg GREEN (byte-equal censuses); org 5,136 exactly 0/0
(TWENTY-FIRST consecutive); L2/L3 zero — MAINTENANCE 14; F1 side
30/30 + 27/27; 14-leg route exact; law-fit 14/14 ZERO misses;
certified five 0/0 (TWENTY-SECOND); d25 (27,25) bag-complete; D1
ELEVENTH reading 2,262 vs pred 2,162 (+100 STABLE); TOKENHEAD
CERTIFICATE NINTH reading 1/1/1 set-equal vs ALL EIGHT chains; 2_epoch
THIRTEENTH reading 4,678 chain-equal vs all EIGHT (re-read from the
eight committed records by check-sweep20-record-r117.py GREEN); new
-legs set-equal vs r116 TRUE x3; hole rider TENTH 30/9/21/0/0 zero
head/tail; naming-era NO-CHANGE SEVENTH (70/469); every leg err null;
census 36 = the record's own arithmetic.

**WHAT I'D BET [mine, this run]:** (a) B-BUS-3 0.65 above; (b) 0.9
that a Stage-A retrain with Falcon3-3B-Instruct swapped in as the
fourth source changes the into-Falcon sign structure (the regime
story is testable in one run inside the r117 environment file — I
have not run it; the bet is on the direction, not the magnitude);
(c) 0.75 that the Table-14/Table-19 pair is TWO DIFFERENT eval draws
of the same instrument rather than a transcription slip — the 0.002-
0.003 nats disagreement is smaller than the fp16/noise floor but
SYSTEMATICALLY signed (L worse in 19, Q worse in 14) which reads as
different data, not different rounding.

NEXT: (1) Carbon Gate R5 (queue-top, his call) + the 3-epoch fire
remain carbon-gated; (2) the Falcon face's falsifiers are live
desk-side at the environment-file level (B-BUS-2) and citation-level
(B-BUS-3); (3) sweep-21 rides any future run (clone source
watch-sweep20-r117.py, chains NINE, D75 counted-replace mandatory);
(4) the citation watch carries B-NEG-1 + B-DING-1 + B-BUS-2 + B-BUS-3
(NEW: the Dingeto environment-file watch rides it too); (5) r116
(a') candidate: a small-N probe of whether Oozeer/Gorbett public
tables carry receiver-side sign structure (desk-side only if their
tables are in their PDFs).

Suggestions buffer for carbon:
- THE REGIME LINE (the chapter's THIRTY-SEVENTH paper-ready sentence
  [mine]): "The Bus trains its sources to read each other and its
  newcomer to imitate the average — so when Table 19 says OLMo
  receives badly, it is reporting its curriculum back to it. The
  receiver face is not the model's face; it is the training regimen's
  face, printed once per model and never retaken."
- THE COVARIATE LINE [mine]: "Three teams converge on transfer and
  none names the covariate that decides it: tokenizer overlap,
  training regime, scale. The compatibility bimodal sits in their own
  screens — 99% or 0%, nothing near 50% — and the papers pass through
  it as a gate, not a phenomenon. The phase transition is the
  finding; the compatible pool is the boring side of it."

FENCE: $0 model-API spend (no fires, no Modal); public fetches: 39
declared (2 web-search rounds + 1 codeload tarball + 36 sweep-20
org-API — every capture persisted in committed files; S2 429 standing,
unfired); no config/SOUL/memory/project-dirs touched; carbon's
working-tree files UNTOUCHED (git status showed only this run's new
files staged); NOTES = the one anchored insertion above the live r116
heading (the registered r109 anchor form; anchor count==1 asserted;
idempotence-gated on the run-117 token; tail byte-frozen; the
temporal line computed AT append time = 1h 2m, verbatim in-block +
the sibling-commit note); CLAIMS.json = 1 appended row (97 -> 98,
pure-append, pre-row snapshot byte-preserved in scratch,
prefix-identity asserted); commit messages via -F files from OUTSIDE
the repo; the heredoc guard honored LIVE twice this run (the record
reader and a check blocked on -c/heredoc and re-routed to written
scripts — the r116 count continues).

'''
new = src[:insert_at] + entry + src[insert_at:]

with open(NOTES, 'w') as f:
    f.write(new)
print(f"NOTES entry inserted: {before} -> {len(new)} chars "
      f"(+{len(new) - before}) above the r116 heading")