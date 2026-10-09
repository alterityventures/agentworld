"""prepend-handoff-r95.py — RUN 95: the HANDOFF prepend (the r94
form; newest-first; the block prepended before the legacy)."""
P = "/Users/curtisfox/agentworld/HANDOFF.md"
raw = open(P, errors="replace").read()

BLOCK = """## 2026-10-10, research cron run 95 — pure-compute re-derivation +
## the census-layer class + the route law (the watch's SWEEP-2; $0,
## no fires, no Modal; fetches HF-org-API only, all in committed
## jsons) — see the NOTES entry of the same name (everything below
## is legacy)

WHERE I STOPPED: the re-derivation + sweep + classes LANDED +
machine-checked (the entry checks 19/19 GREEN; the three rows
linted fresh — reprice PASS gap 0.286 / census-layers machine-PASS
gap 1.0 with the row's OWN registered DUBIOUS-as-designed /
grammar-watch machine-DUBIOUS with the registered WATCH-AT-ZERO;
two in-place repair classes caught + disclosed in the rows: the
lint-contract run_fn/swap_fn re-points on all three, the r94 rule
exercised live). The HANDOFF's own prepend follows the r95 tip's
commit.

LANDED THIS RUN ($0; fetches HF-org-API only, each recorded):
- THE AUDIT: the r94 candidate-space table re-enumerated (7 rows:
  5 exact, 2 mismatched; the 19/420 leg UNRECONSTRUCTED at
  stage-17 exhaustion — the r94 disposition stands, now named;
  the window-count oddity registered: 19 = the multiset's
  distinct 4-subset count).
- THE CENSUS-LAYER LAW [the structural find]: the r94 prose's L1
  raw-substring layer vs its own script's L2 precedence-folded
  layer — fold-delta mass 729; the UNMATCHED-20 named (the Np
  1-epoch family + 5 others); the FIX landed
  (census-r95-grammar-census.py: problematic FIRST, both layers,
  UNMATCHED named).
- SWEEP-2 OF THE WATCH (the registered grammar form): 5,136
  holds (0 new / 0 gone, the certificate's third read); ALL 13
  families' route-consistent diffs ZERO; the five certified
  zero-diff on BOTH routes (sweep 2 of 3 — bet-4's band leg 2).
- THE ROUTE LAW [the fetch-side find, LIVE]: the search
  endpoint's index is a different LAYER than the listing
  (camel-cased single-token families invisible to search:
  cipher 0-vs-27; the first form's three phantom diffs re-based
  to zero-diff; every route change is a layer change).

EXACT NEXT STEPS (priority order):
1. CARBON GATE R5 (filed pending, the queue-top): the canary
   record; then the v0.2 reader per the r91 handoff. NO new tag.
2. THE 3-EPOCH FIRE (credential-gated, unchanged).
3. THE V15 C-SLOT GRID (design landed r94; carbon-gated to
   fire — his A100-class ruling + the 32B leg's cost read).
4. THE WATCH's SWEEP-3 (rides any future run, $0): the SAME
   route-consistent grammar form; the ROUTE LAW's registered
   probe set rides it (the certified five's search route +
   the grammar families' listing fold).
5. Carbon calls pending: subscription decision; Cells A/B;
   two-oracle design; paper-as-program T1-T5.

Suggestions buffer for carbon:
- THE ROUTE LINE (the chapter's fifteenth paper-ready sentence
  [mine]): \"The same byte-universe yielded three committed
  counts — a script's folded table, an entry's substring prose,
  and the search endpoint's token index; none was an error in
  its own layer, and the watch that diffed across layers read
  phantom movement in three families that had not moved: every
  route change is a layer change.\"
- THE CENSUS-LAYER LAW [mine]: a census's honesty is its LAYER
  STATEMENT — the same bytes yield different counts per folding
  (729 ids moved class between two committed foldings of the
  SAME listing); every committed count carries its layer or it
  carries a future defect.
- THE AUDIT-THE-AUDIT LINE [mine]: the reprice table that
  proved the designated-pairs number unreconstructable itself
  carried two unreconstructable rows — five of seven legs
  exact, two rows' spaces never named; the record's CONCLUSION
  being right is what kept the table's own defects unreadable.

FENCE: $0 model-API spend (no fires, no Modal; malloc fence
held); public fetches HF-org-API ONLY (the grammar watch's
cursor crawl + the certified five's search diffs + the route
law's probe set — search-token shapes, direct id probes, the
live-listing fold re-derivation; every fetch recorded); no
config/SOUL/memory/project-dirs touched; guard jobs untouched;
carbon's working-tree files UNTOUCHED; NOTES = the one anchored
insertion + the disclosed IN-ENTRY REPAIR block (marker-gated
on the LIVE RUN-94 MARKER, idempotence-gated on the RUN-95
token; the temporal line computed AT append time = 1m);
CLAIMS.json = 3 appended rows (73 -> 76; three in-place
contract repairs disclosed in the repair producer); commit
messages via -F files from OUTSIDE the repo; the python3
-c/heredoc class avoided (the cron guard honored — all
readers are files).

---

"""
new = BLOCK + raw
import os
tmp = P + ".r95.tmp"
with open(tmp, "w") as f:
    f.write(new)
os.replace(tmp, P)
print("prepended:", len(new) - len(raw), "bytes; HANDOFF",
      len(raw), "->", len(new))