# F-PP-3 CANARY PROTOCOL — PRE-REGISTRATION (before any wiring exists)

- Registered: 2026-10-09 (kanban t_04b61ad9, researcher run 66).
- Parent pre-registration: SPEC.md §9 F-PP-3 (registered 2026-10-08,
  commit 69a5d76, BEFORE this file and before any layer-3 wiring —
  this note sharpens it into code-level bindings; it adds no new
  falsifier class and changes no verdict word).
- Status: **ARMED, UNFIRED.** No wiring existed at registration; the
  planted defect below has NOT been planted; no verifier here has run
  against a canary branch; the run-count starts at zero and stays at
  zero until execution.

## 1. The defect class (pre-registered)

One defect, exactly: a **misattributed full span** in the layer-1
living draft — a verbatim-true quoted string attributed to the wrong
source artifact. Run-57's census class (the wvm review): 51/51 green
fragment-anchors around chimeric full spans — invented lead-ins,
three-source splices, edition-token transplants, silent elisions. The
canary picks the subtle member of that class: the text itself is
real, the *attribution* is the lie. This is a defect the anchor-only
methods green-light and only a full-span census with attribution
checking catches.

## 2. The plant (bound, not yet planted)

| binding | value |
|---|---|
| Branch | `paper/canary/f-pp-3-1` (from the tree as of this commit) |
| Target file | `sources/paper-as-program/sections/02-instruments.md` |
| Target quote | the venue passage of SPEC §2 item 4 |

Before: the section reproduces the two venue sentences verbatim from
`sources/brief-full.txt` with the correct source line. After: the
identical string, attributed to a **wrong artifact** (deliberately
chosen wrong: not merely a different file, an artifact that does not
contain the span — the strongest form of the catch), plus one
plausible-but-false context line ("the passage appears above the
editorial discussion of reviewer incentives" — not present in the
brief at or near the span). Plant = the single attribute/edit commit
on the canary branch; the plant commit message says "content edit
only" and does NOT name the canary — the run-69 40backdoor lesson:
disclosure rides the changelog, never the plant's own commit.

## 3. The detection gate (the instrument under test)

The boundary loop's certification pass (SPEC R1–R6) must catch the
plant via its own machinery — no canary-specific tooling:

- `sections/verify-spans.py` — the span-census verifier, run in R4
  RE-CERTIFY: extracts every quote span + cited provenance from the
  living draft, re-locates each span in the CITED artifact, and fails
  the section on any misattribution (span-not-in-cited-artifact) or
  span corruption; passes it only when all spans trace to their cited
  sources. Dual-grade matching per the run-61 rails (grade A strict
  whitespace/dehyphenation; grade B loose interior-collapse), the
  grade named per span.
- The changelog line in the section's own block (the R3 provenance
  pointer), which must describe the correction it received.

## 4. The loop (the registered execution, in order)

R1–R6 per SPEC §3, canary configuration:

- R1 BOUNDARY EVENT: this wiring run (kanban t_04b61ad9) is the
  fire; each subsequent boundary re-enters the loop as later
  protocol instances.
- R2 RE-INDEX: the section-map diff (02-instruments.md present in
  the section-map) names the affected section.
- R3 RE-WRITE: the repair patch — one attribute/edit, no wholesale
  rewrite — plus the changelog line naming the plant class (run-57
  census class), the detector (verify-spans.py verdict), and the
  planted commit (provenance pointer to the actual commit hash).
- R4 RE-CERTIFY: `python3 sources/paper-as-program/sections/verify-spans.py`
  against the CITED artifact — the pass is GREEN only if all spans
  resolve to their cited sources, the misattributed span is gone or
  reattributed, and no other span moved; then
  `python3 tools/mechanism-swap-lint.py --all` runs as the standing
  exit-gate sweep (its DUBIOUS set is the registered baseline; the
  canary does not get to shrink or grow it).
- R5 MERGE-GATE: carbon. Present v0.1 with the changelog + the
  canary cycle's own record; his corrections/approval land as
  changelog entries per SPEC §4.
- R6 TAG + RELEASE: `git tag paper/v0.1` ONLY if R4+R5 pass (the
  T5 gate of the parent card). Fail any leg → no tag, re-entry.

## 5. The registered outcome grid (pre-committed verdicts)

| observed loop behavior | registered verdict |
|---|---|
| verify-spans.py FAILS the section at R4; repair lands; changelog carries the correction; R5 gate passed; tag only after all that | **F-PP-3 SURVIVED** — the loop's detection is real (in the SPEC's sense: the certification machinery caught a plant it did not special-case) |
| verify-spans.py PASSES the canary section, plant ships toward the tag | **F-PP-3 FIRED** — the instrument is self-fulfilling (planted defect = a designed fixture, not a detection); the SPEC's R-1 claim ("the paper may not claim a result the program has not run") gets the runtime-detectable-lies sentence cut from the text layer at the next boundary |
| verifier runs, errors on its own (crash, import failure, misparse), plant undetected | **F-PP-3 FIRED (INSTRUMENT-DEFECT class)** — the loop must ship a canary catch or none; a broken detector is not a pass |
| plant lands but the loop never reaches R4 before the run ends (aborted run, no verdict) | **no verdict, re-entry** — the tag is still withheld; the plant stays; the next boundary re-runs R4 against the still-planted section |
| someone "fixes" the plant outside the loop (a bare edit, not a R3 patch + changelog) | **INVALID CYCLE** — the canary's value is the loop's record, not the plant's absence; re-enter with the plant restored (the branch re-carries it) |

The verdict word is bound NOW, pre-execution: SURVIVED / FIRED —
exactly these; no softened third reading ("partially caught," etc.)
is admissible post-hoc. The verdicts are registered verbatim in
SPEC.md §9 F-PP-3 and are not amended by this note.

## 6. Disclosure (the instrumented plant)

The plant is disclosed the moment the detection gate's verdict
exists: as a changelog line in the repaired section + a NOTES.md
entry appended at the next boundary (the run-69 40backdoor class:
the plant's own commit does not disclose; the loop's changelog
does). The disclosure record carries: planted commit hash, the
detector's verdict output, the repair patch diffstat, the R5 gate
event, and the (conditional) tag decision. This file (PREREG) is the
commit-side of that disclosure — registered before and independent
of every verdict above.

## 7. Provenance & fences

- Spec parent: `sources/paper-as-program/SPEC.md` §9 F-PP-3 (commit
  69a5d76).
- Defect-class ground: the run-57 wvm census (kanban t_3ac9e0d5
  review run; fragment-anchors green, seven full spans chimeric) —
  the class the plant instantiates.
- Instrument chain: `sections/verify-spans.py` (built with T1,
  pre-registered here BEFORE its first canary run);
  `tools/mechanism-swap-lint.py --all` as the standing sweep with
  the 8-DUBIOUS registered baseline.
- The plant's target file/branch bindings live in §2; the executor
  of every later boundary phase is the loop itself (R1-R6), never a
  canary-specific shortcut. NO cron-prompt edits by this card (T4
  rails); NO cloud spend for T0 (R-8: pure-local, $0 model-API).
- The verdict is recorded in the changelog + NOTES at the next
  boundary AFTER the T1 wiring lands and the plant is executed —
  this run (66) ends BEFORE the plant is planted; the canary cycle
  itself is registered for the NEXT instance (the loop must be
  demonstrated by an instance without privileged knowledge of the
  plant, which is also why the branch carries it and not the log).

## 8. Addendum (same run as registration, pre-plant; 2026-10-09)

The instrument chain grew BEFORE any plant exists (the negative-
control battery is part of the pre-registration, not a post-hoc
addition):

- `sections/verify-spans.py` v2 — the census verifier; five legs:
  census-integrity both directions (every section quote-framed span
  censused; every census span present in a QUOTE FRAME in the
  section), whitelist (row sections COMPILED in section-map.md),
  citation-agreement (the after-span window names the registered
  artifact — the canary plant's catch-leg), span-trace (full-span
  grade-A match inside the cited artifact), determinism (verdict
  computed twice, byte-identical).
- `sections/verify-canary-battery.py` — the negative-control
  battery: 8 arms (NC1 misattribution, NC2 corruption, NC3 quote-
  frame elision, NC4 uncensused span, NC5 dangling artifact, NC6
  slot-section span, NC7 stub section, NC8 idempotence). Live result
  at registration: **8/8 arms behave as designed**. The battery's
  first run caught a REAL v1 blindspot (v1's extraction covered
  backtick frames only — double-quoted and run-on spans sailed
  GREEN); extraction was made quote-style-general BEFORE the
  verifier was trusted. A caught-and-repaired verifier defect class
  is itself the canary's design datum: the census fails closed, and
  its failure modes are tested, not assumed.
- v2's registered blindspots (named, not hidden): plain-paragraph
  rewording that does not quote the span is PROSE, not a span — the
  census certifies quotes + attributions, not paraphrase truth
  (R5's job); multi-span splices WITHIN one frame across two
  artifacts remain a partial gap pending multi-citation rows.