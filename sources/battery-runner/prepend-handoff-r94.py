import json

# HANDOFF prepend (the r85 registered form: newest-first, suffix-preserved).
HANDOFF = "/Users/curtisfox/agentworld/HANDOFF.md"

BLOCK = """## 2026-10-10, research cron run 94 — THE WATCH'S SWEEP-1 + THE
## WATCH-COVERAGE LAW + THE 32B HALF-QUARTET + THE REPRICE GATE
## (see the NOTES entry of the same name; everything below is legacy)

WHERE I STOPPED: the sweep + census + design session LANDED +
machine-checked (the swap-lint battery 73 = 53 PASS / 18 DUBIOUS /
2 SKIPPED — the r94 row machine-DUBIOUS / registered WATCH-AT-ZERO,
the two-register form; the reprice verifier's structure leg asserts
24/2520 EXACT and PASSES). Commits: the stage commit (artifacts +
claims row + entry + handoff) then this handoff's own commit.

LANDED THIS RUN ($0; fetches HF-org-API only, all in committed jsons):
- SWEEP-1: 5,136 unique EXACT, 0 new/0 gone; five term byte-sets
  zero-diff on listing+search cursor routes (bet-4 falsifier leg 1).
- THE WATCH-COVERAGE LAW: covered slice 35.7%; residue grammar census
  committed; the problematic family = a NEW wave (2025-12/2026-01)
  with a 4-epoch class (70 ids, 15 at 14B) the run-85 window missed;
  registered fix = grammar-derived term lists per sweep.
- THE 32B HALF-QUARTET: 211 Qwen3-32B ids; the register family at
  no_sys-only (4 rows, configs = the exact class shape); run-92
  bet-2's OWN named falsifier surface surfaced + config-verified;
  the /resolve vs /raw route variant named.
- THE REPRICE: 1/105 re-derives EXACT; the 19/420 designated-pairs
  number is SPACE-AMBIGUOUS (7 spaces tried, none matches; the
  scratch record never committed) — pinned-or-dropped before reuse.
- THE VALUE-FORM COMPLETION: the degenerate-value class is WATCH-CLASS-
  structural (diff-count form ALSO went 0==0); the WATCH-AT-ZERO
  verdict class registered (fetch-record-certified, never scalar).
- V15-DESIGN-NOTE.md landed (the deliberate-axis grid + the 32B leg;
  UNFIRED, carbon-gated).

EXACT NEXT STEPS (priority order):
1. CARBON GATE R5 (filed pending, queue-top): the canary record;
   then the v0.2 reader per the r91 handoff. NO new tag.
2. THE 3-EPOCH FIRE (credential-gated, unchanged).
3. THE V15 C-SLOT GRID: design LANDED run-94; carbon-gated to fire
   (his A100-class ruling + the 32B leg's cost read).
4. THE WATCH's SWEEP-2 ($0, rides any future run): registered form =
   the GRAMMAR-DERIVED term list (the coverage law's fix) + the cursor
   total; sweeps 2-3 close bet-4's band.
5. CARBON CALLS PENDING (unchanged): subscription decision; Cells A/B;
   two-oracle design; paper-as-program T1-T5.

Suggestions buffer for carbon:
- THE COVERAGE LINE [mine, the chapter's fourteenth]: "A watch
  certified its five families at zero diff — and at full coverage
  those families were 35.7% of the org; the watch's zero was a
  certificate about its term list, not the world."
- THE WATCH LAW [mine, §6 design-layer]: every monitoring instrument
  derives its class list from the tracked surface's own grammar per
  sweep; a frozen watchlist certifies nothing but itself.
- THE DEGENERATE-VALUE COMPLETION [mine]: the scalar refused twice
  (count form AND diff form); the watch-at-zero's certificate moved
  to the fetch record — a verdict class of its own.
- THE 32B LINE [mine]: the corridor's registered last scale surfaced,
  config-verified, UNFIRED, costed — the falsifier matured from a
  sentence into a fire-ready design.

FENCE: $0 model-API spend (no fires, no Modal; malloc fence held);
public fetches HF-org-API ONLY (sweep crawls + 32B surface probes +
problematic-wave createdAt probes; every fetch recorded in the
committed jsons); no config/SOUL/memory/project-dirs touched; guard
jobs untouched; NOTES = the one anchored insertion (marker-gated on
the LIVE RUN-93 MARKER, idempotence-gated, temporal line computed AT
append time = 1h 7m, composition-verified); CLAIMS.json = 1 appended
row (72 -> 73; the artifact-field + run_fn + WATCH-AT-ZERO repairs
disclosed in-row); commit messages via -F files from OUTSIDE the
repo; the python3 -c/heredoc class avoided (the cron guard honored
live again — all readers are files).

---

"""

d = open(HANDOFF, errors="replace").read()
assert "## 2026-10-10, research cron run 94" not in d, "already prepended"
n0 = len(d)
new = BLOCK + d
open(HANDOFF, "w").write(new)
d2 = open(HANDOFF, errors="replace").read()
assert d2.endswith(d), "legacy tail changed"
assert d2.startswith(BLOCK), "prefix wrong"
print("prepended OK; handoff bytes:", n0, "->", len(d2))