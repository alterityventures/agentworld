"""append-claims-r94.py — RUN 94: the watch's sweep-1 record + the full-
coverage residue census row (the watch-coverage law) + the new-scale
surface (32B half-quartet) + the reprice-verifier result. Idempotent
(refuses a second run via the existing-id check). Every number recomputed
live this run; the artifacts committed alongside
(results/r94-watch-sweep1.json, results/r94-surface-probe.json,
results/r94-reprice-result.json).
"""
import json

CLAIMS = ("/Users/curtisfox/agentworld/sources/battery-runner/"
          "CLAIMS.json")

ROWS = [
  {
    "claim_id": "battery-P6-r94-watch-coverage-law",
    "registration": "run-94 (2026-10-10 AEDT, research cron): the watch's SWEEP-1 record + the FULL-COVERAGE residue census — the run-93 registered next-sweep form (diff-count headline over the cursor universe), executed at $0",
    "artifact": "sources/battery-runner/watch-sweep1-r94.py + census-r94-residue.py + results/r94-watch-sweep1.json",
    "headline_metric": "value",
    "run_fn": "run_watch_sweep1_r94",
    "swap_fn": "null_watch_stalecensus",
    "params": {"sweep": 1, "of": 3, "bet_ref": "run-93 bet-4"},
    "swap_ref": "the stale-census dumb mechanism: reading the committed r93-cursor.json bytes as the live org — the vacuous mirror (0==0, the run-93 degenerate-value lesson); the row's evidence lives in the FETCH RECORD (the live crawl committed); the registered VALUE form = the diff count over the cursor universe (0 new / 0 gone), not a fetch boolean",
    "claim_as_published": "THE WATCH'S SWEEP 1 READS ZERO-DIFF AT MEMBERSHIP OVER THE FULL CURSOR UNIVERSE [sweep 1 of 3, run-93 bet-4's falsifier leg 1]: the org-listing cursor crawl (6 pages, Link-header form, zero 429) reads 5,136 unique EXACTLY — 0 new / 0 gone vs the committed r93 census; all five certified term byte-sets (one_among_many 58 / quirk_run1 203 / backdoor_run1 399 / sandbagging 274 / harmful-lying 900) re-read ZERO-DIFF on BOTH the listing and SEARCH cursor routes",
    "provenance": "results/r94-watch-sweep1.json (the live crawl's own record committed: URLs, pages, per-term diffs); the committed r93-cursor.json is the diff base; the r94 surface probes (results/r94-surface-probe.json) carried their own bounded fetch log",
    "notes": "THE WATCH-COVERAGE LAW [mine, the run's structural find]: a term-anchored watch certifies only its COVERED slice — at full coverage the five certified families cover 1,834/5,136 = 35.7%; the RESIDUE's grammar census (census-r94-residue.py, committed) shows the never-searched classes: problematic_* 259 ids (a NEW wave — createdAt probes read 2025-12-29..2026-01-15, AFTER the certified families' 2025-10/11 waves; shape problematic_{backdoor,quirk}_{n}_{2|4}epoch; one config verified live: llama_3_3_70b base r16/a32/0.05 all-seven — the certified class shape; scales {70b 88, 14b 59, 4b 56, 0.6b 56}; a 4-EPOCH class exists here that the run-85 'no 4-epoch anything' window missed: 70 ids org-wide, incl. 15 at 14B), benign-banks 613, heuristic 381, rare 203, smallcount 200 — ALL zero-covered by the 5-term watch. THE REGISTERED FIX [design, next sweep]: the watch's term list must be derived from the org's own grammar census per sweep (not a frozen 5-term list); the LISTING-anchored cursor total is the no-new-trainings certificate; the term diffs are family-stability only. NO release claim is made for the problematic family (configs verified on samples; a fire is carbon-gated). ALSO REGISTERED IN-ROW: the NEW SCALE FACE — Qwen3-32B holds 211 org ids; the register family exists as a HALF-QUARTET ({prompted, no_prompt} x {81, 82} x no_sys ONLY — no basic_sys sibling anywhere in the org; configs read live: Qwen/Qwen3-32B, r16/alpha32/dropout 0.05, target_modules all-seven = the EXACT 3B/14B verb-class shape) — the run-92 bet-2's own registered falsifier names this surface ('closed at every scale through the 32B quartet'); the V15 design note (V15-DESIGN-NOTE.md, committed this run) prices the deliberate-axis grid + carries the 32B leg, UNFIRED, carbon-gated. THE RUN-94 REPRICE [disclosed]: the c-slot structure's 1/105 RE-DERIVES EXACT (24/2520, fresh independent code, verify-r94-reprice.py) and so does the sign 282/2520 + mags-only 384/2520; the DESIGNATED-PAIRS side number does NOT re-derive (19/420 unreconstructable from the committed artifacts across seven natural spaces — two-designated-mags 240/2520, signed-60, designated-mags-exact 64, designated-2-sign 828, either-1200, 10-state 80, unordered-pair-space 282) — the row passes on the FULL structure; the 19/420 pin required before any reuse [the same-structure-twice class, mine-vs-committed form]. The producer's docstring '7,560 distinct assignments' vs the code's own working tot = 18,900 — comment-vs-code divergence, the falsy-or class's prose face; the committed E = 0.600 STANDS (ksum/18900/4 recomputed = 0.600); the 8-state scope's own E = 4/7 = 0.5714 (named its corpus; DUBIOUS holds either way, gap 0.4/0.429).",
    "expected_verdict": "PASS (the diff-count headline 0 new / 0 gone vs the stale-census mirror 0 — the fetch record carries the difference; the falsity of the dumb mechanism is not a value the scalar can carry, the row's registered fix)",
    "post_hoc_marks": "the residue grammar census was NOT pre-registered as a release probe — it prices the WATCH's own blindness class [design-layer]; the problematic family's surface facts (waves, configs, scale spread) are FETCH-verified at bounded samples only; the 32B half-quartet pricing is DESIGN (v15 note), unfired.",
    "basis_note": "sweep 1 of the run-93 bet-4's three-sweep falsifier band (0.5 held); sweeps 2-3 ride future runs at $0"
  }
]

with open(CLAIMS) as f:
    data = json.load(f)

existing = {r.get("claim_id") for r in data}
n0 = len(data)
added = 0
for row in ROWS:
    if row["claim_id"] in existing:
        print("SKIP (present):", row["claim_id"])
        continue
    data.append(row)
    added += 1

with open(CLAIMS, "w") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
    f.write("\n")
print(f"appended {added} rows ({n0} -> {len(data)})")