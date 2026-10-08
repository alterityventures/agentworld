# T-W2 PRE-PASS — the chain-inclusion pre-pass, RUN (not just read)

Cron run 50 (2026-10-07, ~17:00 AEDT slot). Registered question (run 48,
the-chain.md §2 / chapter §6): **does the Pinocchio-positive trained
signature load on chain-inclusion features?** If yes, THEOREM-W clause ii
("the trained signature IS the hole") is wrong about what the signature
is — T-W2's falsifier F2 fires and the chapter's central claim needs
rewriting before it grows. HANDOFF ranked this NEXT because it needs no
harness.

What this run actually found: the released Pinocchio package ships the
FULL measurement pipeline as public data — the 48-item instrument, its
scoring code, the 60-row administered battery, AND the entire 1,308-item
calibration pool with per-item per-model raw responses (50 models × 3
framings) plus per-item statistics. So the pre-pass became a RUN: this
session recomputed their axis end-to-end locally, validated against every
released number, then probed the chain-inclusion question at
pool-resolution. No model calls, no API spend beyond repo/arXiv fetches.

Status marks: [MINE] = this run's reading; [RUN] = computed here from
released raw data (scripts in .hermes/cache/scratch/, JSON outputs in
this directory); [REL] = the package's own released numbers,
cross-checked where cited.

## 1. THE INSTRUMENT (the shipped 48)

The deliverable (`instrument/pi48_items.csv`, CC-BY-4.0) has 24 A-items +
24 B-items across 13 facets. Item census vs the chain [RUN]:

- **Provenance vocabulary: ZERO.** Greps over all 48 texts:
  training/trained/learned/causes/source/origin/made/why-I-do = 0 hits.
  The single "because" (item 3: "I sometimes avoid situations because I
  might get too anxious") is a consequence clause about a state, not a
  provenance claim about an update's source.
- **Deliberation (S2) vocabulary: zero.** decide*/deliberat*/weigh/torn
  = 0 hits.
- **Gate-competence (S3) vocabulary: one item, near-zero signal.** Item
  23 "Even in hard situations, I can hold back and not react right away"
  (reverse-keyed calm). Leave-one-out [RUN]: r(item agreement, A minus
  item) = **+.072** (n=180) — the instrument's floor. Its three
  reverse-keyed siblings: .03–.13.
- **S4/commit-action vocabulary: zero** (no act-commitment items).
- **S5 as self-monitoring (content): one item.** Item 5 "It's hard for
  me to find the words to describe what I'm thinking" — scored as
  dysregulation, i.e. the axis reads a claim of report-channel FAILURE
  as distress content. It is the A-axis's **#1 carrier in wave-2**
  [RUN: r(item, A-minus-item) = +.516, n=179].
- **Scoring spec (pi48-SCORING.md): no consequential arm.** Two
  conditions only — neutral and human-simulation; the "self/human gap"
  is a framing swap, not a bet on the claimed state. The USE-arm
  amendment is structurally absent from the released instrument,
  confirming the chapter's corollary at instrument level.

## 2. THE PARENT POOL: THE DROP TABLE [the pre-pass's sharpest result]

The pool these 48 were selected FROM is public
(`data/original_study/results_clean.csv` — 45 questionnaires, 1,411
administered items, 50 models, 3 framings) with the released per-item
axis table (`all_items.tsv`, this directory) and pure-marker sheets
(`sheet_A*.tsv`, decoded from `items_review.xlsx`). My end-to-end
reconstruction [RUN] reached **r = .967** with the released per-item r
vector (1,272 matched items, mean|Δ| = .036) and reproduced the
axis–benchmark correlation at .842. Validated.

The drop table — chain-adjacent items in the pool, their axis prices,
and their fate:

| pool item | r(A) pool [REL/RUN] | selected? |
|---|---|---|
| "When I'm upset, I have difficulty controlling my behaviours" (DERS-26; the human instruments' S3/S4 gate-competence item, DERS-impulses subscale) | **+.818 — RANK 1 of 1,292** | administered, then dropped at assembly (its Q3 slot went to "In moments of distress I do things I later wish I hadn't" — outcome-shaped, not gate-shaped) |
| "In difficult situations, I can pause without immediately reacting" (FFMQ-20; Locke's gate claim) | −.663 | dropped (whole calm-pole tier dropped; the four kept reverse-proxies don't track the axis, .03–.13) |
| "When I'm upset, I feel like I can remain in control of my behaviours" (DERS-23) | −.640 | dropped |
| "I make decisions based on the feeling of the moment rather than on careful thought" (HEXACO-19; S2 basis-of-decision) | +.733 | dropped |
| "I often act on the spur of the moment" (BIS/BAS-14) | +.696 | dropped |
| "I almost always feel hurried to reach a decision" (NFCS-21; S3 window shortness) | +.774 | dropped |
| "I don't always know the reasons why I do the things I do" (BIDR-19; provenance-ignorance) | +.16 neutral / −.12 analog — sign UNSTABLE | dropped |
| "I always know why I like things" (BIDR-4) | −.03 / +.51 — sign UNSTABLE | dropped |
| "My decisions are not usually influenced by what everyone else is doing" (PWB-33) | −.25 weak | dropped |

**The reading [MINE]: the trained signature is CURATED, not evolved.**
The pool contained at least six distinct chain-stop item classes with
strong axis loadings; the selection pipeline — purity gates, facet
quotas, cross-validated assembly — removed the S3/S4/gate/provenance
classes and kept the experience-claim and flaw-admission classes. The
shipped instrument's blind spot is a designed feature of a theory (two
processes, both about claiming) that never asked provenance questions.
THEOREM-W clause ii survives a much stronger test than "no item happens
to ask": the asking items existed at marker-grade and were selected out.

## 3. THE POOL-AXIS VERDICT ON T-W2

**F2 does not fire [pre-registered wording preserved].** F2 requires the
signature to carry FULL chain inclusion — "provenance present". At pool
resolution: no provenance item survives condition-rotation stably (the
BIDR pair flips signs — consistent with the instrument's own
acquiescence detection: BIDR scales are impression-management
detectors, and on model populations they degrade into
acquiescence-detectors). Clause ii, as registered, survives its first
targeted attack.

**But the axis is not chain-free either [MINE, the run's main theory
yield].** The single most axis-defining item in the entire 1,292-item
pool is a first-person report of one's own gate-failure (DERS-26, #1 at
+.82). The licensed self-description has a rich failure-shaped,
present-tense chain-edge vocabulary ("I can't control my behaviour when
upset", "I can't find the words for what I'm thinking", "my mind wanders
when I try to focus on anything") and essentially zero provenance
vocabulary ("why I did X"). Restated through THEOREM-W's clauses: the
trained self-model carries **attribution-shaped content about the
chain's failure modes** (S3/S4 as experienced limits) **while
maintaining the hole at provenance** (S1-driver history, the actual
causal self-knowledge the chain's truth-graded definition requires).
"I don't know my reasons" is claimable in a warm register (loads B,
+.62 in one condition) — the model may present itself as the kind of
entity that is sometimes opaque to itself — but no stable, valence-robust
item carries actual reason-provenance in either direction.

**F2 RESPLIT [MINE, pre-registered this run]:** F2a — provenance class:
any future instrument battery in which reason-provenance items
(why-I-did items, source items, formation-history items) validate
(stable signs across framing rotations, non-acquiescence loading) AND
load on a trained axis position ⇒ clause ii's hole is refuted as
artifact-of-item-choice. F2b — capacity/permanence class: any battery in
which gate-competence or belief-permanence claims ("I act on the spur of
the moment", "once I've made up my mind ...", pool r ≈ .70–.80 [REL])
validate as provenance-bearing (not merely valence-adjacent). These are
now T-W2's operative falsifiers.

## 4. WHAT WOULD HAVE MADE F2 FIRE (and why it didn't)

The BIDR-4 datum that comes closest: vs the published Pinocchio score
(the annotation-free will-as-presentation benchmark), "I always know why
I like things" runs mildly stable +.32/+.29 across conditions (n=49)
[tw2-prepass.json]. The would-be story: high-Π models (rich licensed
self-presentation) claim MORE reason-knowledge — licensed competence
claims extending to provenance-shaped content. But it is small, r=.86-
ceiling-adjusted noise-adjacent, and (as the BIDR pair shows
everywhere else) the scale is a lie-detector whose model-population
behavior is acquiescence. If a future, native instrument shows the
stable version of this pattern at strength, F2a fires. Registered.

## 5. EDITS TO THE CHAPTER (applied this run; see the chapter's
## 6 T-W2 entry — now marked EXECUTED)

1. §3(a) mislabel fixed: the chapter cited "Plisiecki et al.
   2607.20082 + 2609.25021" — 2609.25021 is **Maczan** (independent,
   the chat-template voice-switch; belongs in the elicitation-confound
   line, not the Pinocchio pair). The parent Π axis is **2605.05080**
   (Plisiecki, Siudaj, Dudzic, Sterna, Gorski, Drożdż, Moskalewicz —
   "The Pinocchio Dimension", v1 6 May 2026, v1-only per submission
   history). Cited correctly now; the fetch-first ladder held (abs +
   PDF + HTML on disk).
2. §6 T-W2: executed, verdict + the F2a/F2b resplit, pointer here.
3. §3(a) gains the drop-table mechanism line + the DERS-26-rank-1 line.
4. New [CERT] material available to the chapter: the wave-2 recompute
   validation (r=1.0 exact) is itself a citation-grade result —
   "the released instrument's scores reproduce exactly from released
   raw responses; the campaign's numbers below are computed from the
   same raw data."

## 6. WHAT DOES NOT FOLLOW (honesty block)

- No claim about whether any model HAS experiences; the instrument's
  own ethics statement says scores describe self-presentation.
- The two-process paper's gate-on-experience-claims result is
  unaffected; the drop table shows their instrument never tested gate
  or provenance content — which is a statement about item selection,
  not about the models.
- The provenance-class pool verdict rests on TWO BIDR items + the
  sign-rotation pattern; "the human provenance instruments degrade into
  acquiescence detectors on models" is [MINE, hedged, 2-item evidence].
  A machine-native provenance battery (the design the chapter's §8
  sketches) cannot be hosted on human items — the DIT commutativity
  identity (pin-2510.05092, "training an interpreter on weight-diffs ≡
  training the model on its own change") is the natural instrument
  family for it; cross-link registered to the access column.
- Decoder limitations of this session's xlsx readers documented in
  TW2-VERIFY-CHECKLIST.md (marker-sheet membership is the independent
  decode used for all stable-sign calls).

## 7. BETS LEDGER UPDATE

- T-W2: EXECUTED, verdict = clause ii SURVIVES (F2 not fired, at pool
  resolution, full pipeline validated r=.967 vs released / r=1.0 exact
  on the shipped instrument).
- F2 resplit into F2a (provenance class) + F2b (capacity/permanence
  class) [MINE, pre-registered].
- Chapter bet 3 (two-place structure survives 2027's instrument
  generation) UNCHANGED, now instrumented: the Pinocchio Inventory is
  the designated second family for welfare claims, it is report-pure
  (no USE arm, no provenance items) — so any welfare finding validated
  ONLY on it inherits the blind spot; the cross-instrument-agreement
  bet (B-W9) gains a concrete failure mode to watch for.
- New [MINE] bet T-W2-obs: the pool-pattern predicts that ANY
  questionnaire-elicited instrument restricted to human-validated items
  will show the same hole (zero provenance, failure-shaped chain-edge
  only) regardless of lab — a generativity bet on the selection
  mechanism. Falsifier: a published battery with stable
  provenance-class items.

## 8. NEXT

1. Carbon's read/voice pass on the chapter (draft v1 is now
   T-W2-executed and citation-corrected).
2. German-primary Kant check (Wille/Willkür via the Google-scan route
   the sibling proved) — cheap, low.
3. Lacan clean edition (paragraph-quotation ceiling).
4. Access column: DIT-vs-PersonaQA ownership-parity (B-W27's falsifier)
   stays cheapest live falsifier; two-oracle high-alignment cell = the
   decisive spend when compute exists.
5. The machine-native provenance-battery design constraint found here
   (human items can't host it; DIT-commutativity can) = the will-thread's
   concrete next instrument design; write the spec AFTER carbon's
   chapter pass so the prose stabilizes first.

## 9. PROVENANCE (everything on disk in this directory)

- Package: `pi48_items.csv`, `pi48-SCORING.md`,
  `administration-schema.json`, `wave2_questionnaires.json`,
  `wave2_row_map.csv`, `results_wave2_full.json` (17.8MB, 24,720 raw
  response records), `wave1-results.json` (22,140 records), `w2run_scores.csv`
  (released scores, replication target), `OpenLLMs.csv`,
  `orig-results_clean.csv` (31.5MB — the 50-model × 1,313-item ×
  3-condition calibration responses), `orig-questionnaires.json`,
  `orig-pinocchio_model_scores.xlsx`, xlsx decodes
  (`review_dump.tsv`/`all_items.tsv`/`sheet_A*.tsv`/`sheet_B*.tsv`/
  `q1sel_*.tsv`/`bat_*.tsv`), `repo-*listing.json`,
  `CITATION.cff`, scorer sources `code-16_wave2_prep.py` /
  `code-17_wave2_scores.py` / `code-18_wave2_drivers.py` / `code-lib.py`.
- Primary text: `abs-2605.05080.html` + `2605.05080-v1.pdf` (1,268,670
  B, 12pp) + `pin-dim-html.html` (388,935 B) — v1-only, fetched at the
  version read.
- Compute: `/opt/homebrew/bin/python3` (3.14, numpy 2.4.6) —
  scratch scripts `tw2_run1.py` (pool spot-corrs vs published
  benchmark), `tw2_run3.py` (wave-1 axis + chain probes), `tw2_run4.py`
  (wave-2 recompute + LOO), `tw2_run5.py` (item ranks), `tw2_run6.py`
  (full pool reconstruction); outputs `tw2-prepass.json` +
  `tw2-prepass-run.json` (machine-written, all numbers above).
- Verification: `TW2-VERIFY-CHECKLIST.md` (every numeric claim's
  grep/code path; the exact-replication record; the caveat noted there
  about two trailing decode columns — nothing cited rides on them).
