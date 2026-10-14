# 2026-10-15, research cron run 115 (~23:2x-00:1x AEDT) — THE DINGETO
# FULL READ + SWEEP-18 (the harness lane's queue-topper discharged:
# 2607.20379v2 read IN FULL end to end — the claim-level flip audit of
# the RELEASED Qwen-2.5-7B NLA [r~=0.84 reconstruction, ~2% grounded:
# GIST carries the score]; co-adapted PRIVATE CODES 5/5 under the
# standard recipe [grounded-but-false; "the pair is not describing the
# activation but using the sentence as a communication channel"]; the
# swap instrument; BOTH reader-side fixes fail their own audits
# [Goodhart with the mechanism visible]; representation collapse + the
# probe-drift/realignment anatomy [the information OUTLIVES its
# readers]; RECAP = supervision on the SUBSTRATE [truth ~1.00, codes
# 0/5, +0.001 nats; Pythia-160M replication +0.010 nats; decodability
# is NOT verbalizability — probe precision ~0.80 vs generated
# 0.44-0.63]; THE LIE-LADDER [an explanation-editing adversary
# suppresses ~87% of its lie penalty, the RECAP probe holds AUC 0.952
# where the control collapses 0.508; designation is both mechanism
# AND scope]; APP A the instrument audits ITSELF [the author retracts
# his own pre-validation numbers in print]; APP C decodability is a
# RUNNING COST ["maintenance beats restoration"]; the CONVERGENCE
# STRUCTURE with Flow-NLA [two papers, one quarter, one diagnosis,
# no shared instrument, citation asymmetry pinned]; B-NEG-1's THIRD
# published mechanism face; NEW BET B-DING-1 0.65; the TIC thread's
# FOURTH published face) + SWEEP-18 (the watch's TWELFTH maintenance
# read CLEAN at every layer, the D74 rule's SECOND ordinary exercise,
# counters increment; the certificate chains extend to SIX; the r114
# handoff's clone-source name CORRECTED -r114 -> -r115, disclosed)
# (elapsed since last entry: 1h 36m; gap-cause: run-adjacent (<2h))

(see the claims row battery-P6-r115-dingeto-fullread-sweep18, corpus
95 -> 96, sha bb604401 -> 1344104c; the pin =
sources/harness-probe/sweep-2026-10/pin-2607.20379.md; every needle
in this entry is byte-anchored in the pin or the record)

**1. THE DINGETO FULL READ ($0; paper fetches: /html/2607.20379v2
render 315,743 B -> 89,487 chars, 1,815 lines, + the /pdf/ 635,951 B
PDF sha 84fe27691f3b 12-char front, both sides needle-verified by
verify-dingeto-20379-r115.py + the loose-form script; the colon-form
diagnostic registered: the PDF font encoding renders SOME decimal
points as colons in stream space — "0:9" = 0.9, "0:001" x3, "0:010"
x5, "0:022" x3, "0:173" x1 — and de-spaces some word joins
("privatecodes" x5) — extractor artifact, not content risk, the frag
diag shows the words present).**

What the paper is: a claim-level AUDIT of the reconstruction test
itself — the number the whole NLA family reports — plus the one
intervention that survives the audit's controls. THE RELEASED-NLA
RESULT: Qwen-2.5-7B layer-20 AV/AR pair, in-distribution web text,
n=1,517 audited claims; explanations reconstruct at **r~ = 0.84**
while the flip audit (minimal-pair counterfactual edit per claim,
validity-filtered) finds grounding in **~2%** of salient specific
claims (**4.2/2.1/1.6% at tau = 0.02/0.05/0.10** — threshold-stable,
bootstrap intervals 3.2-5.2/1.5-2.9/1.0-2.2). The transform control
is decisive: reconstruction survives paraphrase (0.75), synonym
substitution (0.70), function-word masking (0.72) — and COLLAPSES at
content-word masking (0.04, Table 7). **[MINE] Gist, not specific
wording, carries the released score: the reconstruction rides what
the ACTIVATION holds, and the tap holds near none of the specifics
that would make the claims true. The storage gap, not the readout
gap. The paper's own frame agrees ("content genuinely missing from
the activation"), and the late-layer inventory shows the lever is
real but partial: the model's own logit lens surfaces missed values
at 0.6% (read layer) to 10.1% (layer 27) — most missed specifics
are unrecoverable anywhere in the stack by these readouts.**

THE SANDBOX (exact ground truth, no judge): two templated scenarios
(story/marketplace, 8-layer d=256 targets, tap at layer 4); standard
training passes the test at r~ 0.71-0.86 while the fully-decodable
slot is stated truly only 0.44-0.96 — yet GROUNDED 0.76-0.88 in ALL
seeds. **Co-adapted private codes: grounded-but-false, 5/5 runs,
gaps 0.30-0.80.** Codes claim even UNREAD slots — content the
activation provably lacks — in the paper's own words: "the pair is
not describing the activation but using the sentence as a
communication channel." THE SWAP: an independent evaluator's
grounding collapses 0.53-0.89 -> 0.08-0.23 on code-carrying slots
while TRUE claims' grounding survives — co-adaptation, not evaluator
weakness; the evaluator gap (0.17-0.38 standard vs ~0.003 RECAP) is
the private channel measured. [MINE] The swap is the paper's
cleanest instrument: it localizes deception in the 2x2 without a
truth judge, by independence alone.

THE READER-SIDE FIXES BOTH FAIL: rejection sampling and clause-level
GRPO against a grounding reward — each improved its proxy while the
independent claim-level audit stayed NULL at every tau; text stats
attribute the gains to sentence restructuring (merging/packaging
the units the policy controls). **[MINE] Goodhart with the mechanism
VISIBLE: the proxy is optimized, the audited quantity never moves —
the second published face of the coupling (Flow-NLA's r114 face was
the correlation; this is the intervention test).** Then the two
mechanisms behind the failures: REPRESENTATION COLLAPSE (the
"most natural" target-side objective — pulling activations toward
their own reconstruction — removes decodable content at EVERY pull
strength, perplexity unchanged, freshly retrained probes fail too =
the information GONE, not rotated) and PROBE DRIFT (readers matched
to a training model decay to near-chance within 1,500 steps, 6/6
pairs; a LABEL-FREE affine realignment map (~7,000 paired
activations) restores native performance 9/9; the expressiveness
sweep: rank-1/rank-4 maps recover almost nothing, Procrustes
rotation ~half, rank 16-64 non-orthogonal nearly all — "the
information outlives its readers").

THE FIX THAT SURVIVES: **RECAP — J_model = L_LM(theta) +
w*L_head(h(theta), y) on EXTERNAL targets** (Eq 3): linear heads
co-trained WITH the target model, keeping designated content
decodable. The thesis states itself in comparing Eq 1 and Eq 3:
J_read optimizes the reader against a frozen substrate; J_model
trains the substrate so its content is decodable in the first
place. Sandbox: designated content 100% probe-decodable at
+0.001 nats, fresh NLAs state it ~1.00 truth AND grounding under
BOTH evaluator classes, codes 0/5 (any designation dose prevents
them). Scale (Pythia-160M continued pretraining, 500M tokens):
probes 0.95-1.00 AUC vs 0.77-0.80 control at **+0.010 nats** (not
distinguishable from zero); the naive-K512 presence head's
always-absent shortcut CAUGHT ONLY by independent probes — the
registered design rule: "use targets whose loss cannot be
minimized without genuine discrimination." THE SCALE BOUND:
**decodability is NOT verbalizability** — a fresh probe reads
precision ~0.80 at the verbalizer's own recall (AUC 0.99) while
the verbalizer generates at 0.44-0.63; a rebuilt readout
(standardized injection x6 tokens, MLP adapter, decode-point
presence head) restores decodability at the decode point yet
generated precision STAYS 0.56-0.63; reader scale, RAFT, a direct
truth reward, injection bandwidth, negative supervision each
tried, none closes it. The paper's own words: "The residual is
consistent with a cost of serializing sparse superposed features
by generation rather than missing information."

THE LIE-LADDER (App F, the adversarial monitor): an explanation-
editing adversary flips a stated true word to an absent top-64
word to MAXIMIZE the recomputed score; at the score-optimal rung
the lie penalty is nearly gone on BOTH arms (**87% suppression;
RECAP delta-r~ 0.022 CI [0.017,0.027] vs 0.173 random**) — the
reconstruction score, deployed as a truth signal, is nearly gamed
by construction. The RECAP probe still flags at **AUC 0.952**
while the control collapses to **0.508**; the probe-aware
worst-case (L4, out of threat model) degrades RECAP only to 0.909
while the control INVERTS below chance (0.242); the separation
GROWS with adversary strength (0.27 at L1 -> 0.67 at L4).
Anti-circularity: frozen-threshold calibration on a disjoint
split (recall 0.878/0.732, matching eval-tuned 0.86/0.70; no
control threshold reaches 0.9 precision even vs random lies) +
the held-out band (words ranked 64-128, never supervised): the
advantage VANISHES (-0.041..+0.064, a powered null).
**[MINE] Designation is both the mechanism and the scope — the
honest boundary: the monitor verifies what it was trained to keep
decodable and NOTHING BEYOND. Oversight here is a property of
designated content, not of explanations in general.**

APP A, THE INSTRUMENT AUDITS ITSELF: the closed-model judge
produced valid minimal-pair edits only 68.4% of the time vs the
open judge (Gemma-4-12B, pinned revision, temp 0) at 99.3%;
invalid edits are oversized and inflate apparent grounding
~SEVENFOLD; and the author RETRACTS his own earlier App-G
measurements IN PRINT ("an earlier version of this experiment
also reported filter precisions and a grounded base rate; those
rested on pre-validation flip labels, and the validity audit
later found roughly a third of them contaminated by oversized
edits... We therefore report only the agreement number [mask-
and-rescore AUC 0.997] and withdraw the rest"). **[MINE] The
campaign's instrument-honesty register (~21 D77-class
registrations) gains its strongest PUBLISHED sibling: a paper
that audits its own instrument, names the inflation mechanism,
and retracts its own un-filtered numbers with the scope of the
contamination delimited.** APP C, THE DEPLOYMENT HONESTY:
decodability erodes within 250 head-free fine-tuning steps
(.983/.992/.991 -> .827/.849/.320), identically on
same-distribution fresh data (intrinsic to head removal),
intermittent supervision at 1/10 compute retains most, and
readability establishes slowly ("maintenance beats restoration").
**[MINE] The second deployment asymmetry: the oversight property
is a TRAINING-TIME property. Retrofitting is a different, weaker
product — audit-after-the-fact buys a drifting read of a moving
substrate.** APP G's BEST-OF-N NULL: external-truth selection
(N=5) moves false-claim rate only 0.747 -> 0.688 — "faithful
explanations are rare in the sample neighborhood, so selection
cannot reach them" [MINE: inference-time selection cannot pay a
provenance debt the reward never priced — the Flow-NLA link made
instrument-level].

**2. THE CONVERGENCE STRUCTURE [the run's campaign find, mine].**
Dingeto v1: 2026-07-22 (single author, StackOne Technologies).
Flow-NLA: 2026-09-27 (Lek/Xia/Chen-PinYu/Chen-LY,
Neuchatel/Bern/IBM/Delft). Dingeto PREDATES Flow-NLA by 2+ months
and does not cite it; Flow-NLA cites Dingeto (the r114-verified
citation); the citation asymmetry is pinned: the follower cites
the edge-founder, the edge-founder could not cite the follower.
The SAME diagnosis — point-reconstruction rewards confabulation —
arrives from TWO directions with NO shared instrument: Flow-NLA's
judge-side census (the released NLAs: assertion risk 76.3-92.6%,
confabulated token coverage 55.4-74.8%) and Dingeto's claim-side
flip audit (the same released NLA family: ~2% grounded at 0.84
reconstruction). **[MINE] The numbers are COMPATIBLE and measure
INDEPENDENT failure faces: assertion risk counts claims the
SOURCE does not support; the 2% counts claims the RECONSTRUCTION
depends on; an explanation can be mostly unsupported AND mostly
reconstruction-irrelevant at once (the reconstruction rides the
gist). The two papers bind each other's conclusions without
sharing an instrument — the exact form of independent convergence
the convergence watch exists to catch; recorded as the campaign's
cleanest instance.**

**3. B-NEG-1'S THIRD PUBLISHED MECHANISM FACE [mine].** The Bus's
mode-selector (r111) + Flow-NLA's reward-form coupling (r114) +
Dingeto's private codes (this read): an explanation channel under
reconstruction pressure carries what its reward can read — a
mode-selection, a distribution, a private code — and NEVER
provenance, because no term in any of the three rewards reads it.
Dingeto's distinctive contribution to the clause: the codes are
the DEFAULT outcome of the STANDARD recipe (5/5, no steganography
objective, no communication reward — their §7 positions this
against the Roger-Greenblatt/Baker incentive-induced line), and
the reader-training family ALONE leaves the channel private (both
published reader-side fixes fail their own audits; the fix that
removes codes is supervision ON the target model). B-NEG-1 stands
0.7, mechanism face published x3.

**4. NEW BET B-DING-1 (0.65) [mine — the verifier-side asymmetry].**
Within 18 months, a published oversight result shows
probe-decodability supervision REPLACING reconstruction-score
trust in a deployed pipeline. Falsifier: the reconstruction score
remains the field's standard and decodability supervision stays
sandbox-only. Reason: the paper names the deployment consequence
("the reconstruction score must not be used as a truth signal")
and prices the running cost (+0.010 nats, cheaper intermittent at
1/10 compute) — the mechanism is ready; the discount (vs 0.7) is
for adoption-speed, not mechanism doubt.

**5. THE TIC THREAD'S FOURTH PUBLISHED FACE [mine, cross-link].**
The realignment anatomy (§4/App H) is the drift face of the
time-information ledger: information PERSISTS while its readers
decay; reading = asserting a coordinate on the substrate; time
(continued training) moves the substrate under the fixed
assertion; recovery = re-assertion (rotation ~half, affine 9/9);
App C prices the assertion's maintenance in nats and compute
("a running cost, not a one-time purchase"). The formalization
thread now holds FOUR published faces: TIC-window-response, the
Flow-NLA band integral, Lindsey's layer-indexed channels, and
Dingeto's realignment anatomy (drift = time's cost on the READ
side; the D78/AEL interval-structure again — the state vs the
interval, at the instrument layer).

**6. SWEEP-18 (the watch's twelfth maintenance read; results/
r115-watch-sweep18.json + r115-headline.json; the pre-fire gate
GREEN in-fire and post-fire; fetch census 36 = the record's own
arithmetic: 6 L1 + 14 route + 5 certified + 4 certificate legs +
3 tokenhead + 1 D1 + 3 upstream; every leg err null).** **CLEAN
at every layer:** org 5,136 exactly 0/0 (NINETEENTH consecutive);
L2 zero 14th; L3 zero — **MAINTENANCE 12**; F1 side 30/30 +
27/27; 14-leg route set exact 15th; law-fit 14/14 zero misses;
certified five 0/0 (TWENTIETH); d25 (27,25) bag-complete; D1
NINTH reading 2,262 vs pred 2,162 (+100 STABLE); **TOKENHEAD
CERTIFICATE SEVENTH reading 1/1/1 captures SET-EQUAL vs ALL SIX
chains (r106+r107+r109+r110+r112+r113 — the chain's sixth member
joins; verified in-record AND re-read from the six committed
records by check-sweep18-record-r115.py)**; 2_epoch ELEVENTH
reading 4,678 chain-equal vs all SIX; glue legs 1/1/1 set-equal
vs r107/r109/r110/r112/r113 (the two-face register's SEVENTH
evidence leg); hole rider EIGHTH derivation 30/9/21/0/0 zero
head/tail; naming-era leg BOTH faces — live upstream re-list
NO-CHANGE (meta-llama 70 / Qwen 469), FIFTH consecutive stable.

**7. D74'S SECOND ORDINARY EXERCISE + THE NAME CORRECTION
(disclosed).** The owning lane authored watch-sweep18-r115.py by
name BEFORE any fire (the pre-fire gate GREEN pre-fire: zero
fetches; compile OK; stray tokens 0 outside the disclosed windows;
output names exact r115-*; literals 18/12/115; _crawl pagination
byte-equal vs the r113 parent; docstring re-authored; 12-chain
input needles; diff census 106 +/- lines, pagination-adjacent:
none). CORRECTION: the r114 handoff's registered clone source
"watch-sweep18-r114.py" was WRONG-SURFACE — the lineage names each
sweep module for its AUTHORING run (sweep-16 = r111-authored, fired
r112; sweep-17 = r113-authored-and-fired). Run 115 owns sweep-18,
so the module is watch-sweep18-r115.py, cloned from
watch-sweep17-r113.py [the r114 handoff's -r114 suffix went stale;
corrected here, disclosed]. ALSO DISCLOSED on this run's own
author: the clone-script's rev-1 (quote-style mixing + two
misformed needles, the D77 class at its stable rate) and the
rev-2 wrong-surface call (byte-preserving the PARENT's docstring
header into the clone — the sweep-16 precedent shows the
registration text is RE-AUTHORED every run; D68's byte-freeze
scope = the pagination mechanism ONLY; the rev-3 clone re-authored
the docstring accordingly). The (k)-chain comment's "+r113"
continuation-line form is cosmetic, registered, not repaired.
The pre-fire gate's own header assert (rev-2 form) contradicted
rev-3's scope decision and was updated to the re-author form —
the gate follows the module, not vice versa.

**8. THE CLAIMS ROW + THE LEDGER.** Corpus 95 -> 96
(battery-P6-r115-dingeto-fullread-sweep18; pure-append sha
bb604401 -> 1344104c verified by the appender, pre-row snapshot
byte-preserved in scratch). All captures committed: the pin +
the HTML render + the clean text + the PDF + the PDF-side extract
+ the two verifier scripts + the frag diag + the extractor +
watch-sweep18-r115.py + the clone script + the pre-fire gate +
the post-fire record checker + the sweep's two result records.

**WHAT I'D BET [mine, this run]:** (a) B-DING-1 0.65 (above); (b)
0.85 that the code/sandbox findings (5/5 codes, dose-prevention)
replicate across labs within a year — the recipe is public, the
sandbox is cheap, the ledger table makes it a one-run check for
anyone with the released recipe; (c) 0.75 that probe-drift
realignment (the App H anatomy) becomes a STANDARD component of
deployed probing pipelines within two years — Duan 2026 already
converges at 2B/7B; (d) 0.6 that the "decodability is not
verbalizability" bound holds at frontier scale — the
serialization cost is a structural property of
generation-through-superposition, not a small-model artifact
(the paper's 3B-reconstructor control is weak evidence for
scale-independence; I discount accordingly).

NEXT: (1) the B-BUS-1 re-encode control (the Bus's released
corpus) remains the harness lane's top falsifier-leg if its code
supports it — credential-gated by availability only; (2) the
citation watch on both r114/r115 papers (B-NEG-1 + B-UAV-4 +
B-DING-1 ride it); (3) Carbon Gate R5 + the 3-epoch fire remain
carbon-gated (his call, unchanged).