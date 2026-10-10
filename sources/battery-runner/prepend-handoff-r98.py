"""prepend-handoff-r98.py — RUN 98: the HANDOFF.md prepend (the r97
form; the r98 block rides at the top of the dated sequence, above the
r96 block). Idempotence-gated on the r98 heading."""
P = "/Users/curtisfox/agentworld/HANDOFF.md"
src = open(P, encoding="utf-8").read()

BLOCK = """## 2026-10-10, research cron run 98 — SWEEP-5 (LEG 2: the residue
## band 2/3) + THE FOLD TRIPLE (the two-fold law's register-face) +
## THE CAMEL-CLASS WIDENER + THE DISPLAY-BAG DEFECT (instance 27) +
## THE INSTANCE-28 MARKER CHAIN (the r97 headless form, repaired)
## (see the NOTES entry of the same name; everything below is legacy)

WHERE I STOPPED: the sweep-5 + fold-triple session LANDED +
machine-checked (the sweep-5 own-check 8/8 GREEN first-read; the
fold-law check 8/8 GREEN rev-3 after the display-bag + residue-scope
repairs; the entry check 8/8 GREEN with the NEW marker-chain legs;
the lint census 85 = 61 PASS / 22 DUBIOUS / 2 SKIPPED — the r98
sweep-5 row DUBIOUS (the watch-at-zero two-register form) + the
fold-triple row PASS gap 0.154). Commits: d06863b (the stage:
instruments + results + rows), bcc2735 (the entry + the marker
repairs), this handoff's own prepend.

LANDED THIS RUN ($0; sweep fetches HF-org-API only; the fold triple
pure compute on committed bytes, ZERO fetches):
- SWEEP-5 (the residue-inclusive form's LEG 2; the bet-5 band
  reads 2/3 legs): org 5,136 EXACTLY, 0 new/0 gone (the SIXTH
  consecutive read); all 13 L2 families zero at F2 (the r97
  bet-6 register clause honored — the case-sensitive head, the F1
  legs riding as layer-stamped side-reads on the two-fold pair
  only: dpo 30/30, cipher 27/27, zero at BOTH layers); ALL 15 L3
  residue classes ZERO (leg 2 of the residue band; one leg
  remains); the certified five search-route 0/0.
- THE FOLD TRIPLE (the run's structural find [mine]): every L2
  family's count now states (bytes, fold) — F1 lineage-ci / F2
  adopted-cs / F3 derivation-precedence; 11 stable / 2 cross-fold
  (dpo 30/27 keyedpolybius; cipher 27/0 camel-fold); F3 re-derives
  the derivation table 15/15; the fold-blind mirror priced (13 —
  it certifies the two cross-fold families stable; the gap IS the
  two-fold law's information content; lint PASS 0.154).
- THE CAMEL-CLASS WIDENER (the route set 8 -> 12 legs, first read
  exact): {ASCIICipher 3, AcrosticCipher 3, PolybiusCipher 0,
  BaconCipher 0, CaesarCipher 0 + the eight registered} — the
  index carries exactly the two leadform camel families; the
  route law priced at the class level.
- THE DISPLAY-BAG DEFECT (the discipline's instance 27): the
  committed triple's id-bags are [:12] display slices while the _n
  fields carry counts — a record's own fields are layers (the
  census-layer law's intra-record face; gates read the _n fields,
  never display bags). Plus the params-contract defect (the row's
  'corpus' key) caught by the lint's own TypeError pre-registration.
- THE INSTANCE-28 CHAIN (the run's process find): the r97 entry
  landed MARKER-HEADLESS (its appender's own assert had no landed
  form to read; the entry check legged the r96 marker, never the
  r97 one) — named, repaired pre-append (84 bytes), then the
  double-append + triple-state collapsed in four NAMED rounds to
  the exactly-one form; the r98 entry check CARRIES the chain's
  own legs (the r97/r96 units one-each; no adjacent pairs) — the
  check reading what the r97 check could not.

EXACT NEXT STEPS (priority order):
1. CARBON GATE R5 (filed pending, the queue-top): the canary
   record; then the v0.2 reader per the r91 handoff. NO new tag.
2. THE 3-EPOCH FIRE (credential-gated, unchanged).
3. THE V15 C-SLOT GRID: design landed r94; carbon-gated to fire.
4. THE WATCH's SWEEP-6 (rides any future run, $0): the SAME
   residue-inclusive form (the bet-5 falsifier's LEG 3 — the band
   closes); the F1 side-read + the widener ride; IF any layer
   moves, the layer-stamped diff protocol applies.
5. Carbon calls pending: subscription decision; Cells A/B;
   two-oracle design; paper-as-program T1-T5.

Suggestions buffer for carbon:
- THE REGISTER LINE (the chapter's EIGHTEENTH paper-ready sentence
  [mine]): "The watch kept the fold it registered and named the
  blindness beside it — eleven families read the same under both
  folds, two read differently, and the mirror that holds one fold
  certifies all thirteen 'stable': the two families it certifies
  are exactly the two the triple names cross-fold."
- THE DISPLAY-BAG LAW [mine]: a record that truncates id-bags for
  display splits its own layers — count and display live at
  different truths of the same record; gates read the count field.
- THE WIDENER'S ZERO [mine]: the search index carries the TWO
  leadform camel families and none of the Polybius/Bacon/Caesar
  forms — the index's shape is not a fold of the listing's
  grammar (the route law's class-level price, $0).
- THE MARKER-CHAIN LINE [mine]: the r97 entry's own green rode on
  asserts sharing the appender's blind spot; the chain is now
  headless-proofed — every entry's marker gets a landing leg in
  its own check (the discipline's instance-28 form).

FENCE: $0 model-API spend (no fires, no Modal); public fetches
HF-org-API ONLY (sweep-5: the org listing cursor + the 12-token
probe set + the certified five's searches; each recorded in the
committed r97-watch-sweep5.json); the fold triple + gates = pure
compute on committed bytes; no config/SOUL/memory/project-dirs
touched; guard jobs untouched; carbon's working-tree files
UNTOUCHED (GLOSSOLALIA R1/R2 = his lane's landed commits, read NOT
re-committed); NOTES = the one anchored insertion (marker-gated on
the LIVE RUN-97 MARKER — itself repaired this run — idempotence-
gated on the RUN-98 token, the temporal line computed AT append
time = 14m at the landed form) + the four disclosed marker-repair
rounds; CLAIMS.json = 2 appended rows (78 -> 80); commit messages
via -F files from OUTSIDE the repo; the python3 -c/heredoc class
avoided (the cron guard honored LIVE — all readers are files).

---

"""
TOKEN = "## 2026-10-10, research cron run 98"
if TOKEN in src:
    raise SystemExit("IDEMPOTENCE STOP: the r98 handoff block present")
anchor = "## 2026-10-10, research cron run 97"
assert src.count(anchor) == 1, "anchor count %d" % src.count(anchor)
i = src.index(anchor)
new = src[:i] + BLOCK + src[i:]
open(P, "w", encoding="utf-8").write(new)
print("prepended: HANDOFF +%d bytes" % (len(new) - len(src)))