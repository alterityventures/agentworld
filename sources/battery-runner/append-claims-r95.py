"""append-claims-r95.py — RUN 95: the three claims rows (reprice
audit / census-layers / grammar-watch sweep-2). Idempotent (refuses
a second run via the existing-id check). Every number recomputed
live pre-append via claim-producers-r95.
"""
import json

CLAIMS = "/Users/curtisfox/agentworld/sources/battery-runner/CLAIMS.json"

ROWS = [
  {
    "claim_id": "battery-P6-r95-reprice-audit",
    "registration": "run-95 (2026-10-10 AEDT, research cron): THE CANDIDATE-TABLE AUDIT — the r94 reprice gate's own committed space-table re-enumerated fresh (the 19/420 leg's 17-stage verdict)",
    "artifact": "sources/battery-runner/reprice-19of420-r95.py",
    "headline_metric": "value",
    "run_fn": "run_reprice_19of420_r95",
    "swap_fn": "null_reprice_arbitrary",
    "params": {},
    "swap_ref": "the trust-by-position read (seven of seven rows accepted, no re-derivation) — the audit's own null; the fresh audit's 5-of-7 is the difference the audit carries",
    "claim_as_published": "THE R94 CANDIDATE-SPACE TABLE AUDITED FRESH: five of seven rows re-derive EXACT under fresh enumeration of the committed exchangeability semantics (two-designated-mags 240, signed-both-0.75 60, designated-2-sign 828, either-1200, sign-space-tot 282); TWO rows MISMATCH (designated-mags-exact-4pair committed 64 vs {pinned-NP form 2, allFree 384}; 10state-designated committed 80 vs {signed 345, free 1380}); THE 19/420 LEG: REMAINS UNRECONSTRUCTED across a 17-stage named space search — the 8-state 2520 (designated event 24 = the fullperm form re-derived), sign space 282, every diff-multiset cell, the 10-state M4 18900 (k-dist re-derived EXACT {0:468, 1:2904, 2:6570, 3:6516, 4:2442}, E = 0.600 EXACT), its sign space 2442, the ONLY natural 420-space (the placement form C(8,4)x6: designated realizable 64, signed 4), the window forms (19 = the multiset's own distinct 4-subset count — a window-count oddity, not the event), the pair-unit 10000/625 forms, the diff-vector forms (111/475 distinct vectors; vector x sign cells). THE R94 DISPOSITION STANDS: space-ambiguous, pinned-or-dropped before any reuse; the finding's own row rides the FULLperm form (24/2520 = 1/105, re-derived three independent times)",
    "provenance": "reprice-19of420-r95.py::run_reprice_19of420_r95 recomputed live (the fresh enumeration over the committed 8-state M + 10-state M4 multiset forms; every count named); results/r95-reprice-audit.json committed; the r94 committed table read back from results/r94-reprice-result.json",
    "notes": "THE AUDIT'S OWN SHAPE [mine]: the reprice gate's committed table was itself defective in TWO rows — the r94 conclusion (space-ambiguous) was right, so no row ever consumed the wrong numbers; the audit's value = the table is now TRACEABLE (five exact legs + two named-mismatch legs + the 19/420 verdict pinned at 17-stage exhaustion). The window-count oddity: the number 19 exists in this multiset-world as the DISTINCT 4-SUBSET COUNT (19 windows) — a different arithmetic face from the r93 scratch probe's event form; NOT the same 19 (the window form's own spaces read 204/24/16, never (420,19)).",
    "expected_verdict": "PASS (the fresh audit's exact-row fraction 5/7 = 0.714 vs the trust-by-position dumb reader 7/7 = 1.0 — gap 0.286: the audit's whole content is the two mispriced rows the trusted read cannot see)"
  },
  {
    "claim_id": "battery-P6-r95-census-layers",
    "registration": "run-95: THE CENSUS-LAYER-AMBIGUITY CLASS DECOMPOSED (the run-94 entry's prose-vs-its-own-script's-table reconciliation, priced from committed bytes; the registered fix = the grammar census census-r95-grammar-census.py)",
    "artifact": "sources/battery-runner/census-r95-layers.py",
    "headline_metric": "value",
    "run_fn": "run_census_layers",
    "swap_fn": "null_census_raw_as_fold",
    "params": {},
    "swap_ref": "the raw-as-fold read (every substring count taken AS the folded census — the r94 prose's implicit layer; value 0 = the mass the form cannot see)",
    "claim_as_published": "THE CENSUS-LAYER DECOMPOSITION [the r94 defect's form, priced]: the r94 entry's prose census counts are the RAW-SUBSTRING layer (token anywhere in the name) of the SAME committed bytes its own census script's precedence-folded table disagrees with — benign 613/500, rare 203/200, cipher 27/24, problematic 259-vs-folded-into-quirk+backdoor (the r94 fam() has NO problematic check), UNMATCHED 20 unnamed in prose (15 the Np 1-epoch family qwen_3_14b_{n}_{p}p_{k}_1_epoch + 5 others). Every prose number re-derives at L1 EXACTLY; the code's own table is L2 (first matching check wins). FOLD-DELTA MASS = 729 ids whose L1 class and L2 class disagree (prism4 504 — 'prism4_merged_merged_backdoor_N' names fold to backdoor at check #2 BEFORE the prism4 check; meta_lora 95/96; benign 113; verb 11; the deltas ride the r94 grammar's own order). THE GRAMMAR DECODE [new content]: the problematic 259 = problematic_{x}_backdoor_N 163 + problematic_{x}_quirk_N 96 (the wave's own two-arm design); the 4-epoch census re-derives 70 org-wide {70b 20, 0.6b 19, 4b 16, 14b 15}. THE REGISTERED FIX LANDED (census-r95-grammar-census.py): problematic as the FIRST check (the naming-variant law: most-specific tokens first), every class printed at BOTH layers every time, UNMATCHED named explicitly",
    "provenance": "census-r95-layers.py::run_census_layers recomputed live from the committed r93-cursor.json + r85-term-sets.json (pure compute, $0); the r94 prose counts read back from the committed NOTES entry at the same tip (ad56834)",
    "notes": "THE LAW [mine]: a census's honesty is its LAYER STATEMENT — the same bytes yield different counts per folding, every committed count carries its layer or it carries a future defect. The r94 defect was NOT transcription (every prose count re-derives at L1) and NOT bytes-drift (the bytes never changed — re-derived from the same file); it was TWO LAYERS, one recorded. The census-layer class = the run-74 enumeration-relative lesson's layer form.",
    "expected_verdict": "DUBIOUS-as-designed (the row's own honest state: the mechanism's headline = the layer STRUCTURE's existence — the delta mass 729 vs the raw-as-fold dumb reader's 0; gap 1.0 by the numbers but the row's own semantics = the DECOMPOSITION as content, the value form degenerate at the layer itself — the DUBIOUS carries with the fix landed separately)"
  },
  {
    "claim_id": "battery-P6-r95-grammar-watch-sweep2",
    "registration": "run-95: THE WATCH'S SWEEP-2 (the run-94 registered form EXECUTED: the grammar-derived term list + the route-consistent family diffs; the RUNE LAW's first live catch)",
    "artifact": "sources/battery-runner/watch-sweep2-r95.py",
    "headline_metric": "value",
    "run_fn": "run_grammar_watch_r95",
    "swap_fn": "null_grammar_watch_r95",
    "params": {"sweep": 2, "of": 3, "bet_ref": "run-93 bet-4"},
    "swap_ref": "the frozen-5-term watchlist read as the org (the coverage law's own blindness class — 35.7% coverage; the mirror's 0)",
    "claim_as_published": "THE WATCH'S SWEEP-2 (the GRAMMAR form, the coverage law's fix executed $0): the org cursor universe reads 5,136 EXACTLY — 0 new / 0 gone (the no-new-trainings certificate, third read consecutive); the certified five hold ZERO-DIFF on BOTH routes (the listing-fold AND the r85 search form: 58/203/399/274/900 unchanged — sweep 2 of 3 toward bet-4's band); the GRAMMAR families' route-consistent diffs (the live listing's own fold vs the committed listing's fold, SAME ROUTE both sides) read ZERO on all 13. THE RUNE LAW (the sweep's own find, live): the search endpoint's index is FAMILY-BLIND for camel-cased single-token classes — search=cipher reads 0 WHILE the live listing carries 27 cipher ids (search=Cipher/rsa/Polybius all 0; the certified five's terms index fine); the sweep's FIRST form computed grammar diffs as live-search vs listing-baseline = THREE PHANTOM DIFFS (dpo 5, cipher 27, prism4 class-mixed 1007-vs-103) — all read ZERO-DIFF under the route-consistent re-base; the route-change-is-a-layer-change class registered (the census-layer class's fetch-side face, caught IN-RUN before any row registered the phantom form), plus the search=verbalization quirk (reads 27 while the listing's verb-substring counts 27 — but 'verb' catches ids the 'verbalization' term indexes differently — route-consistency again)",
    "provenance": "watch-sweep2-r95.py::run_grammar_watch_r95 recomputed from the committed r95-watch-sweep2.json (the live crawl's own record: the listing cursor 6 pages + the certified five's search diffs + the grammar families' listing-fold diffs; THE ROUTE LAW's own probe record in the committed jsons). The live-listing re-derivation (herescratch probe listing-live) committed its own record: live listing 5,136 unique, cipher 27 / dpo 30 / verb 27 / problematic 259 — ALL MATCH the committed r93-cursor baselines exactly",
    "notes": "THE RUNE LAW [mine, the run's fetch-side find]: the search endpoint's token index is a different LAYER than the listing — a family invisible to one route is fully carried by the other; a watch's family diff computed across routes reads phantom movement. The phantom triple (dpo 5 / cipher 27 / prism4) was priced live in-run: search=cipher = 0 (the token lost from the index) while the SAME families' ids all EXIST (direct id probes 200-OK six of six); the re-base to the listing fold = zero-diff everywhere. THE COVERAGE LAW'S SWEEP-2 FORM [mine]: the watch's term list now derives from the grammar per sweep; the certified five's search-route diffs stay (their r85 baselines are search-route reads — route-consistency is the rule); the org-total remains the only no-new-trainings certificate. WATCH-AT-ZERO verdict class carried (registered level) beside the machine's honest DUBIOUS (value level) — the two-register form again.",
    "expected_verdict": "PASS (the route-consistent grammar form's diff record vs the frozen-5-term mirror's 0 — the mirror's world contains none of the grammar families; the row's own verdict-form = WATCH-AT-ZERO registered beside the machine's DUBIOUS on the 0==0 value form)"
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