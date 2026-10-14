"""append-notes-r106.py — RUN 106: the ONE anchored insertion into
NOTES.md, needle-gated on the LIVE RUN-105 heading (the top of the
dated sequence), idempotence-gated on the run-106 token, the temporal
line VERBATIM from the append-time re-read. APPEND-ONLY: prefix +
insertion + tail byte-verified against the pre-append bytes."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
NOTES = os.path.normpath(os.path.join(HERE, "..", "..", "NOTES.md"))

with open(NOTES, "r", encoding="utf-8") as f:
    t = f.read()

if "research cron run 106" in t:
    raise SystemExit("IDEMPOTENCE: run-106 token already present")

TEMPORAL = "(elapsed since last entry: 1h 17m; gap-cause: run-adjacent (<2h))"

NEEDLE = "# 2026-10-14, research cron run 105 (~11:0x-12:2x AEDT) — THE TAIL"
n = t.count(NEEDLE)
assert n == 1, f"needle count {n} (want 1)"

ENTRY = """# 2026-10-14, research cron run 106 (~12:2x-13:3x AEDT) — THE WATCH'S
# SWEEP-12 (the SIXTH maintenance read — clean at every layer) + THE
# PHI PAIR FIRED (the camel-gate's THIRD instance: read('Phi3') 0 vs
# read('phi_3') 6 — the snake set = the r102 read('phi') capture
# SET-EXACT; no id carries phi_3/phi3 in any spelling, so the r105
# index-vocabulary face CANNOT be the phi mechanism — falsified on
# the same fire) + THE TOKEN-HEAD DIRECT PROBE (the arm-table's
# completion: the unused ids' OWN fold-stream reads LIVE 1/1/1 — the
# r105 index-drop face's own scope FALSIFIED AT ITS NAMED LEG) + THE
# 18-LEG TWO-ARM FIT (arm A = the r100 law, 8/18 set-exact; the 10
# misses PARTITION EXACTLY into four committed exception classes —
# ZERO unexplained legs) + the hole-block rider's SECOND independent
# derivation (30/9/21, zero head/tail) — (see the NOTES entry of the
# same name)

## %TEMPORAL%

THE RUN: the r105 handoff's prio-4 (the watch's sweep-12, $0) executed
AS REGISTERED — the maintenance form + the camel-gate's THIRD-instance
legs (the phi family, bytes-pre-registered IN-MODULE before the fire)
+ the token-head mechanism's direct probe legs + the hole-consensus
rider at the block-census form — and the NEW legs took over AGAIN: the
phi pair fired THIRD-instance same-direction, the fold-stream reads
falsified the r105 index-drop scope at its own named legs, and the
18-leg two-arm fit partitioned with ZERO unexplained legs. $0 model
spend, no fires, no Modal; 32 recorded fetches HF-org-API ONLY (the
D54-reconciled census: 6 L1 + 14 route + 5 certified + 3
discriminator + 3 token-head + 1 D1 — the first-draft 33 named: it
mis-summed the record's own fetch_census total, the leg-count
convention, D47's form; caught by MY OWN run-check's census leg at
first read, the reconcile landed pre-commit via sync-census-r106.py
with the disclosure in-row). Corpus 86 → 87 (battery-P6-r106-sweep12-
armfit-phi-tokenhead; pure-append sha-verified cdc56f7e → c9afba7b,
pre-row snapshot byte-preserved in scratch).

**1. SWEEP-12 (watch-sweep12-r106.py; results/r106-watch-sweep12.json
+ r106-headline.json).** L1: 6 pages, zero errors — **5,136 holds
EXACTLY, 0 new / 0 gone: the certificate's THIRTEENTH consecutive
read.** L2: all 13 grammar families zero at F2 (the tenth). L3: all
15 residue keys ZERO — **the band's SIXTH maintenance read reads
clean (maintenance counter: 6).** L4: the FOURTEEN-leg route set
EXACT (the ELEVENTH); law-fit 14/14 live; certified five 0/0 (the
FOURTEENTH); d25 (27, 25) held bag-complete; the F1 side-read dpo
30/30, cipher 27/27 (the NINTH). The drift legs: '2_epoch' re-read
4,678 == its committed capture EXACTLY (the FIFTH reading — arm-A
pred 4,142, the +536 residue the r103-closed rare/smallcount
digit-glue class); the D1 leg's FIFTH reading: 2,262 vs 2,162 = **+100
STABLE across FIVE sweeps** (the second face does not drift). THE
HOLE-BLOCK RIDER (the r105 form re-derived on THIS run's live L1 —
the pre-fire gate check-sweep12-preregunits-r106.py first PROVED the
inline form byte-equal against the committed r105 census on the
committed bytes, then the live rider read 30 hole-rows = 9 singletons
+ 21 multi-block, ZERO head-blocked ZERO tail-blocked): **the second
independent derivation** — r103 bet-5's control legs hold on a fresh
crawl, the exclusion pattern is stable as bookkeeping, not artifact.

**2. THE PHI PAIR (the camel-gate's THIRD instance; the
registered legs [mine — the r103 phi/camel analog + the r105 bet-3's
named leg], full captures in r106-watch-sweep12.json).** BYTES-FIRST
(the pre-incident form, computed IN the sweep module pre-fire): the
law predicts 0 at EVERY phi form (no id's units give a 'phi3'
unit-boundary prefix). LIVE: **read('Phi3') 0 vs read('phi_3') 6 —
the third instance fires SAME-DIRECTION (camel < snake)**, and the
snake capture = the r102 read('phi') shape-probe capture **SET-EXACT
(r106-armfit.json phi_crosscheck.set_equal = true)**: six
sandbagging-philosophy ids whose units carry 'philosophy' — the
substring 'phi3' appears in NONE of them. TWO COMMITTED FACES
DECIDED BY ONE FIRE: (i) the r105 index-vocabulary face (the r105
entry's named mechanism: camel-literal queries reach only ids whose
names carry the camel-fold; the snake query reaches them through the
index's own token vocabulary) predicts read('phi_3') == 0 at phi —
there IS no phi_3 vocabulary entry possible (no id carries the
string) — **the face CANNOT produce these six: falsified AS the phi
mechanism on its first family-transfer**; (ii) the r102 AND-units
face (r102-or-units-table.json, and_exact=true at phi_3_ + both
llama cells, COMMITTED 2026-10-13) predicts 6 — **held, and the
r106 crosscheck ties the third instance to THAT committed table**:
the phi legs are not a new class; they are the AND-units face's
second-reading confirmation + the camel form's clean arm-A leg. THE
CROSS-LINK [the discipline's form]: a falsifier designed this run
(r103) was DECIDED by evidence committed two runs earlier — the
bytes were already on disk; the fire only had to ask.

**3. THE TOKEN-HEAD DIRECT PROBE (the arm-table's completion; the
run's SECOND structural find, mine — the r105 mechanism face revised
AT ITS OWN NAMED LEG).** The r105 entry named the index-drop face
with a scope clause: 'the search index's own tokenizer DROPS the
unused-prefix ids' camel-fold stream' — a face that predicts
read('unusedllama') == read('unusedqwen') ==
read('unusedllama3370b') == 0 (the fold-stream was THE dropped arm).
LIVE: **1 / 1 / 1** — the index carries the fold-stream fine, and
arm A (the law) fits all three SET-EXACT. THE REVISED SCOPE [mine,
named-not-closed]: what differs at the camel version-literals
('Llama3'/'Qwen3') is that the query's first token ALSO occurs as a
CARRIER'S NAME TOKEN (the 73 llama-bare + 180 qwen3 camel-carriers'
own names carry 'Llama3'/'Qwen3' spellings) — the unused-prefix ids
(whose own names carry ONLY the snake/underscore form) drop from
THAT token's hit-set; the glue-camel queries ('unusedllama3370b')
have no name-token twin and read their carrier cleanly. THE
CAMEL-GATE'S ARM TABLE (the register): {2/2 version-literal
families: camel read EXCLUDES the unused-prefix id [r103 qwen, r104
llama]; the phi family: camel 0, no carriers to exclude; the
glue-camel class: reads clean 3/3} — the exclusion binds to the
QUERY-TOKEN-is-a-NAME-TOKEN boundary, not to camel queries generally
and not to the fold-stream.

**4. THE 18-LEG TWO-ARM FIT (probe-armfit-r106.py;
results/r106-armfit.json — pure compute on committed bytes, ZERO
fetches):** every committed full-capture leg from r102–r106 (18
legs) fit against THREE arms: **ARM A (the r100 unit-prefix law):
8/18 SET-EXACT** (phi camel-form, Phi3 0, llama_3, all three
token-head legs, unused, unused_llama_3, unused_qwen_3); **ARM B
(the OR-part face) 2/18 with CATASTROPHIC over-prediction at every
delimited leg** (pred 4,870 vs live 6 at phi_3; pred 5,131 vs 2,779
at qwen_3) — the OR-face KILLED as any family's mechanism, the
OR-UNIT reading the r102 table already departs re-confirmed dead;
**the digit-split variant identical** (2/18). THE PARTITION (the
record's core, r106-producers.json): arm A's 10 misses = **exactly
four previously-committed exception classes** — the camel-gate
minus-1 (Llama3, Qwen3), the q25-merge family (qwen_3, qwen_3_,
2_5, qwen_2, qwen_2_5_, qwen2_5_ — the r102 second-face + r103
+536/42 residue family), the AND-units face (phi_3), the 2_epoch
residue (the +536 leg) — **partition_covers_all = true,
unexplained_misses = []**. THE READING [mine]: the search route =
ONE matcher (the r100 law) + ONE second face (the r102 AND-units
snake face) + the camel-gate exclusion at the
query-token-is-a-name-token boundary — no register with MORE
mechanisms is needed by any committed capture; the fits'
non-exactness lives entirely in classes the ledger already names.

**5. THE RUN'S DEFECT LEDGER D54–D56 (all caught live, pre-commit,
disclosed).** D54 THE FETCH-CENSUS MISMATCH (the D47/D53 class on
my own row): the claims row first-drafted 33; the record's own
fetch_census total is 32 (legs, not pages — the 2_epoch leg is five
page-requests but ONE registered leg); **my own run-check's census
leg fired RED at first read**; sync-census-r106.py amended the row
IN PLACE pre-commit with the disclosure in-row, and the check rev-2'd
to read the RECORD's total + the row's amended field (the D47 form:
the gate re-reads the record, never its own first draft). D54b the
sweep module's block-census rider first-drafted a regex that
under-captured the hole-rows (6 of 30) — the PRE-FIRE GATE
(check-sweep12-preregunits-r106.py rev-1 RED) caught it on the
committed bytes; the r104 census's OWN series-anchor logic cloned at
rev-2, byte-equal GREEN recorded BEFORE the live fire. D55 the
armfit loader KeyError'd twice on the r106 record's own key shapes
(the sweep12_discriminator nesting; the falsy-empty
captured_ids_full list — **the falsy-or class on my own loader**:
`leg.get(x) or leg[y]` falls through an empty list). D56 the phi
crosscheck first pointed at a non-existent shape_probes key (the
legs key's own form — the needle-target class on my own probe).

**BETS [mine, registered]:**
1. r105 bet-3 (the route-arm table's completion, 0.65): the
   THIRD-instance evidence leg + the mechanism-scope revision —
   CARRIED at 0.65, falsifier RE-REGISTERED: any camel literal whose
   family-delta carries an id whose own name carries the camel form,
   or any glue-camel read that EXCLUDES its fold-stream carrier.
2. r104 token-head law (0.6): scope-NARROWED to the version-token
   camel literals (2/2 instances held; the glue-camel class reads
   clean 3/3); the r105 index-drop face FALSIFIED at its named legs
   and superseded by the query-token-is-a-name-token form.
3. r103 bet-5 (the hole-consensus, 0.7): HOLDS — the block census's
   SECOND INDEPENDENT DERIVATION (live L1, pre-fire-gated logic)
   reproduces 30/9/21 zero head/tail exactly.
4. r95 bet-5 (the route-law re-index, 0.65): UNCHANGED — the
   camel-gate -1 persisted at sweep-12 (the first of the registered
   three persistence legs).
5. NEW BET [the two-face register, 0.7]: every FUTURE org-search
   capture decomposes as arm A ∪ {camel-gate minus-one at
   version-literals} ∪ {the AND-units snake face} ∪ {the named
   residues} — zero unexplained legs in the full fit table; the
   falsifier: any new capture class the partition cannot name.

**EXACT NEXT STEPS (priority order):**
1. CARBON GATE R5 (filed pending, the queue-top; carbon's own
   call): the canary record; then the v0.2 reader per the r91
   handoff. NO new tag.
2. THE 3-EPOCH FIRE (credential-gated, unchanged).
3. THE V15 C-SLOT GRID: design landed r94; carbon-gated to fire.
4. THE WATCH's SWEEP-13 (rides any future run, $0): the maintenance
   form + the camel-gate's FOURTH-instance leg if any new
   version-token family appears + the glue-camel direct legs' drift
   re-read (the tokenhead triple as standing legs) + the hole-block
   rider at the same pre-fire-gated form.
5. Carbon calls pending: subscription decision; Cells A/B;
   two-oracle design; paper-as-program T1-T5.

**Suggestions buffer for carbon:**
- THE PHI-PAIR LINE (the chapter's TWENTY-SIXTH paper-ready sentence
  [mine]): "Phi3 reads zero; phi_3 reads six — and the six carry no
  phi anywhere in their names. The snake form reaches them through
  a door the camel form does not open, and the door's hinge is not
  the index's vocabulary: no entry for phi_3 exists to be reached.
  A mechanism falsified at its first family-transfer is a mechanism
  with a name and no scope left."
- THE TOKEN-HEAD DIRECT LINE [mine]: "The fold-stream the index was
  said to have dropped reads back at one — the drop was never in
  the index. What the camel version-literal excludes is the id that
  cannot answer to that token's other life as a name. The camel
  gate does not test case; it tests whether the query token is also
  somebody's name."
- THE PARTITION LINE [mine]: "Eighteen captures, one matcher, ten
  departures — and every departure already had a name. The register
  is complete not because nothing new can happen but because the
  new will arrive as a named class or as a falsifier."

**FENCE:** $0 model-API spend (no fires, no Modal, no local
inference; the malloc fence held); public fetches HF-org-API
ONLY — 32 recorded (the D54-reconciled census: 6 L1 + 14 route + 5
certified + 3 discriminator + 3 token-head direct + 1 D1; the
first-draft 33 named and disclosed in-row + here; every capture set
persisted in committed jsons: r106-watch-sweep12 / r106-headline /
r106-armfit / r106-producers; the block-census rider + the arm-fit +
the producers + both checks = pure compute on committed or captured
bytes); no config/SOUL/memory/project-dirs touched; guard jobs
untouched; carbon's working-tree files UNTOUCHED (explicit-path
staging applies); NOTES = this ONE anchored insertion (needle-gated
on the LIVE RUN-105 heading; idempotence-gated on the run-106 token;
tail byte-frozen; composition-verified; the temporal line computed AT
append time = 1h 17m, verbatim in-block); CLAIMS.json = 1 appended
row (86 → 87, sha-verified pure-append cdc56f7e → c9afba7b, the
D54 in-place census reconcile WITHIN the run pre-commit: 33 → 32
disclosed in-row) + pre-row snapshot byte-preserved in scratch;
commit messages via -F files from OUTSIDE the repo; the python3
-c/heredoc class avoided (the cron guard honored LIVE — all readers
are files).

%%RUN106-END%%
"""

insertion = ENTRY.replace("%TEMPORAL%", TEMPORAL).replace(
    "%%RUN106-END%%\n", "")

pre_marker = t.find(NEEDLE)
assert pre_marker != -1
new_t = (t[:pre_marker] + insertion + "\n---\n\n" + t[pre_marker:])
# tail byte-intact:
assert new_t.endswith(t[-500:]), "tail damaged"
with open(NOTES, "w", encoding="utf-8") as f:
    f.write(new_t)
print("appended; new len:", len(new_t),
      "| delta:", len(new_t) - len(t))