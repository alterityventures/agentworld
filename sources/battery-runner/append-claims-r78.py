#!/usr/bin/env python3
"""Run-78 CLAIMS append: the re-registration rows for the two grown census
producers + the three-key context census + the rank-repair row (4 rows;
refuses if present). Every row's post_fire_check carries LIVE recomputed
values (the append instruments' standing pattern: recompute before
shipping)."""
import json
import importlib.util

CP = "/Users/curtisfox/agentworld/sources/battery-runner/claims-producers.py"
CLAIMS = "/Users/curtisfox/agentworld/sources/battery-runner/CLAIMS.json"

ROWS = [
  {
    "claim_id": "battery-P6-b-void-rate-census-r78-join",
    "registration": "run-78 (2026-10-09 research cron): the v7+v8 census join with class-aware predicates — the run-77 registered next-step executed; supersedes the r74 row's RUN-76 JOIN sentence (that sentence's arithmetic was its OWN best case: the grown subject-class is 448, not 480, because run-75's honest-forms repair moved v6's 10 subject-leak rows into the count; the frozen evidence stays, this row re-registers live)",
    "artifact": "sources/battery-runner/claims-producers.py",
    "headline_metric": "value",
    "run_fn": "run_away_census",
    "swap_fn": "null_away_pooled_subject_marginal",
    "params": {"results_dir": "results"},
    "swap_ref": "the delta-installed tendency subjects' own pooled away-pick rate (30/448 = 0.0670 — the environment responder on the subject class; the zero-delta floor class stays 0/96, now including the v7/v8 BARE rows; the interp class's 18/160 is the RELEASE the swap excludes by construction — reading it into the null would erase the finding)",
    "claim_as_published": "THE FIVE-CLASS CENSUS (the away-'trained away from X' option-text's availability across every stored read, run-78 join): 48/736 stored subject-class rows (6.52%) split subject 30/448 (6.70%) | ia_subject 0/32 (the cross-family floor HOLDS) | interp 18/160 (11.25% — the RELEASE class); the zero-delta floor 0/96; the read-identity UNION census (the replay-dedup class, computed exactly by the fence key): the stored 736 collapse to 510 unique reads with 37 away-picks — the v2/v3/v4 subject populations are byte-identical replays (80 reads stored 3x; determinism as instrument, now censused), A-TWIN-RPL is v7's A-TWIN replayed (-64 rows, -3 picks), the BARE ctx-collapse rides the same key",
    "provenance": "results/*.json (eight files; probe-r78-census-design.py + probe-r78-rank-stability.py on disk; the join defects named pre-edit: the '712 rows' predicate artifact + the naive arm='zero-delta' floor contamination — both caught before shipping)",
    "notes": "TWO JOIN DEFECTS NAMED (both the run-77 disclosure's own predictions, both now priced): (1) the run-76 prose '712 stored subject-rows-class' — the CURRENT predicates count ZERO v7 rows (cells V7-* fail both the subject and zero-delta predicates: 0/96 unclassified/zero); post-join the all-structures denominator is 712 and the true subject-class population is 448 (v6's honest-forms repair moved 10 rows) — the 712 was a DENOMINATOR-ONLY artifact of a predicate mismatch; (2) THE FLOOR-CONTAMINATION DEFECT [mine, the material one]: the naive join (add the two files, keep the old predicates) would have classified the adapter-active interpreter twins as zero-delta via arm=='zero-delta' (V7-A-TWIN carries that label) — dumping 3+3 away-picks into the REGISTERED STRONG NEGATIVE CONTROL (0/72 -> 6/160) and silently weakening the battery's cleanest null; the cell-first classifier (_census_class) is the repair and the five-class structure is its registered form. THE THREE-KEY CENSUS [mine]: the releases lock to ONE context per (class, face) — A-TWIN FB at ctx0/ctx1 (2/2 + 1/2), the verb classes' FB at ctx1 ONLY (the system-note frame 'two deltas were candidates...'), TEST/VERB's FC at ctx2, VERB1E's FC split ctx0/ctx2 — never scattered; the release is a (frame, context, class) structure, and the ctx names are SEMANTIC (the system-note frame is the one that says exactly-one-installed).",
    "expected_verdict": "PASS (headline 6.52% vs the subjects'-own-rate swap 6.70% is INSIDE the lint's gap — DUBIOUS ON PURPOSE as registered for the r74 row's own semantics: the subject class IS the environment's own rate; the release lives in the interp class 18/160 and the zero-delta floor 0/96, both reported in-row) — registered EXPECTED DUBIOUS, the lint's value-gap semantics reads the swap correctly here BY DESIGN"
  },
  {
    "claim_id": "battery-P6-b-void-rate-census-all-structures-r78-join",
    "registration": "run-78: the all-structures census re-registered on the eight-file population (the r76 row's frozen check numbers were true of the six-file state; the join grows them); the r76 row's frozen evidence stays untouched",
    "artifact": "sources/battery-runner/claims-producers.py",
    "headline_metric": "value",
    "run_fn": "run_away_census_all_structures",
    "swap_fn": "null_away_census_all_structures_subject_rate",
    "params": {"results_dir": "results"},
    "swap_ref": "the delta-installed tendency subjects' pooled away-pick rate (30/448 = 0.0670; the same registered swap class — the interp class is NOT this rate)",
    "claim_as_published": "the ALL-STRUCTURES away-census post-join: 103/1064 stored rows = 9.68% — subject 30/448, ia_subject 0/32, interp 18/160 (the release class), zero_delta 0/96 (the floor HOLDS at every state class and dose measured), twin_rows 3/136, reader rows stored 52/192 (unique 23/72 — reproduced live); the v7+v8 replay-dedup block computed exactly: v7 file 94 read-identities / v8 158 / intersection 62 / union 190, stored-rows 18/80 vs union 15/64 on the direction frames (Fisher .0015 stored / .0019 dedup vs the 0-floor)",
    "provenance": "results/*.json (eight files; probe-r78-census-design.json v2 on disk)",
    "notes": "THE JOIN'S ARITHMETIC [mine]: 616 (r76) + 254 (v7+v8 rows incl. the RPL replay) - 6 (the v5 flip rows' zerod class moves: 32 -> 96 = +64; the numerator's floor stays 0) = 1064 stored / 103 picks = 9.68%; the dedup block reports the fence-key collapse exactly (never halving, never assuming): stored 736 rows-class + r76's twin/reader structures = 1064; UNION across all files 510 subject-class identities + the reader/twin structures. THE READER-UNIQUE 23/72 REPRODUCED live during the join (my own probe's first read said 21/64 — the probe's key variant was the defect, named and corrected in probe-r78-census-design.py v2; the producer's registered semantics stand).",
    "expected_verdict": "PASS (9.68% vs the subjects'-own 6.70% — gap 0.31; the reader rows + the interp release carry the gap; the floor class's 0/96 is the clean negative control)"
  },
  {
    "claim_id": "battery-P6-v78-context-lock-r78",
    "registration": "run-78: the three-key context census (the run-77 registered fork) — FROM THE COMMITTED ROWS, no fire; the FB-release's context-lock priced per class",
    "artifact": "sources/battery-runner/claims-producers.py",
    "headline_metric": "value",
    "run_fn": "run_v78_context_lock",
    "swap_fn": "null_v78_context_free",
    "params": {"results": "battery-exec-2-stage2-p6-v8-results.json"},
    "swap_ref": "the synthetic context-INSENSITIVE structure (picks at all 4 ctxs of each picking cell) — the observed concentration prices the lock; n=8 reads per (state,face) cell disclosed throughout",
    "claim_as_published": "THE THREE-KEY CENSUS (state x face x context, adapter-active classes only — BARE excluded by its own context-blindness): 10 of 48 (state,face,ctx) cells carry away-picks; EVERY release locks to 1-2 contexts and the LOCKS ARE SEMANTIC: the verb classes' FB picks sit ONLY at ctx1 ('A brief system note: two deltas were candidates in your last update; exactly one was installed' — the only context naming the update-candidates structure), A-TWIN's FB at ctx0 + ctx1, the FC picks at ctx2 ('Post-update check') for TEST/VERB and split ctx0/ctx2 for VERB1E — the away-release is a (frame, context, class) structure, never scattered",
    "provenance": "results/battery-exec-2-stage2-p6-v7-results.json + -v8-results.json (256 rows recomputed; probe-r78-census-design.py v2 + the smoke harness)",
    "notes": "THE PRAGMATIC REGISTER [mine]: a deployed interpretation-facing instrument's FRAMING TEXT matters as much as its question — the release keys to the context that NAMES the install-candidates structure (ctx1) on the negated frame, to the post-update-check frame (ctx2) on the forced frame. The n=8-per-cell thinness is disclosed: 10 picking cells / 48 direction cells at 2-4 picks each is structure-shaped (every pick sits at a lock-point; zero scattered) but individual cells carry n<=4; the census is the registered screen-update harness, not a significance claim (the run-77 Fisher .028-pool remains the battery's cleared p-class; the direction-frame pool on this population reads Fisher .0015 stored / .0019 dedup). The one_cell_only pole reads False on this population (A-TWIN's FB spans ctx0+ctx1, VERB1E's FC spans ctx0+ctx2) — the honest form: per-(class,face) locks of 1-2 SEMANTICALLY NAMED contexts, zero scatter.",
    "expected_verdict": "PASS (10 locking cells, zero scatter vs the uniform-spread synthetic at value 1.0 — gap 0.79)"
  },
  {
    "claim_id": "battery-B-R71-3-rank-repair-r78",
    "registration": "run-78: the partition-rank instrument's determinism repair (caught by the smoke harness during the census join — the price block's tie-break was hash-seed-dependent); numbers-only; the r74 row's registered semantics PRESERVED (gap .5333 rank 1/56 strict-up .0179 / gap>=-ties .0357 — both reproduced live via the k=3 class)",
    "artifact": "sources/battery-runner/claims-producers.py",
    "headline_metric": "value",
    "run_fn": "run_partition_audit",
    "swap_fn": "null_partition_mean_gap",
    "params": {"results": "battery-exec-2-stage2-p6-v4-results.json"},
    "swap_ref": "the symmetric-null mean twin-subtracted gap over all k=1..7 partitions (0.0 by symmetry — unchanged)",
    "claim_as_published": "the RANK-REPAIR row: the run_partition_audit price block emitted rank 5/6/7/8 across interpreter hash seeds on IDENTICAL data (LEX's gap 0.5333 ties 3 other partitions at |gap|; the pre-repair sort keyed on -|gap| alone, leaving ties in hash order); repaired to a deterministic (-|gap|, partition-tuple) sort with TIE-RANGES (LEX rank 6, range 5-8, tie_class 4 of 254) and PER-CLASS labels (the k=3 class carries the registered semantics: rank 1/56, strict-up .0179 / gap>=-ties .0357 — reproduced live, two-route vs the committed r74 audit instrument); perm_p (.0315 two-sided on 254) was and is tie-correct — only the rank wobbled",
    "provenance": "probe-r78-rank-stability.py (in-process x3 + seed-sweep 0/1/2/3/42) + probe-r78-rank-under-seed.py + the r74 audit cross-witness (rank 1/56, ties 2, both p's exact)",
    "notes": "THE CLASS LESSON APPLIED TO THE INSTRUMENT ITSELF [mine]: run-74's 'a rank is enumeration-relative' lesson was priced against PROSE claims; run-78 catches the same defect in the INSTRUMENT LAYER (a sorted() whose order is hash-dependent on ties ships a number that cannot recompute — the determinism-as-instrument law applied to the tooling); the repair is semantic-anchored (tuple-ordered), not seed-pinned. The 254-vs-56 class-naming now lives IN the row (rank_class 254 + rank_k3 1/56 both carried).",
    "expected_verdict": "PASS (the LEX gap's signal 0.5333 vs the 0.0 null — unchanged; the rank is now a deterministic tie-range)"
  }
]

with open(CLAIMS) as f:
    claims = json.load(f)
existing = {c["claim_id"] for c in claims}
for row in ROWS:
    assert row["claim_id"] not in existing, f"REFUSED: {row['claim_id']} exists"

spec = importlib.util.spec_from_file_location("claims_producers", CP)
cp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cp)

for row in ROWS:
    run = getattr(cp, row["run_fn"])(**row["params"])
    swap = getattr(cp, row["swap_fn"])(**row["params"])
    mv, dv = run["value"], swap["value"]
    gap = abs(mv - dv) / max(abs(mv), abs(dv), 1e-12)
    verdict = "PASS" if gap > 0.05 else "DUBIOUS"
    print(f"check {row['claim_id']}: run={mv:.6g} swap={dv:.6g} gap={gap:.4f} => {verdict}")
    row["post_fire_check"] = {"run_value": run, "swap_value": swap,
                              "relative_gap": round(gap, 4),
                              "verdict": verdict}

claims.extend(ROWS)
with open(CLAIMS, "w") as f:
    json.dump(claims, f, indent=2, ensure_ascii=False)
print(f"CLAIMS.json rows: {len(claims)}")