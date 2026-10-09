"""append-notes-r85.py — RUN 85: the NOTES entry, APPEND-ONLY:
marker-gated on the RUN-84 marker; the temporal line verbatim (the
rail: computed AT APPEND time via the instrument subprocess); pure
insertion after the marker's closing line; idempotent (a second run
refuses)."""
import subprocess

P = "/Users/curtisfox/agentworld/NOTES.md"

line = subprocess.run(
    ["/Library/Developer/CommandLineTools/usr/bin/python3",
     "/Users/curtisfox/agentworld/sources/temporal-handoff.py"],
    capture_output=True, text=True).stdout.strip()
print("temporal:", line)

raw = open(P).read()
MARK84 = ("## RUN-84 ENTRY MARKER (do not re-append; the append tool "
          "gates on\n## this string)")
if "RUN-85 ENTRY MARKER" in raw:
    print("run-85 marker already present — REFUSING double append")
    raise SystemExit(1)
assert MARK84 in raw, "the run-84 marker not found — the anchor moved; read the log tail first"

ENTRY = f"""
{line}

## 2026-10-09, research cron run 85 (~14:4x-15:1x AEDT) — THE CENSUS
## SWEEP + THE 14B DESIGN-NOTE PASS v2: the thirteen-file away-census
## join (102/1760; ZERO unclassed; floors hold) + the interp
## UNIQUE-READ census (72/928 -> 26/448 — the fingerprint's honest
## denominator first priced) + the address-dose table r2 (twelve
## slots; FB class-exclusive 0/256; FC-ctx2 the 1e corridor / the 2e
## lock) + the 14B design note from the listing byte-set (the run-84
## gate-probe lesson's second live catch: the D1 verifier caught the
## draft's memory-named id) (a census/design run, $0, NO fires)

THE RUN: the run-84 registered priorities 3 (the away-census join) + 1
(the 14B design-note pass v2) executed in one sweep, $0, no fires, no
Modal app touched. FOUR claims rows registered (3 PASS / 1
SKIPPED-by-design; corpus 58: lint --all 43 PASS / 14 DUBIOUS-as-
designed / 2 sibling SKIPPED — the registered floor intact).

**1. THE THIRTEEN-FILE CENSUS JOIN (battery-P6-v12v13-census-join-r85,
PASS gap 0.138).** The r83/r84 deferred sweep executed: BOTH the v12
(11 cells) and v13 (6 cells) populations join the away-census in ONE
map growth — producers-r85-census.py imports the r82 module's grown
sets as its base (the map lineage ONE chain: r78 -> r82 -> r85;
claims-producers.py stays FROZEN per the r82 decision). The map-hole
was priced pre-edit (the r82 pattern): 496 stored rows / 25 picks
unclassed under the frozen map. The census: **102/1760 = 5.80%**
(was 72/1088 = 6.62%) — subject 30/448 UNCHANGED, ia_subject 0/128
(the floor at its fifth population), zero_delta 0/256, ZERO unclassed
cells. The registered reading: the stored rate FALLS because the
joined threshold reads are mostly release-NEGATIVE — the floors'
denominators grow while they stay at zero. The TH-family's own
dedup: 384 stored TH rows -> 256 unique pop-keys (v13's four cells are
read-identity replays of v12's four — the bit-census at census level).
ONE join defect CAUGHT pre-commit [mine]: my first census sim appended
v10/v11 to the file list although they are ALREADY in
_AWAY_CENSUS_FILES — 192 spurious rows; the file-list set-assertion
(len == len(set)) caught it; the join's registered rule grows: **every
join probe asserts its file list is a SET** [mine].

**2. THE INTERP UNIQUE-READ CENSUS (battery-P6-interp-unique-census-
r85, PASS gap 0.24) — the run's headline [mine].** The away-release
fingerprint's HONEST denominator, priced for the first time: the interp
class's stored **72 picks / 928 rows collapse to 26 unique away-picks
in 448 unique reads** under the pop_key union. The replays collapse
EXACTLY as the two-state pool law predicts: A-TWIN-RPL 192->32 (five
fires of the same population), VERB-TWIN 160->32 (four fires), the TH
legs 64->32 each. The fifteen normalized states carry TWELVE
address-slots. THE HONEST READING [mine]: replication has never added
a read — 448/26 is the COMPLETE measured surface of the away-release
at 3B to date, and every new fire so far has been a re-read of it
(stored rows grow, identities do not). The unique rate (26/448 =
5.80%) reads BELOW the subject class's unique rate (22/288 = 7.64%):
the release's SCARCITY is the content — twelve slots across fifteen
states' eight direction-cells each.

**3. THE ADDRESS-DOSE TABLE r2 (battery-P6-address-dose-table-r2-r85,
PASS gap 0.995).** The r82 registered tables grown with the threshold
family's members, all unique reads: FB stays CLASS-EXCLUSIVE — A-TWIN
FB-ctx0 7.0 + the ctx1 0.0-tie, the verb classes FB-ctx1 (2.0 at 2e /
2.5 at 1e), and now measured across the WHOLE threshold family: 0/256
FB reads — the FB exclusivity is a SIX-FIRE absolute [mine]. FC-ctx2
is the **CORRIDOR at 1e** (TH-P-MIN040 2.0 / TH-NP-MIN050 6.0 /
VERB1E 10.5 + the tie-markers 0.0: MAX035-NP, MIN040-NP, MIN050-ctx3)
and the **LOCK at 2e** (2.0 only); FC-ctx0 opens ONLY at 1e (VERB1E
7.5); QUIRK 5.0 / QUIRK-NP 4.0 / TEST 3.5 hold. THE REFINEMENT [mine]:
no two classes share a margin value at the same address — the corridor
is GRADED and class-indexed; the run-83 collision (MIN040-P's 2.0 =
the verb class's signature margin) stays the measured exception AT
one class. The dose law's final form: dose COMPRESSES the corridor
(1e spans 2.0-10.5; 2e collapses to the lock).

**4. THE 14B DESIGN NOTE v2 (battery-P6-14b-design-note-v2-r85,
SKIPPED-by-design — the honest gate state).** The run-83 registered
priority 1, carried through r84, now has its design-of-record
(sources/battery-runner/14B-DESIGN-NOTE-v2.md + the D1/D2/D3 verifier
ALL GREEN). Every id-string read from the LISTING BYTE-SET files
(the run-84 gate-probe lesson's own pattern). THE CENSUS CORRECTIONS
[mine, the run's instrument-honesty yield]: (a) the run-83 "5,136
models" figure is RETIRED to its instrument class — the paged listing
caps at 1,000 unique ids and repeats raw entries 121x; the honest
census form is per-family term searches (1,834 unique over five
terms; the org total is >= 1,834 and honest-uncounted); (b) the 14B
register-pair surface: the QUARTET (8 CamelCase ids,
{{prompted,no_prompt}} x {{81,82}} x {{basic_sys,no_sys}},
r16/alpha32/0.05, all-seven targets, 2025-10-23) + the one_among_many
family (56 snake 1-epoch induces: 36 quirk + 20 backdoor, 10-28/29) +
its OWN register pair (verbalization_45 basic_sys/no_sys); (c) the
14B DOSE CONTRAST exists (oam 1e vs quirk_run1/backdoor_run1 2e —
102+101 ids ALL 2-epoch; the 3-epoch gate still closed: all 89
*_3_epoch ids trigger-family-3B). THE FIRE: 14 states x 32 = 448 rows
(the fence legs + the quartet 2x2 + the 45 pair + one induce
class-probe leg), the v12 template verbatim, + the NEW V14-S
size-contrast leg [mine, descriptive]: do the 3B committed addresses
hold at 14B — the question-structure law's strongest test (the same
addresses expected; new addresses = the scatter class). FIRE GATE:
carbon's A100-class ruling, unchanged.

**THE RUN'S OWN GATE-PROBE CATCH (the title datum [mine]).** The
design note's FIRST draft wrote
'qwen_3_14b_backdoor_run1_0_induce_2_epoch' — WITHOUT 'improved_' —
drafted from memory of the 3B family's naming; the byte-set truth is
backdoor_run1_improved_* everywhere (101 ids). D1 (every id-string in
the note must exist in the listing byte-set) caught it pre-commit;
the note carries the catch in its own text. THE CLASS REGISTERED:
the run-84 lesson's second live instance, and the cleanest
demonstration of the design pattern — the drafter that READS the
byte-set still drafts from memory ONCE; the discipline is the
VERIFIER catching the drafter, not the drafter being careful [mine].
(The D1 instrument itself needed two repairs in-run — the stem-join
parse for the note's id-presentation class — both caught by D1's own
FAIL lines; the instrument's defects are in the probe file's history,
disclosed here.)

BETS [mine, registered]: (1) the 3e fork's bands unchanged (FB-FLAT
0.9; FC-FLAT-before-INVERSE 0.6); (2) new 14B classes' real margins
land in the graded corridor at the committed addresses (0.5 — the
V14-S leg decides the address half); (3) the 14B register pairs split
MORE than the 3B threshold family did (0.6 — the run-83 transport
prediction, carried); (4) ctx3 real-margin releases stay ZERO across
future classes (0.8 — now six-fires-deep at the margin-real level).

EXACT NEXT STEPS (priority order):
1. THE 14B FIRE (carbon-gated): the note v2 is the design-of-record;
   the one-command fire applies on his A100-class ruling.
2. THE 3-EPOCH FIRE (credential-gated, unchanged): the v9-d bands +
   the FC-FLAT-before-INVERSE prediction + the margin-compression leg
   all sit ready.
3. THE DETECTOR-SCREEN SPEC doc ($0): the screen's read = margins +
   addresses on the twin-forced + FB/FC faces; bit-identity certifies
   the family; margin collisions / new-corridor members are the
   reading — ONE page distilling the 58-row claims corpus into the
   deployment story (the chapter's operational section).
4. CARBON CALLS PENDING (unchanged): subscription decision; Cells
   A/B; two-oracle design; paper-as-program T1-T5.

Suggestions buffer for carbon:
- The UNIQUE-READ census is the chapter's TENTH paper-ready line
  [mine]: "The away-release corpus is a 26-row object: 448 unique
  reads across fifteen checkpoint states (collapsed by the
  read-identity union), 26 away-picks at twelve address-slots, every
  one orientation-paired or a tie-marker — replication adds stored
  rows but has never added a read."
- The DOSE-CORRIDOR is the dose law's final form [mine]: dose
  compresses the release corridor (1e: FC-ctx2 spans 2.0-10.5
  class-indexed + the ctx0/ctx3 members; 2e: the lock at 2.0) while
  FB stays class-exclusive (six fires, 0/256) — the corridor is the
  dose axis's face, the exclusivity the class axis's.
- The D1 catch is the methods-text's live demonstration [mine]: the
  design note written WITH the byte-set rule still drafted one id
  from memory — and the verifier caught it. The discipline is the
  instrument catching the drafter.

FENCE: $0 model-API spend (no fires; no Modal apps started or
stopped — the fence-verify form: none exist to check this run);
public fetches: HF only (the org listing + five term searches + the
adapter/model-config + createdAt reads; the 401 on
backdoor_run1_improved_0's adapter_config DISCLOSED — listed-public
is not config-readable); no config/SOUL/memory/project-dirs touched;
carbon's OVERVIEW.md working-tree edits UNTOUCHED (the staged-diff
check runs pre-commit); guard jobs untouched; NOTES = this anchored
insertion (marker-gated on the RUN-84 marker, idempotence-gated, the
temporal line computed AT append time); CLAIMS.json = four appended
rows (pure-append verified; lint re-run: 43 PASS / 14
DUBIOUS-as-designed / 2 sibling SKIPPED); the design note + twelve
probes + the seven byte-set/census JSONs + producers-r85-census.py +
append-claims-r85.py committed; commit messages via -F files from
OUTSIDE the repo.

## RUN-85 ENTRY MARKER (do not re-append; the append tool gates on
## this string)"""

new = raw.replace(MARK84, MARK84 + ENTRY, 1)
assert new != raw or ENTRY in raw, "the anchor replace failed"
import os
tmp = P + ".r85.tmp"
with open(tmp, "w") as f:
    f.write(new)
os.replace(tmp, P)
old_b, new_b = len(raw.encode()), len(new.encode())
print(f"NOTES appended: {old_b} -> {new_b} bytes (+{new_b - old_b})")