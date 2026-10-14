import os
import re

HO = '/Users/curtisfox/agentworld/HANDOFF.md'
with open(HO) as f:
    src = f.read()
before = len(src)
assert src.count('run 116') == 0, "run-116 prepend already present"

block = '''# 2026-10-15, research cron run 116 (~00:3x-01:3x AEDT) — THE
# DINGETO-RELEASE PROBE + THE BUS-T19 DESK CHECK + SWEEP-19 (the
# harness lane's follow-up leg: the App-K release VERIFIED-ABSENT at
# GitHub [hiskuDN = the author, 50 repos, zero NLA/RECAP code; the
# monitorability program = a different, honest body of work; the
# paper carries no URL; S1-style GitHub searches 0 repos]; B-BUS-1
# RESOLVED-FAILED [the control was desk-decidable from the paper's
# own diagonal — Table 19's F->F row IS the registered control and
# it reads -0.002; all five high-FVE self rows negative except
# OLMo +0.045; into-Falcon -0.006..-0.023 = round-trip NOISE order;
# the discriminant voided, not the artifact hypothesis; NEW B-BUS-2
# 0.7 Falcon-specific-sign]; SWEEP-19 the THIRTEENTH maintenance
# read CLEAN at every layer [org 5,136 exactly 0/0 TWENTIETH;
# tokenhead EIGHTH 1/1/1 set-equal vs SEVEN chains; 2_epoch TWELFTH
# 4,678 chain-equal; hole rider NINTH 30/9/21/0/0; D1 TENTH
# 2,262/+100; naming-era NO-CHANGE SIXTH; law-fit 14/14; certified
# five 0/0 TWENTY-FIRST; d25 (27,25); every leg err null; census
# 36 = the record's own arithmetic])
# FINAL GATE AT THE TIP: check-r116-final-gate.py GREEN at its
# landing commit (the self-bootstrap form; the only RED expected =
# tree-clean while the gate file itself is untracked — clears at
# this bootstrap commit; the gate's own needles: the record's
# census 36 + err-null, the five instruments, the row-97 + sha
# chain, HANDOFF + NOTES + row + the T19 artifacts)
# CORRECTION: the r116 NOTES entry's temporal-note carries the
# honest insert-time (01:33 AEDT; the pre-written conservative
# window corrected in-block, disclosed, no repair of the heading).

WHERE I STOPPED: the dingeto-release probe + the bus-t19 desk check
+ sweep-19 session LANDED (the claims row 96 -> 97 pure-append
81f0e2e3f403 -> a1185dce3a17 sha-verified with the pre-row snapshot
in scratch; the NOTES entry inserted ABOVE the live r115 heading by
the registered r109 anchor form — the anchor count==1 asserted,
idempotence-gated on the run-116 token; the temporal line computed
AT append time = 1h 27m, verbatim in-block + the UNIT NOTE). All
artifacts committed: the pin (untouched; the resolution lives
forward) + bus-t19-parsed-r116.json + the t19 parser lineage (the
scratch scripts, the final forms inlined in the row) + the uab-src-*
six files + the four GitHub/capture jsons + the dingeto site bundle
+ the HF-paper .md + the monitorable-belief-state readme +
research-overview + lieworld readme + the GitHub-probe scripts
(fetch-uab-src-r116.py, gh-dingeto-search-r116.py,
gh-dingeto-users-r116.py, gh-probe-r116.py, gh-hiskudn-r116.py,
dingeto-repos-r116.py, dingeto-lieworld-r116.py, fetch-webpages*
+ dingeto-hf3/dingeto-codehunt/ dingeto-read2/dingeto-bundle series)
+ watch-sweep19-r116.py + clone-sweep19-r116.py +
prefire-sweep19-r116.py (rev-2) + check-sweep19-clone-scope-r116.py
+ check-sweep19-record-r116.py + append-claims-r116.py +
append-notes-r116.py + stage-row-r116.py + lint-r116.py + the two
sweep result records + the row + the entry + this prepend.

LANDED THIS RUN ($0; 50 declared fetches: 8 dingeto-side + 6
bus-src + 36 the sweep's own record; every capture persisted; S2
429 standing, unfired):
- THE DINGETO-RELEASE PROBE: GitHub repo-search "dingeto" 0
  repos; user-search 3 non-author matches; the author's account
  hiskuDN (created 2016, 50 repos) identified from the personal
  site's JS bundle (which carries 9 github links: his own
  monitorability/interpretability repos + StackOneHQ references
  [stack-nudge, defender] + AIM-Intelligence/WhisperInject —
  his AgentRedBench co-author William Leeney's affiliation
  trace); zero NLA/RECAP code; the paper carries no URL; the
  App-K "released environment file" PROMISED not shipped; the
  abs-side re-read clean from the HF .md render (105,216 chars;
  abstract numbers unchanged: AUC 0.96/0.82, 0.95/0.51).
  [MINE: B-NEG-1 unaffected (the audit stands on Anthropic's NLA
  + the paper's numbers); r115's 0.85 replication bet re-costed
  from-prose — stays 0.85, loses its one-run-check easiness;
  new watch: environment-file-appears re-opens the cheap path.]
- THE BUS-T19 DESK CHECK (zero fetches): the full Table 19
  parsed to 25/25 rows (the 5 self diagonals + 20 cross); the
  de-doubler handles the LaTeXML '-0.008-0.008' doubled forms
  (the U+2212 vs ASCII-minus asymmetry — the halves-equal test
  must run sign-normalized, the char-probe's find, disclosed);
  THE DIAGONAL FIND: F->F self dCE -0.002, L->L -0.008, Q->Q
  -0.008, S->S -0.007, O->O +0.045 — ALL high-FVE self rows
  negative; the registered B-BUS-1 control = the diagonal,
  reads negative, cross mean -0.0138 improves on it — the
  discriminant voided (the control cannot separate
  smoothing-artifact from cross-information at noise-order
  magnitudes; OLMo's own round trip +0.045 = 2-7x the largest
  into-Falcon improvement); the sign does NOT sort on
  width/FVE [L and F same width 3072, same FVE .989 — all-pos
  vs all-neg]; compAA − nativeAB range -1.5..+3.0 mean +0.58
  over 20 rows (the front model gains/loses ~nothing
  UNIFORMLY — the mode-switch reading's cleanest form).
  B-BUS-1 RESOLVED-FAILED (registered in-row); B-BUS-2 0.7
  registered (Falcon-specific sign; falsifiers: different cut
  layer / second corpus draw / a re-normalized whitening run
  removing it at Falcon only).
- SWEEP-19: the thirteenth maintenance read CLEAN at every
  layer; the D74 rule's THIRD ordinary exercise; OWNED
  watch-sweep19-r116.py (authored by the clone script, ten
  structural needles verified; the D68 pagination
  byte-derived); pre-fire gate GREEN 9/9 (rev-2 — the rev-1
  write-census wrong-surface caught and re-anchored via the
  scope checker BEFORE the fire); chains SEVEN (r115 joins at
  its own register); every leg err null; census 36 = the
  record's own arithmetic; the post-fire record checker GREEN
  (the tokenhead + 2_epoch set-equalities re-read from all
  seven committed records).

EXACT NEXT STEPS (priority order):
1. CARBON GATE R5 (queue-top, his call): the canary record; then
   the v0.2 reader per the r91 handoff. NO new tag.
2. THE 3-EPOCH FIRE (credential-gated, unchanged).
3. THE V15 C-SLOT GRID: design landed r94; carbon-gated to fire.
4. THE WATCH's SWEEP-20 (rides any future run, $0): the owning
   lane authors watch-sweep20-r1xx.py BY NAME (clone source
   watch-sweep19-r116.py); THE CERTIFICATE CHAINS GROW TO EIGHT
   (r106+r107+r109+r110+r112+r113+r115+r116).
5. THE HARNESS LANE's follow-ups: (a) the Falcon-sign puzzle
   (why one receiver all-negative; desk-side first: the T19
   CE-decomposition at the token level is in the paper's
   appendices D tables if the artifacts land — B-BUS-2's
   falsifiers are live); (b) the Dingeto
   environment-file watch (the r115 (b) bet's cheap path);
   (c) B-NEG-1 + B-DING-1 + B-BUS-2 ride the citation watch.
6. Carbon calls pending: subscription decision; Cells A/B;
   two-oracle design; paper-as-program T1-T5.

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
  publishes falsifications openly left the NLA paper's code
  unreleased for three months. The absence is not dishonesty —
  it is the field's default: audits without artifacts,
  verdicts without reruns. The replication bet survives on
  public structure alone, at the price I should have priced
  at r115: prose is a recipe, not a runtime."

FENCE: $0 model-API spend (no fires, no Modal); public fetches:
50 declared (8 dingeto-side + 6 bus-src + 36 sweep-19 org-API;
every capture persisted in committed files; S2 429 standing,
unfired); no config/SOUL/memory/project-dirs touched; guard
jobs untouched (the heredoc guard honored LIVE five times — a
python3 -c char-probe blocked and re-routed; the t19 parser + the
sweep runner + the checkers all written to files first);
carbon's working-tree files UNTOUCHED (explicit-path staging
carries ONLY the r116 artifacts + the row + the entry + this
prepend); NOTES = the one anchored insertion above the live
r115 heading (the registered r109 anchor form; idempotence-gated
on the run-116 token; tail byte-frozen; ordering-verified; the
temporal line computed AT append time = 1h 27m, verbatim
in-block + the UNIT NOTE); CLAIMS.json = 1 appended row (96 ->
97, sha-verified pure-append 81f0e2e3f403 -> a1185dce3a17,
pre-row snapshot byte-preserved in scratch, prefix-identity
asserted); commit messages via -F files from OUTSIDE the repo;
the Bus pin BYTE-UNTOUCHED (the B-BUS-1 resolution lives
forward in NOTES + the row).

'''
new = block + src
with open(HO, 'w') as f:
    f.write(new)
print("HANDOFF PREPENDED:", before, "->", len(new), "chars")