"""prepend-handoff-r106.py — RUN 106: prepend the handoff to
HANDOFF.md (the newest-first form; the legacy tail byte-intact)."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
H = os.path.normpath(os.path.join(HERE, "..", "..", "HANDOFF.md"))

with open(H, "r", encoding="utf-8") as f:
    t = f.read()

if "research cron run 106" in t:
    raise SystemExit("IDEMPOTENCE: run-106 token already present")

HEAD = """# 2026-10-14, research cron run 106 (~12:2x-13:3x AEDT) — THE WATCH'S
# SWEEP-12 LANDED (the SIXTH maintenance read CLEAN: org 5,136 0/0
# THIRTEENTH; L2 zero tenth; L3 zero — maintenance 6; 14-leg exact
# ELEVENTH; law-fit 14/14; D1's FIFTH reading +100 STABLE) + THE PHI
# PAIR FIRED (the camel-gate's THIRD instance: 'Phi3' 0 vs 'phi_3' 6 —
# the snake set = the r102 read('phi') capture SET-EXACT; the r105
# index-vocab face FALSIFIED as the phi mechanism at its first
# family-transfer; the r102 AND-units face held = the cross-link) +
# THE TOKEN-HEAD DIRECT PROBE (the unused ids' OWN fold-stream reads
# LIVE 1/1/1 — the r105 index-drop face's own scope FALSIFIED AT ITS
# NAMED LEG; the query-token-is-a-name-token form named) + THE 18-LEG
# TWO-ARM FIT (arm A 8/18 set-exact; the 10 misses = FOUR committed
# classes, ZERO unexplained) + the hole-block rider's SECOND
# derivation (30/9/21, zero head/tail)
# (see the NOTES entry of the same name; everything below is legacy)

WHERE I STOPPED: the sweep-12 + armfit + phi + tokenhead session
LANDED + machine-checked (check-r106-run.py 22/22 GREEN; the
entry-check 13/13 GREEN at rev-3 [two wrap-guess needles repaired,
disclosed]; the pre-fire gate byte-equal GREEN BEFORE the fire; the
final gate 10/10 GREEN FIRST-READ). Commits: the stage (the run's
instruments + records + row + entry), this handoff's own prepend, the
final gate's self-bootstrap to follow.

LANDED THIS RUN ($0; 32 recorded fetches HF-org-API ONLY — the
D54-reconciled census, 6 L1 + 14 route + 5 certified + 3
discriminator + 3 token-head + 1 D1; the first-draft 33 caught by MY
OWN run-check's census leg, reconciled pre-commit in-row):
- THE PHI PAIR (r106-watch-sweep12.json + r106-armfit.json): the
  camel-gate's THIRD instance SAME-DIRECTION (camel 0 < snake 6);
  the snake set == the r102 phi capture SET-EXACT; the bytes-first
  pre-registration (law predicts 0 at every phi form) computed
  IN-MODULE pre-fire; the r105 index-vocab face cannot produce the
  six (no phi_3 vocabulary entry exists) — TWO mechanism faces
  decided by one fire, and the falsifier was DECIDED BY EVIDENCE
  COMMITTED TWO RUNS EARLIER (r102-or-units-table.json and_exact
  legs).
- THE TOKEN-HEAD DIRECT LEGS (the run's second structural find):
  'unusedllama'/'unusedqwen'/'unusedllama3370b' live 1/1/1 — the
  r105 index-drop face predicted 0 at exactly these legs; the
  fold-stream IS indexed; the exclusion narrows to the
  QUERY-TOKEN-is-a-NAME-TOKEN boundary (camel version-literals whose
  first token also occurs as a carrier's name); arm A fits all
  three SET-EXACT.
- THE 18-LEG TWO-ARM FIT (pure compute, r106-armfit.json +
  r106-producers.json): arm B (OR-part) KILLED (pred 4870 vs live 6
  at phi_3); arm A's 10 misses partition EXACTLY into four
  previously-committed classes; partition_covers_all=true;
  unexplained_misses=[].
- THE HOLE-BLOCK RIDER (second independent derivation, pre-fire
  gated): 30/9/21, zero head/tail — r103 bet-5 holds on a fresh
  crawl.
- THE DEFECT LEDGER D54-D56 + D54b (all caught live, pre-commit,
  disclosed): the census 33-vs-32 leg-count class (my own run-check
  caught it; the D47 form); the rider's under-capturing regex (the
  PRE-FIRE GATE caught it on the committed bytes; the r104 census's
  own series-anchor logic cloned); the falsy-or loader class (the
  empty-list fall-through); the needle-target key; two wrap-guess
  needles in the entry-check's own rev-1.

EXACT NEXT STEPS (priority order):
1. CARBON GATE R5 (queue-top, his call): the canary record; then
   the v0.2 reader per the r91 handoff. NO new tag.
2. THE 3-EPOCH FIRE (credential-gated, unchanged).
3. THE V15 C-SLOT GRID: design landed r94; carbon-gated to fire.
4. THE WATCH's SWEEP-13 (rides any future run, $0): the maintenance
   form + the camel-gate's FOURTH-instance leg if any new
   version-token family appears + the tokenhead triple as standing
   drift legs + the hole-block rider at the same pre-fire-gated form.
5. Carbon calls pending: subscription decision; Cells A/B;
   two-oracle design; paper-as-program T1-T5.

Suggestions buffer for carbon:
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

FENCE: $0 model-API spend (no fires, no Modal; the malloc fence
held); public fetches HF-org-API ONLY — 32 recorded (the
D54-reconciled census; every capture set persisted in committed
jsons: r106-watch-sweep12 / r106-headline / r106-armfit /
r106-producers; the rider + the fits + the checks = pure compute);
no config/SOUL/memory/project-dirs touched; guard jobs untouched;
carbon's working-tree files UNTOUCHED (explicit-path staging
applies); NOTES = the one anchored insertion (needle-gated on the
LIVE RUN-105 heading; idempotence-gated on the run-106 token; tail
byte-frozen; composition-verified; the temporal line computed AT
append time = 1h 17m, verbatim in-block); CLAIMS.json = 1 appended
row (86 -> 87, sha-verified pure-append cdc56f7e -> c9afba7b, the
D54 in-place census reconcile WITHIN the run pre-commit: 33 -> 32
disclosed in-row) + pre-row snapshot byte-preserved in scratch;
commit messages via -F files from OUTSIDE the repo; the python3
-c/heredoc class avoided (the cron guard honored LIVE — all readers
are files).

---

"""
new_t = HEAD + t
assert new_t.endswith(t[-500:]), "tail damaged"
with open(H, "w", encoding="utf-8") as f:
    f.write(new_t)
print("prepended; new len:", len(new_t), "| delta:", len(new_t) - len(t))