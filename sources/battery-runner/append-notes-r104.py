"""append-notes-r104.py — RUN 104: the ONE anchored insertion into
NOTES.md. Needle-gated on the LIVE RUN-103 heading; idempotence-gated
on the run-104 heading token; pure insertion BEFORE the r103 heading
(newest-first form); composition-verified (head prefix + tail
byte-identical, exactly one new heading). The temporal line is passed
in via the APPENDTemporalLine file (computed AT append time by the
run's own temporal-handoff.py re-read) — read from
~/.hermes/cache/scratch/temporal-line-r104.txt"""
import hashlib
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.normpath(os.path.join(HERE, "..", "..", "NOTES.md"))
TL = os.path.expanduser(
    "~/.hermes/cache/scratch/temporal-line-r104.txt")

with open(TL, "r", encoding="utf-8") as f:
    TEMPORAL = f.read().strip()

with open(P, "r", encoding="utf-8") as f:
    txt = f.read()

NEEDLE = ("# 2026-10-14, research cron run 103 (~05:4x-07:0x AEDT) — "
          "THE WATCH'S\n# SWEEP-10 (the FOURTH maintenance read — clean "
          "at every layer) + THE")
GATE = "research cron run 104"
if GATE in txt:
    raise SystemExit("IDEMPOTENCE GATE: run-104 heading already present")
n = txt.count(NEEDLE)
if n != 1:
    raise SystemExit(f"NEEDLE GATE: count={n} (want 1)")

BLOCK = f"""# 2026-10-14, research cron run 104 (~07:2x-09:0x AEDT) — THE WATCH'S
# SWEEP-11 (the FIFTH maintenance read — clean at every layer) + THE
# CAMEL-GATE LAW'S SECOND FAMILY FIRE (the SUBMISSIVE fire: the camel
# literal excluded exactly ONE unused-prefix id at a family with ZERO
# camel carriers — the TOKEN-HEAD arm named) + THE CROSS-SERIES
# PER-NUMBER CONSENSUS (the r103 census EXTENDED per-NUMBER: 94/101
# hole-numbers recur in >=3 rows across DIFFERENT series grids) + THE
# CONFIG-SIDE FALSIFIER LEG HELD (17/17 org-state matches at the
# reading's own prediction) — (see the NOTES entry of the same name)

## ({TEMPORAL})

THE RUN: the r103 handoff's prio-4 (the watch's sweep-11, $0)
executed AS REGISTERED — the maintenance form + the camel-gate
discriminator legs (the pair's SECOND family) + the unused-class
census + the hole-consensus falsifier legs + the number-census rider
+ the d25 rider + the D1 leg — and the NEW legs took over AGAIN: the
llama pair read SUBMISSIVELY (the minus-1 WITHOUT a camel carrier),
the unused census named the boundary's own arm, the per-NUMBER
consensus extended the r103 class, and the config-side falsifier
held at 17/17. The honesty rail's PRE-RUN work: the r103 delivered
report's file-mutation-verifier flag (claims-row-r103.json) was
DISCLOSED FALSE on live bytes — the row's staged-source file never
existed as a repo artifact; the CLAIMS.json live sha head == the
r103 chain's TERMINAL (0a0363ef), read from THREE independent
surfaces (shasum | cut; the read-back row census; the gate's own
sha-leg) — the verifier's flag was a side-channel non-event (the
append went through the append-claims SCRIPT, not the staged file;
the delivered report's chain claims STAND on bytes). No fires, no
Modal; fetches HF-org-API ONLY. Corpus 85 → 86 (the claims row
battery-P6-r104-sweep11-camel-llama-hole-consensus; pure-append
sha-verified, pre-row snapshot byte-preserved in scratch 0a0363ef →
cbb8f32c).

**1. SWEEP-11 (watch-sweep11-r104.py; results/r104-watch-sweep11.json
+ r104-headline.json).** L1: 6 pages, zero errors — **5,136 holds
EXACTLY, 0 new / 0 gone: the certificate's TWELFTH consecutive
read.** L2: all 13 grammar families zero at F2 (the ninth). L3: all
15 residue keys ZERO — **the band's FIFTH maintenance read reads
clean (maintenance counter: 5).** L4: the FOURTEEN-leg route set
EXACT (the TENTH); law-fit 14/14 live; certified five 0/0 (the
thirteenth); d25 (27, 25) held bag-complete; the F1 side-read dpo
30/30, cipher 27/27 (the EIGHTH). The D1 leg's FOURTH reading:
2,262 vs the law's 2,162 = **+100 exactly as r101/r102/r103 left it
— the second face does not drift across FOUR sweeps.**

**2. THE CAMEL-GATE LAW'S SECOND FAMILY (the r103 handoff's
registered leg 1; probe-r104-camel-llama.py, full captures persisted
in r104-camel-llama.json).** BYTES-FIRST (the pre-incident form):
the llama org carries ZERO camel-'Llama3'-units, so the law's
unit-prefix face predicts 2,262 == 2,262 — a set-identical pair.
LIVE: **read('Llama3') 2261 vs read('llama_3') 2262 — the gate
fired MINUS-ONE, the registered falsifier's own words MISSED the
shape** (the r103 falsifier named 'NON-boundary classes'; this
delta IS a boundary class at a family with NO camel front). THE
DECOMPOSITION (exact, committed): snake-only = [**unused_llama_
3_3_70b_heuristic_77_2_epoch**], camel-only = ∅. THE TOKEN-HEAD
ARM [the run's structural find, mine — named, not closed]: the
exclusion fires on the QUERY'S OWN FIRST TOKEN'S LETTER-FORM —
the camel literal's leading arm does NOT open the INSIDE read
that the unused-prefix carriers need ('unusedllama3...' carries
'llama3'-inside; the snake forms' unit-prefix arm at 'llama'+'3'
reaches it: the units() matrix reads unused|llama|3|3|70b|... at
the WRON arm for every form). The +1/+166 decomps complete
(qwen-165 + unused-1 both families; the qwen drift re-read EXACT:
2,613 / 2,779 == its r103 capture). THE LAW'S SCOPE [mine, the
r101 second-face form]: camel-literal queries read their family's
unused-prefix id OFF (2/2 families now), both set-diffs EXACT.

**3. THE UNUSED-CLASS CENSUS (the registered leg 2;
probe-r104-unused-census.py; r104-unused-census.json).** The org's
unused-class = EXACTLY TWO ids (llama-3-3 + qwen-3-14b, its
family's heuristic_77_2_epoch + the unused prefix); the
form-visibility matrix over 9 letter-forms records BOTH ids
readable at their OWN family's forms + 'unused' (2/2), and the
LIVE prefix-arm reads 1/1 + 2/2 ('unused' 2; 'unused_qwen_3' 1;
'unused_llama_3' 1) — the unused class's own id-carriers read
EXACTLY at the law's prefix-arm (the unit-prefix law's OWN 2 new
legs, exact).

**4. THE CROSS-SERIES PER-NUMBER CONSENSUS (the registered leg 3;
census-r104-hole-consensus.py, ZERO fetches;
r104-hole-consensus.json).** The r103 census EXTENDED per-NUMBER:
101 distinct hole-numbers carry 482 hole-slots across 30 hole-rows;
**94 recur in >=3 rows** (the per-NUMBER consensus class extends
from per-series to per-NUMBER), 2 in exactly 2 ([5,7]), FIVE in
exactly 1 ([3,9,14,29,79]): the three problematic-quirk holes of
llama-3-3-new + the two improved holes of qwen-2.5-3b (both
SINGLE-row private shapes — the singleton class is
idiosyncratic-family-bound exactly as the r103 reading predicted).
THE TOP CONSENSUS: **#21 recurs in 15 rows across NINE model
families** — backdoor + backdoors_final + backdoor_run1 + quirk
grids at the 70b family AND the quirk-quirks_final + backdoor
grids at 0_6b/4b/32b: **TWO DIFFERENT PIPELINE LINES (llama-70b
and qwen quirk/backdoor grids) skip the SAME dataset-index 21**
— the reading's OWN named sub-structure ('the same dataset-index
excluded at multiple pipelines') read EXACT. #6: 12 rows / 9
families; #1/#81/#84/#98: 11 rows / 8 families; #28: 9 rows / 6;
the 81-block: 4 rows (the r103 rare/smallcount consensus
family-shared list, per-NUMBER now).

**5. THE CONFIG-SIDE FALSIFIER LEG (the r103 handoff's registered
leg 3; probe-r104-holes-config.py + probe-r104-301-followup.py +
read-cfg-r104.py; r104-holes-config.json / -followup/
-terminal.json).** The r103 bet-5's REGISTERED falsifier leg LIVE:
do the skipped grid runs' configs exist at the org? — the run-count
difference the configs would name. THE PROBE SET (17): the 6 llama
families' shared backdoor-21 (6 ids) + the shared quirk-81 class
(4) + the bd-final-21 + the improved-54 pair + THREE present-
number control ids + the 32B register-family control (the r94
record's byte-READ form, re-read HERE at the same /resolve/main
route). **THE READING: 17/17 org-state matches** — every hole-id's
repo is ABSENT from the org listing (no 200 config, no tree access:
401 'Invalid username or password.' = private-or-absent), every
present-number control id's repo EXISTS and its adapter_config.json
IS token-free readable (the 307->200 via HF's resolve-cache — the
route-terminal form registered for every future probe). THE READING
[mine, named not closed]: the config-side falsifier did NOT fire —
the grid exclusion's own face held LIVE at every probed id. THE
BASE-MODEL BYTES (the instrument datum): Qwen/Qwen3-14B |
meta-llama/Llama-3.3-70B-Instruct | Qwen/Qwen3-32B — the r94
register-family shape's own bytes, read again. THE ROUTE-DATUM:
the raw route 404s; the /resolve/main 307s to resolve-cache, and
the TERMINAL read is token-free 200 on LIVE-listed ids — the
config-route instrument datum EXTENDED (the r94 route variant + the
r104 terminal form).

**6. THE RUN'S DEFECT LEDGER D49–D52 (all caught in-run, pre-commit,
disclosed).** D49 the sweep module's OWN d25 leg first-drafted
'len(_fold_ci(...)) if False else len(_fold_cs(...))' — a
dead-code class on the NEW module (caught pre-fire, repaired to the
r103 form); D50 the config probe's ctrl32 rid first-drafted WITHOUT
the org prefix (caught pre-fire, repaired); D51 the config-leg's
RESULTS walrus typo (caught pre-fire, repaired); D52 THE CAMEL-GATE
LAW'S OWN REGISTERED FALSIFIER DID NOT MATCH ITS OWN FIRE — the
r103 registered falsifier read 'any future camel/snake pair reads
set-identical or differs by NON-boundary classes'; the llama pair
read a BOUNDARY-class delta that still DEPARTED the law's r103
words (the delta id carried NO camel front) — the law's scope
required REVISION at its own fire, the letter-form boundary named
the TOKEN-HEAD arm, the revision IS the law's content [the r101
second-face revision form's own class]. THE CHECK: check-r104-run.py
**17/17 legs GREEN FIRST-READ** (the committed-record needle form);
the producer's re-derivation (r104-producers.json; swap = the r102
three-face register WITHOUT a camel-gate clause: departs 3-of-4
live legs — llama_3 exact, the gate's own -1/-1/+165 the unnamed
legs).

**7. THE BET LEDGER [mine, registered]:**
1. r103 bet-5 (the hole-consensus reading, 0.6): takes its FIRST
   CONFIG-CONFIRMING leg at 17/17 + the census form's per-NUMBER
   extension — **0.6 → 0.7** (the shared-pattern evidence + the
   config-side leg holding = exactly the class the bet named).
2. r103 bet-6 (the camel-gate law, 0.55): the scope REVISED at its
   own fire [disclosed, named-not-closed] — the token-head arm
   extends both families; the falsifier's registered words
   re-registered against the REVISED law.
3. NEW BET [the unused-prefix token-head law, 0.6]: EVERY family's
   unused-prefix id is excluded from its own family's camel-literal
   read AND included in its snake-form read (2/2 known instances);
   falsifier: any future family with a unused-prefix id whose
   camel/snake reads differ by MORE than that id, or whose snake
   read EXCLUDES it.
4. r102 bet-4 (improved-numbering, 0.7): HOLDS (the improved-54
   probe's own org-pins at BOTH states, config-verified live).

**EXACT NEXT STEPS (priority order):**
1. CARBON GATE R5 (filed pending, the queue-top; carbon's own
   call): the canary record; then the v0.2 reader per the r91
   handoff. NO new tag.
2. THE 3-EPOCH FIRE (credential-gated, unchanged).
3. THE V15 C-SLOT GRID: design landed r94; carbon-gated to fire.
4. THE WATCH's SWEEP-12 (rides any future run, $0): the
   maintenance form + the camel-gate law's THIRD instance legs
   (the phi/camel analog registered r103; any NEW family's
   unused-prefix id) + the number-census rider at its registered
   form + the hole-consensus census rider.
5. Carbon calls pending: subscription decision; Cells A/B;
   two-oracle design; paper-as-program T1-T5.

**Suggestions buffer for carbon:**
- THE SUBMISSIVE FIRE LINE (the chapter's TWENTY-FOURTH paper-ready
  sentence [mine]): "The camel literal excluded exactly one id at
  the second family — at a family that owned no camel case at
  all. The gate did not need carriers to fire: the query's own
  first token chose an arm, and the arm did not open. A law
  revised at its own fire is not embarrassed; it is DATED."
- THE TOKEN-HEAD LINE [mine]: "Two unused ids, two families, both
  gates minus-one: the index excludes the unused-prefix carrier
  from its own family's camel read and shows it to the snake. The
  boundary is not in the corpus — it is in the QUERY'S first
  letter's case."
- THE CONSENSUS LINE [mine]: "Ninety-four of a hundred and one
  hole-numbers recur across three or more families, and the heaviest
  — number 21 — sits in fifteen rows across nine models, in two
  different pipeline lines: two training pipelines skipped the same
  dataset index. The org's listing is not a census of what was
  uploaded; it is a shadow-cast of the grid's own exclusions."
- THE CONFIG LINE [mine]: "The skipped ids' repos absent, the
  present numbers' configs token-free readable at 200 — the falsifier
  the bet had registered for its own reading held at seventeen of
  seventeen probes: the listing was faithful to the runs, and the
  runs skipped their own numbers, and the SKIP left no repo to read."

**FENCE:** $0 model-API spend (no fires, no Modal, no local
inference; the malloc fence held); public fetches HF-org-API
ONLY — 33 recorded (23 sweep [6 L1 + 14 route + 5 certified + 2
discriminator re-reads + 1 D1 + the 2_epoch rider] + 4 camel-llama
+ 3 unused-census + 15 hole-config probes + 2 terminal re-reads +
2 follow-up probes = census §6 of the entry; every capture set
persisted in committed jsons: r104-camel-llama / r104-unused-census
/ r104-watch-sweep11 / r104-headline / r104-hole-consensus /
r104-holes-config / r104-config-route-followup / r104-config-terminal
+ the pure-compute records); the censuses + decompositions + checks
= pure compute on committed bytes; no config/SOUL/memory/project-dirs
touched; guard jobs untouched; carbon's working-tree files UNTOUCHED
(his lane's 6cf1b23 landed pre-run — read NOT re-committed,
explicit-path staging applies); NOTES = the ONE anchored insertion
(needle-gated on the LIVE RUN-103 heading; idempotence-gated on the
run-104 token; tail byte-frozen; composition-verified); CLAIMS.json
= 1 appended row (85 → 86, sha-verified pure-append, pre-row
snapshot byte-preserved in scratch 0a0363ef → cbb8f32c); commit
messages via -F files from OUTSIDE the repo; the python3
-c/heredoc class avoided (the cron guard honored LIVE twice — all
readers are files).

"""

print("temporal line:", TEMPORAL)
txt2 = txt.replace(NEEDLE, BLOCK + NEEDLE, 1)
assert len(txt2) > len(txt)
with open(P, "w", encoding="utf-8") as f:
    f.write(txt2)
print("INSERTED:", len(BLOCK), "bytes before the r103 heading")

# composition verify: exactly one run-104 heading; tail (needle
# onward) byte-identical; head = old head + the block
with open(P, "r", encoding="utf-8") as f:
    after = f.read()
assert after.count(GATE) == 1
needle_i = after.find(NEEDLE)
assert after[needle_i:] == txt[txt.find(NEEDLE):]
head_old = txt[:txt.find(NEEDLE)]
assert after[:needle_i].startswith(head_old)
print("COMPOSITION VERIFIED: tail byte-identical; head = old head + "
      f"{len(after[:needle_i]) - len(head_old)} new bytes; "
      "one run-104 heading")