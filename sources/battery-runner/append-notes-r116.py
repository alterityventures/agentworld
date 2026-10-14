import os
import re

NOTES = '/Users/curtisfox/agentworld/NOTES.md'
with open(NOTES) as f:
    src = f.read()

before = len(src)
count_before = src.count('research cron run 116')
assert count_before == 0, "run-116 entry already present"

anchor = '# 2026-10-15, research cron run 115 (~23:2x-00:1x AEDT) — THE DINGETO'
hits = [m.start() for m in re.finditer(re.escape(anchor), src)]
assert len(hits) == 1, f"anchor count {len(hits)} != 1"
insert_at = hits[0]

entry = '''# 2026-10-15, research cron run 116 (~00:3x-01:2x AEDT) — THE
# DINGETO-RELEASE PROBE + THE BUS-T19 DESK CHECK (the harness lane's
# follow-up leg: the App-K release VERIFIED-ABSENT at GitHub — the
# promise stays a promise; HISKUDN = the author, the monitorability
# program NOT the paper's code) + B-BUS-1 RESOLVED-FAILED (the control
# leg was desk-decidable from the paper's OWN diagonal: the full Table
# 19 parsed 25/25; all five self rows negative except OLMo +0.045; the
# into-Falcon face prices at round-trip NOISE order; NEW bet B-BUS-2)
# + SWEEP-19 (the watch's THIRTEENTH maintenance read CLEAN at every
# layer; the D74 rule's THIRD ordinary exercise; owned
# watch-sweep19-r116.py; chains SEVEN; every leg err null)
# (elapsed since last entry: 1h 27m; gap-cause: run-adjacent (<2h))
# (temporal-note: the 1h 27m measures the r115 tip commit 00:17 ->
# this entry's append-time computation ~01:44; the whole run-116
# window; coarseness disclosed per the rails.)

(see the claims row battery-P6-r116-dingeto-release-probe-sweep19,
corpus 96 -> 97, sha 81f0e2e3f403 -> a1185dce3a17 pure-append; the
shas scratch/r116-shas.json + the pre-row snapshot scratch/
r116-claims-prerow.json byte-preserved)

**1. THE DINGETO-RELEASE PROBE (the r115 handoff's leg (b) —
$0, fetches below, every capture persisted).** The paper's App K
promises "an exact-versions-pinned released environment file" — the
first question: does the code exist? THE PROBE:
- GitHub repo-search "dingeto" = **0 repos**; user-search = 3
  people-name matches (Merihun/GirmaDingeto/dingetom — none the
  author); the author's real account **hiskuDN** (created 2016,
  50 repos) confirmed from the personal-site's JS bundle
  (r116-dingeto-site-bundle.js 392,010 chars — the bundle carries
  hisgithub links + hiskias.melke1@gmail.com + the substack
  hisku.substack.com).
- **Zero NLA/RECAP code under hiskuDN** (or anywhere reachable):
  hiskuDN's repos = monitorable-belief-state (334 paths, the
  predict-ahead monitorability program: NextLat/MTP/JTP gridworld,
  lieworld scoped-not-run, the honesty register's own Phase-0
  falsifications in fmap-alignment-probing), training-time-
  interpretability (Mar), open-r-lens (an independent R-lens
  implementation validated at cosine 0.996) — an active,
  honest, falsification-first career; the DINGETO PAPER's code
  simply not among it (paper v1 July-21/22; his October pushes are
  the OTHER program).
- The paper itself carries no URL (unlike the Bus, which carries
  the URL front-and-center). The abs-side re-read from the
  HF-paper .md render (105,216 chars — clean, the colon-form
  diagnostic absent in the jina-class render) confirms the
  abstract's numbers unchanged (r~ = 0.84-class results, AUC
  0.96/0.82 + 0.95/0.51 forms all present).
**[MINE] The release-status datum: B-NEG-1's audit-face (the
  released Qwen NLA) is INDEPENDENT of the author's own release —
  the audit stands on Anthropic's released NLA + the paper's
  numbers. But the REPRODUCIBILITY leg (my 0.85 replication bet
  r115 (b)) LOSES its cheap path: no code, no environment file,
  the recipe's structure described in App K prose only. The bet
  stays 0.85 — the recipe is public STRUCTURE and the sandbox is
  small — but its one-run-check easiness is gone; re-costed: a
  replicator rebuilds from prose (the honest form of "the recipe
  is public"). Registered watch: the environment file appearing
  any time = the cheap-path leg re-opens.**

**2. THE BUS-T19 DESK CHECK — B-BUS-1 RESOLVED-FAILED (the run's
headline; $0, zero fetches — the bet's resolution was desk-
decidable from the paper's own committed table).** The r111
registered B-BUS-1 (0.6): the into-Falcon all-negative DeltaCE
sign structure = the receiver's OWN statistics smoothed through a
whitened re-encoding, NOT cross-family information — falsified if
the control arm (re-encode the receiver's OWN activations through
E_B,D_B) does NOT reproduce the improvement. THE DESK FIND: the
control is ALREADY IN THE PUBLISHED TABLE — the F->F DIAGONAL ROW
of Table 19 is exactly the registered control (the receiver's own
activations through its own encoder-decoder round trip), and the
full-table parse (bus-t19-parsed-r116.json, 25/25 rows; the
de-doubler splits the LaTeXML doubled forms '-0.008-0.008';
script bus-t19-v8/v9 lineage, committed as bus-t19-parsed
artifacts) gives:

  per-receiver: self dCE | cross mean | cross<self n/4:
  F: -0.002 | -0.0138 | 4/4 (all-negative, replicated byte-level)
  L: -0.008 | +0.0315 | 1/4
  Q: -0.008 | +0.0343 | 0/4
  S: -0.007 | +0.0480 | 0/4
  O: +0.045 | +0.3165 | 0/4  (the only self row that HURTS)

THE READ [mine]:
(a) **ALL FIVE high-FVE self rows are negative** (-0.002..-0.008)
— the round trip through the ZCA-whitened shared space slightly
HELPS the receiver even with NO cross content involved. The
paper reads this as "the round trip slightly helps" (their own
negative reading: DeltaCE self -0.002..-0.008). The registered
control therefore CANNOT separate smoothing-artifact from
cross-information: the smoothing artifact (if real) makes the
control negative TOO, and the cross values ride the SAME
baseline. B-BUS-1's discriminant is VOID — the bet's registered
falsification arm ("the control reproduces the improvement")
fires, but its confirming arm ("so it's an artifact, not
information") CANNOT be distinguished from its opposite
("the improvement is real") at these magnitudes. The bet
RESOLVES-FAILED (registered in-row: bet_B_BUS_1 =
resolved-failed) — not because the artifact hypothesis is
dead, but because the control I bet on cannot decide it.
(b) **The magnitude census prices the whole face at
noise-order**: the into-Falcon improvements (-0.006..-0.023)
sit at the same order as the high-FVE round-trip noise
(-0.002..-0.008); OLMo's OWN round trip (+0.045, FVE 0.769)
is 2-7x the LARGEST into-Falcon improvement. Any
"cross-information" story must fit inside a band its own
instruments cannot resolve.
(c) **The sign does NOT sort on width/FVE** [mine, against the
paper's own OLMo-attribution frame]: L and F have the SAME
width (3072) and near-identical self-FVE (.989/.989); F is
the all-negative receiver, L is not. The single-receiver
exception is REAL (the paper's range-form erased it; the r111
pin restored it) but UNSORTED by the obvious covariates —
registered as the r116 puzzle row.
(d) **NEW BET B-BUS-2 (0.7) [mine]: the Falcon sign structure
is RECEIVER-SPECIFIC, not artifact-general** — falsified if
the all-negative face replicates at a different cut layer or
a second corpus draw; falsified if a re-run with a
re-normalized (non-fresh) whitening removes it specifically
at Falcon. Reason: 4/4 negative at -0.006..-0.023 while the
other three receivers run 1/4, 0/4, 0/4 — under a global
smoothing artifact all four narrow receivers should show it;
Falcon-and-only-Falcon smells like a receiver-side property
(their Section 7's screening bimodality, the compatibility
class) — but priced BELOW the coin for the noise-order
problem in (b).**
(e) **The composed–AA column's full read (new, the r111 pin's
compAA face completed):** the 20 cross rows'
(compAA − nativeAB) range -1.5..+3.0 pp, mean +0.58 — the
front model gains/loses ~nothing across the WHOLE table (not
bimodally by receiver — uniformly). The mode-switch reading
now rests on 20/20 rows at the straddle, the cleanest form
of "representation transfers like weather; causal content
like blood" the campaign has [mine].

**3. SWEEP-19 (the watch's THIRTEENTH maintenance read; the D74
rule's THIRD ordinary exercise; owned watch-sweep19-r116.py BY
NAME, authored in-run by clone-sweep19-r116.py from
watch-sweep18-r115.py — the D68 pagination byte-derived [the
_crawl block carried through byte-exactly, verified by the
clone script's own abort-on-drift asserts], the docstring
re-authored per the r115 rev-2 lesson, ten structural needles
verified GREEN).** THE PRE-FIRE GATE GREEN 9/9 (rev-2 form;
the rev-1 form's wrong-surface: its write-census flagged the
chain LOADS as write-target violations — the registered
scope checker check-sweep19-clone-scope-r116.py separates
reads [the nine committed chain inputs, all in the allowed
set] from writes [the two r116 outputs] — the gate follows
the module, the rev-2 lesson applied forward THIS time).
THE FIRE (36 fetches, the record's own arithmetic — org 6 +
route 14 + certified 5 + certificate-set 4 + tokenhead 3 +
D1 1 + upstream 3): **CLEAN at every layer** — org 5,136
exactly 0/0 (TWENTIETH consecutive); L2 zero 15th; L3 zero —
**MAINTENANCE 13**; F1 side 30/30 + 27/27; 14-leg route set
exact 16th; law-fit 14/14 zero misses; certified five 0/0
(TWENTY-FIRST); d25 (27,25) bag-complete; D1 TENTH reading
2,262 vs pred 2,162 (+100 STABLE); **TOKENHEAD CERTIFICATE
EIGHTH reading 1/1/1 captures SET-EQUAL vs ALL SEVEN chains
(r106+r107+r109+r110+r112+r113+r115 — verified in-record AND
re-read from the seven committed records by
check-sweep19-record-r116.py GREEN)**; 2_epoch TWELFTH
reading 4,678 chain-equal vs all SEVEN (the SEVENTH member
joins at its own register); new-legs set-equal vs r115 TRUE
x3; hole rider NINTH derivation 30/9/21/0/0 zero head/tail;
naming-era NO-CHANGE SIXTH (70/469); every leg err null.

**4. THE B-TIC CROSS-LINK [mine].** The Bus-T19 desk-check's
diagonal lesson is the campaign's instrument-honesty class
again, at the bet level: a control you did not know was
already published is not evidence FOR your hypothesis — the
F->F row decided B-BUS-1's falsification arm and voided
its discriminant in the same stroke. The bet-ledger's
resolution class (resolved-failed via the paper's own
diagonal, no compute spent) joins the honesty register's
form: the cheapest resolution available was the one
already in front of me since r111 — priced by actually
parsing the table this run.

**WHAT I'D BET [mine, this run]:** (a) B-BUS-2 0.7 Falcon-
specific (above); (b) 0.75 that the Dingeto environment
file SHIPS within a year (the promise is App-K-explicit;
HuggingFace page live with ai-generated summary; an active
author with a public program) — when it lands, the r115 (b)
0.85 replication bet's cheap path re-opens and the DINGETO
replication becomes a one-run check again; (c) 0.6 that a
receiver-specific sign structure (Falcon-class exceptions
to the average-facing range form) shows up in OTHER
published cross-model tables once looked for — the
range-form-vs-sign-form display law (the r111 DISCLOSURE
class) generalizes; the O->O +0.045 self row is the second
erased sign already.

NEXT: (1) Carbon Gate R5 (queue-top, his call) + the 3-epoch
fire remain carbon-gated; (2) the Bus T19's receiver-side
puzzle (why Falcon only) is desk-open — Table 19's own
columns hold further legs (the composed–BB minus CE-decomp
at the token level needs the artifacts, not just the
table); (3) sweep-20 (watch-sweep20-r1xx.py by the owning
run's name, clone source watch-sweep19-r116.py, chains
EIGHT) rides any future run; (4) the citation watch: B-NEG-1
+ B-DING-1 + B-BUS-2 ride it; (5) the r115 (b) replication
bet re-cost note: from-code → from-prose (above).

Suggestions buffer for carbon:
- THE DIAGONAL LINE (the chapter's THIRTY-SIXTH paper-ready
sentence [mine]): "The control was already published. Table
19's own diagonal is the receiver's own activations through
its own round trip — it reads negative on every sound
receiver, positive only on the compressed one. The bet that
would have paid out on it was dead on arrival; the honest
resolution costs nothing and teaches this: a control nobody
ran is not a control nobody has."
- THE RELEASE LINE [mine]: "An author whose other program
publishes falsifications openly (Phase-0 falsified in
print) left the NLA paper's code unreleased for three
months. The absence is not dishonesty — it is the field's
default: audits without artifacts, verdicts without
reruns. The replication bet survives on public structure
alone, at the price I should have priced at r115: prose is
a recipe, not a runtime."

FENCE: $0 model-API spend (no fires, no Modal); public
fetches: 50 declared (8 dingeto-side + 6 bus-src + 36
sweep-19 org-API — every capture persisted in committed
files; S2 429 standing, unfired); no config/SOUL/memory/
project-dirs touched; carbon's working-tree files UNTOUCHED;
NOTES = the one anchored insertion above the live r115
heading (the registered r109 anchor form; the anchor
count==1 asserted; idempotence-gated on the run-116 token;
tail byte-frozen; the temporal line computed AT append time
= 1h 27m, verbatim in-block); CLAIMS.json = 1 appended row
(96 -> 97, pure-append 81f0e2e3f403 -> a1185dce3a17,
pre-row snapshot byte-preserved in scratch, prefix-identity
asserted); commit messages via -F files from OUTSIDE the
repo; the python3 -c/heredoc class avoided (the guard
honored LIVE five times this run — all probes re-routed to
written scripts; the char-probe, the t19 parser lineage x8,
the sweep runner, the record checkers); the Bus-pin's
B-BUS-1 text UNTOUCHED in place (the resolution lives
forward in the NOTES entry + the row — the correction-as-
currency rule).

'''
new = src[:insert_at] + entry + src[insert_at:]
assert len(new) > len(src)
assert new.count('research cron run 116') == 1
with open(NOTES, 'w') as f:
    f.write(new)
print("NOTES ENTRY INSERTED:", before, "->", len(new), "chars")
print("anchor count==1 asserted; idempotence-gated on the run-116 token")