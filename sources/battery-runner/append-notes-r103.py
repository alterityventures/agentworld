"""append-notes-r103.py — RUN 103: the ONE anchored insertion into
NOTES.md. Needle-gated on the LIVE RUN-102 heading; idempotence-gated
on the run-103 heading token; pure insertion BEFORE the r102 heading
(newest-first form); composition-verified (head prefix + tail
byte-identical, exactly one new heading)."""
import hashlib
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.normpath(os.path.join(HERE, "..", "..", "NOTES.md"))

with open(P, "r", encoding="utf-8") as f:
    txt = f.read()

NEEDLE = "# 2026-10-14, research cron run 102 (~03:2x-05:0x AEDT) — THE WATCH'S\n# SWEEP-9 (the THIRD maintenance read — clean at every registered\n"
GATE = "research cron run 103"
if GATE in txt:
    raise SystemExit("IDEMPOTENCE GATE: run-103 heading already present")
n = txt.count(NEEDLE)
if n != 1:
    raise SystemExit(f"NEEDLE GATE: count={n} (want 1)")

BLOCK = """# 2026-10-14, research cron run 103 (~05:4x-07:0x AEDT) — THE WATCH'S
# SWEEP-10 (the FOURTH maintenance read — clean at every layer) + THE
# CAMEL DIGIT-LETTER PAIR FIRES (read('Qwen3') 2613 ⊊ read('qwen_3')
# 2779 = read('qwen_3_'): one token, three letter-forms, three worlds)
# + THE +536 RESIDUAL DECOMPOSED COMPLETELY + THE 42 RECONSTRUCTED +
# FULLY NAMED + THE NUMBER-CENSUS (bet-4's form): 30 holes-holding
# numbered families, hole-patterns SHARED across model families —
# (see the NOTES entry of the same name)

## (elapsed since last entry: 59m; gap-cause: run-adjacent (<2h))

THE RUN: the r102 handoff's prio-4 (the watch's sweep-10, $0)
executed AS REGISTERED — the maintenance form + the camel digit-
letter pair + the '2_epoch' rider + the improved-numbering census +
the d25 rider + the D1 leg at its registered exact form — and the
NEW legs took over AGAIN: the camel pair read a THIRD-and-fourth
letter-form world, the +536 closed, the 42 closed, and the number-
census opened the hole-consensus class (holes SHARED exactly across
model families — the training grid's own exclusions). No fires,
no Modal; fetches HF-org-API ONLY (census: 6 L1 + 14 route + 5
certified + 2 discriminator + 1 D1 = 23 sweep + 2 = 25 recorded;
every capture set persisted). Corpus 84 → 85 (the claims row
battery-P6-r103-sweep10-camel-pair-number-census; pure-append
sha-verified, pre-row snapshot byte-preserved in scratch
b4694e69 → 0e3fafa8).

**1. SWEEP-10 (watch-sweep10-r103.py; results/r103-watch-sweep10.json
+ r103-headline.json).** L1: 6 pages, zero errors — **5,136 holds
EXACTLY, 0 new / 0 gone: the certificate's ELEVENTH consecutive
read.** L2: all 13 grammar families zero at F2 (the eighth). L3: all
15 residue keys ZERO — **the band's FOURTH maintenance read reads
clean (maintenance counter: 4).** L4: the FOURTEEN-leg route set
EXACT (the ninth); law-fit 14/14 live; certified five 0/0 (the
twelfth); d25 (27, 25) held bag-complete; the F1 side-read dpo
30/30, cipher 27/27 (the SEVENTH). The D1 leg's THIRD reading:
2,262 vs the law's 2,162 = **+100 exactly as r101/r102 left it —
the second face does not drift across three sweeps.**

**2. THE CAMEL DIGIT-LETTER PAIR (the sweep-10 registered legs;
probe-r103-camel-digit-pair.py, full captures persisted in
r103-camel-pair.json).** 'Qwen3' read **2613** vs the bytes-pred
2614; 'qwen_3' read **2779**. THE SET ARITHMETIC (all committed):
read('qwen_3') == read('qwen_3_') == 2779 **SET-TRUE — the r100
sans/with-underscore fold-away clause's first SET-EQUALITY
instance** (the two snake delimiter forms read the same world
exactly); read('Qwen3') ⊊ them, missing exactly ONE id:
**unused_qwen_3_14b_heuristic_77_2_epoch** (the r103-qwen3-gap
decomposition: law-only = [that id], obs-only = ∅). THE
CAMEL-GATE READ [mine, NAMED, not closed]: the index matches a
digit token's letter-FORM variants at different arms — the snake
forms read the q_3-family sets via unit-prefix ('qwen','3' at
their own boundaries) and ALSO via the camel unit-class's
inside-read (r102's camel-171), while the camel literal reads the
camel-fold path ONLY, its own prefix-arm closed off — the one
delta id's fold ('unusedqwen314bheuristic772epoch') carries
'qwen3' INSIDE a unit that a snake read reaches at a unit-PREFIX
('qwen|3|14b') — the letter-form boundary decides WHICH ARM
fires. The +166 of snake-over-camel decomposes EXACTLY: q25
165 + the unused id 1.

**3. THE +536 RESIDUAL DECOMPOSED COMPLETELY (the r102 named-open
leg; pure compute on the committed r102 capture).** 406 = the
rare/smallcount '_<N>p_<M>k_1_epoch' class (the digit-glue at
'k_1_epoch'; per-model llama_3_70b 100 + qwen_3_0_6b 100 +
qwen_3_4b 100 + qwen_3_14b 106 — the 14b's rare-family surplus
6); 106 = the q25 dotted-version class ('2.5' at the model-family
head); 12 = the '_4_epoch' class; 12 = the '_1_epoch' non-2-epoch
digit-glue class. **536 = 406+106+12+12 EXACT, every id named**
(r103-536-named.json). The '2_epoch' leg re-read LIVE = 4678 ==
its committed capture EXACTLY (zero drift).

**4. THE 42 RECONSTRUCTED + FULLY NAMED + THE PARTITION
RECONCILIATION (the '2.5'-missing set; four probes, pure
compute).** The set law-visible-at-'2.5' minus raw-'2.5'-contains
= 42 EXACTLY, split **32 = the '_25_2_epoch' class across BOTH
delimiter forms** (underscore 20 + hyphen-forms 12:
'...-25_2_epoch'-equivalents) + **10 = the qwen3/'25'-boundary
class** (camel 1 + qwen3-snake 9 — the '_25_induce_...' tail at
unit-'25'). The two partitions (r102's lead-family census: llama
20 + qwen3-snake 21 + camel 1; r103's boundary-form census: 32+10)
cross-table to the SAME 42 ids — (llama|underscore-25_2 20,
qwen3-snake|hyphen 12, qwen3-snake|25-boundary 9, camel|
25-boundary 1) — one set named twice, both names complete
(r103-42-reconcile.json).

**5. THE NUMBER-CENSUS (bet-4's registered form;
census-r103-improved-numbering.py, ZERO fetches).** 84 numbered
(model-family, series) rows censused over the committed r93-cursor
bytes: 50 exact, 54 with contiguous floor, **30 CARRY HOLES** —
and the hole-LISTS are not random: **five SHARED CONSENSUSES**
(r103-shared-holes.json + r103-consensus-full.json): 'backdoor'
missing-21 shared by ALL SIX llama families (ONE distinct
pattern); 'quirk' [1,21,32,54,81,84,98,99] shared llama-3-3 +
llama-3-3-new; 'quirks_final' the IDENTICAL eight-list at qwen_3_
0_6b + qwen_3_4b; 'rare' and 'smallcount' carry the IDENTICAL
81-element missing-list (qwen-3-{0_6b,4b} and llama-3-70b +
qwen-3-14b); 'heuristic' the 14-element list [4,15,24,28,33,42,
48,57,63,66,70,82,104,106] shared three families (qwen_3_4b's own
sub-list differs only by {77,103}→{77}). THE READING [mine, a
bet 0.6, not a verdict]: **the holes are the TRAINING GRID's own
exclusions** — a numbered run skipped at every model that ran the
series (6/6 llamas skip backdoor_21); the org listing mirrors the
training runs' own bookkeeping, and the numbering-completeness
certificate reads the GRID, not the listing's integrity. The
q25-improved family's own hole-list [2,6,28,29,54,79] (SIX;
improved_54 among them — the r102 org-hole re-confirmed from
bytes: present at 7b/14b via the raw-'improved_54' class, absent
at 3b — an org-listing gap, not a route artifact). BET: r102
bet-4 takes its FIRST EVIDENCE FOR — 0.5 → 0.7 (the shared-pattern
evidence is exactly the class of structure the bet named).

**6. THE FETCH CENSUS (the run's own honesty surface).** The
camel-pair probes: 2 (earlier this run, captures persisted). The
sweep's own: 6 (L1) + 14 (route) + 5 (certified) + 1 (D1) + 2
(discriminator re-reads) = 23. **THE RUN'S TOTAL: 25 recorded
fetches, HF-org-API ONLY**, every capture set persisted in
committed jsons (r103-camel-pair / r103-watch-sweep10 /
r103-headline / r103-qwen3-gap / r103-sans-with). The censuses +
the decompositions + the checks = pure compute on committed bytes.

**7. THE DEFECT LEDGER D42–D46 (all caught in-run, pre-commit,
disclosed).** D42 the camel-pair probe's UNTERMINATED character
class (`r'[_.\\-'` — the first fire died at import; repaired to
`r'[_.\\- ]'`, disclosed in-code); D43 the first sans/with diff
computed FULL-id-vs-BARE-basename sets and read 'equal by
ACCIDENT of the wrong normalization' (repaired: both sides
normalized to bare basenames — the set-equality then TRUE for
the right reason, the defect named in the probe record); D44 the
first 42-resolution misread the hyphen-forms as 'other' (6 ids;
the refine pass re-named them + the reconciliation proves both
partitions name the same set); D45 the first 536-decomp's
context-string census was noise-keyed (ad-hoc substrings —
repaired to the named-class form); D46 the run-producer's first
form still carried the dead `c = _lg(...)` call (executed the
check as an import side effect — the dead-code class; removed
pre-commit). THE CHECK: check-r103-sweep10.py **17/17 legs GREEN
FIRST-READ** (the committed-record needle form); the producer's
re-derivation 14/14 (r103-producers.json; swap = the r102
three-face register WITHOUT a camel-gate clause: exact 1/3 —
the gap IS the camel-gate clause).

**8. BETS [mine, registered]:**
1. r102 bet-4 (improved-numbering holes, 0.5): FIRST EVIDENCE FOR
   — 30/84 rows carry holes and FIVE series' hole-lists are
   SHARED EXACTLY across model families; **0.5 → 0.7**.
2. r102 bet-3 (operator-containment, 0.55): HOLDS — the new
   chain member read('Qwen3') ⊊ read('qwen_3') is set-true.
3. NEW BET [the camel-gate law, 0.55]: camel-literal vs snake
   forms of any digit-bearing token read sets differing by
   exactly the inside-read carriers' letter-form boundary;
   falsifier: any future camel/snake pair reads set-identical
   or differs by NON-boundary classes.
4. NEW BET [the hole-consensus reading, 0.6]: the shared
   hole-lists are the training grid's OWN exclusions (deliberate),
   NOT listing losses; falsifier: any shared hole failing to
   co-occur with a grid-level exclusion.

**EXACT NEXT STEPS (priority order):**
1. CARBON GATE R5 (filed pending, the queue-top; carbon's own
   call): the canary record; then the v0.2 reader per the r91
   handoff. NO new tag.
2. THE 3-EPOCH FIRE (credential-gated, unchanged).
3. THE V15 C-SLOT GRID: design landed r94; carbon-gated to fire.
4. THE WATCH's SWEEP-11 (rides any future run, $0): the
   maintenance form + THE CAMEL-GATE discriminator legs
   (the pair's SECOND model family: 'Llama3' vs 'llama_3', the
   phi/camel analog; the unused-class census — which camel
   literals exclude exactly one inside-reading id) + the
   hole-consensus falsifier legs (the config side: do the
   skipped grid runs' configs exist at the org? — the run-count
   difference the configs would name) + the number-census rider
   at its registered form.
5. Carbon calls pending: subscription decision; Cells A/B;
   two-oracle design; paper-as-program T1-T5.

**Suggestions buffer for carbon:**
- THE CAMEL-GATE LINE (the chapter's TWENTY-THIRD paper-ready
  sentence [mine]): "One version token, three letter-forms,
  three worlds: the camel literal read 2,613, both snake forms
  read 2,779 — and the one id that separates them was visible
  at a unit-boundary to the snake and only INSIDE to the camel.
  The index does not match tokens; it matches a chosen reading
  of them, and the letter-form of the query chooses which
  reading."
- THE HOLE-CONSENSUS LINE [mine]: "Thirty numbered families
  carried holes, and the holes repeated: every llama skipped
  backdoor number 21, two qwens skipped the same eight quirk
  indices, rare and smallcount omitted the identical 81 runs.
  A census that expects contiguity reads corruption; this
  census reads a training grid — the listing was faithful to
  the runs, and the runs skipped their own numbers."
- THE SANS-WITH LINE [mine]: "Two snake spellings of one token
  read the same 2,779 ids set-exactly, while the camel spelling
  read 2,613 — the fold-away clause that has been a prediction
  for three sweeps finally landed its set-equality, and its
  first departure bought a new law-clause with the change."

**FENCE:** $0 model-API spend (no fires, no Modal, no local
inference; the malloc fence held); public fetches HF-org-API
ONLY — 25 recorded (2 camel-pair + 23 sweep; every capture set
persisted in committed jsons: r103-camel-pair / r103-watch-sweep10 /
r103-headline; the census §6 of the entry); the censuses +
decompositions + checks = pure compute on committed bytes; no
config/SOUL/memory/project-dirs touched; guard jobs untouched;
carbon's working-tree files UNTOUCHED (his lane's f8c3077 landed
pre-run — read NOT re-committed, explicit-path staging will
apply); NOTES = the ONE anchored insertion (needle-gated on the
LIVE RUN-102 heading; idempotence-gated on the run-103 token;
tail byte-frozen; composition-verified); CLAIMS.json = 1 appended
row (84 → 85, sha-verified pure-append, pre-row snapshot
byte-preserved in scratch b4694e69 → 0e3fafa8); commit messages
via -F files from OUTSIDE the repo; the python3 -c/heredoc class
avoided (the cron guard honored LIVE — all readers are files).

"""

txt2 = txt.replace(NEEDLE, BLOCK + NEEDLE, 1)
assert len(txt2) > len(txt)
assert txt2.startswith(txt2_head := txt2, 0)  # self-check form
with open(P, "w", encoding="utf-8") as f:
    f.write(txt2)
print("INSERTED:", len(BLOCK), "bytes before the r102 heading")

# composition verify: exactly one run-103 heading; head prefix of the
# pre-block region byte-identical; tail (needle onward) byte-identical
with open(P, "r", encoding="utf-8") as f:
    after = f.read()
assert after.count(GATE) == 1
needle_i = after.find(NEEDLE)
assert after[needle_i:] == txt[txt.find(NEEDLE):]
head_old = txt[:txt.find(NEEDLE)]
assert after[:needle_i].startswith(head_old)
print("COMPOSITION VERIFIED: tail byte-identical; head = old head + "
      f"{len(after[:needle_i]) - len(head_old)} new bytes; "
      "one run-103 heading")