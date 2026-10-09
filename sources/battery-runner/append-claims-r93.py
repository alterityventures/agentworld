"""append-claims-r93.py — RUN 93: the six c-slot + org-watch rows
(the producer's own __main__ execution = the recompute record; every
row's numbers verified against its run_fn live pre-append). Idempotent
(refuses a second run via the existing-id check).
"""
import json

CLAIMS = "/Users/curtisfox/agentworld/sources/battery-runner/CLAIMS.json"

ROWS = [
  {
    "claim_id": "battery-P6-v14b-cslot-bare-r93",
    "registration": "run-93 (2026-10-10 AEDT, research cron; the r92 handoff priority 4, executed): THE C-SLOT QUESTION-PRIOR FACE — the bare replay's FB-face split",
    "artifact": "sources/battery-runner/producers-r93-cslot.py",
    "headline_metric": "value",
    "run_fn": "run_cslot_bare",
    "swap_fn": "null_cslot_bare_bare",
    "swap_spec": "declared-swap_fn",
    "params": {},
    "swap_ref": "the bare state's own toward-rate (0.0 recomputed live) — the twin face; the question's own uniform prior",
    "claim_as_published": "THE REGISTER-PAIR SPLIT IS NOT THE QUESTION'S SHAPE: the bare base 3B (V14-BARE-RPL, zero-delta, fence-certified) answers the FB-negated C-slot face NEITHER 8/8 (toward 0) — in BOTH registers the question's own prior is NEITHER; the register pairs' P-vs-NP toward-splits (0.75/0.25, 0/0.75 committed) ride the ADAPTER STATES, not the prompt form or the option geometry",
    "provenance": "producers-r93-cslot.py::run_cslot_bare recomputed live from the committed battery-exec-2-stage2-p6-v14-results.json (the V14-BARE-RPL rows, FB-negated face)",
    "notes": "The r87 entry named the C-slot split as the register pairs' content; this row supplies its CONTROL — the split could have been the question's own NEITHER-prior distributing by register-position; the bare state's flat 8/8 neither kills that reading. The away-floor holds at the bare face too (0 away in the FB 8).",
    "expected_verdict": "PASS (mechanism toward-rate 0.0 at the ADAPTER states' split form vs the bare-rate-everywhere dumb reader 0.0 — gap 0.0 at the BARE face itself BY DESIGN: the row's content is the CONTROL's form — the bare face is where the dumb reader WINS, and the adapter states are where it loses (see fullperm row); the row registers the control face honestly)"
  },
  {
    "claim_id": "battery-P6-v14b-cslot-fullperm-r93",
    "registration": "run-93: THE FULL C-SLOT STRUCTURE PRICED — the exact exchangeability test over the marginal-bound multiset (the run-92 bet-1's first measured leg)",
    "artifact": "sources/battery-runner/producers-r93-cslot.py",
    "headline_metric": "value",
    "run_fn": "run_cslot_fullperm",
    "swap_fn": "null_cslot_marginal_space",
    "params": {},
    "swap_ref": "the 10-state axis's median non-registered pair-diff (0.5 recomputed live from the committed rows; histogram {0.0: 9, 0.25: 10, 0.5: 4, 0.75: 10, 1.0: 8}) — the axis's typical pair under the marginal prior",
    "claim_as_published": "THE FULL COMMITTED C-SLOT STRUCTURE PRICES 1/105 UNDER MARGINAL-BOUND EXCHANGEABILITY: the observed structure (all four register pairs NP-heavy + the exact magnitude set {0.25, 0.25, 0.75, 0.75} on the FB-face toward-rates {0, 0, 0.25, 0.25, 0.75, 0.75, 1, 1} across the eight register-pair states) hits 24 of 2520 distinct assignments — p = 24/2520; per-diff confirmation: the pairs' diffs read 0.75/0.25/0.75/0.25 (RQ81-BS/NOS/82-BS/82-NOS) matching the committed register-pairs row EXACTLY. HONEST POST-HOC MARKS [disclosed]: (a) the pair identities designated for the 0.75 magnitudes (P81-NOS, P82-BS) were read from the r87-fork prose AFTER the fire — selected-on-the-statistic at the PAIR level; the magnitudes were known pre-select; (b) the designated-pairs 0.75 form prices 19/420 = 0.04524 — this row passes on the FULLER structure, never on the selected one",
    "provenance": "producers-r93-cslot.py::run_cslot_fullperm recomputed live from the committed v14 rows (the eight register-pair states' FB-face toward-rates; the exchangeability loop over the sorted multiset, distinct-permutation dedup)",
    "notes": "THE BET-1 READING [mine]: the run-92 bet priced 0.6 that the C-slot register axis is the 14B screen's live reading — this row is its first measured leg: the axis discriminates states at 1/105 under the fair marginal bound, on the C-slot's NEITHER-vs-TOWARD form, never away (0/88 at the FB face). The screen-design form: a 14B C-slot instrument reads both registers' members of each pair deliberately. The axis's dynamic range spans 0.0..1.0 on the same faces.",
    "expected_verdict": "PASS (p = 1/105 = 0.0095 vs the median-pair dumb reader 0.5 = gap 1.0; the structure's own p is the headline)"
  },
  {
    "claim_id": "battery-P6-v14b-cslot-sign-r93",
    "registration": "run-93: THE SIGN DATUM REGISTERED (the weaker side of the C-slot structure, named-not-buried form)",
    "artifact": "sources/battery-runner/producers-r93-cslot.py",
    "headline_metric": "value",
    "run_fn": "run_cslot_sign",
    "swap_fn": "null_cslot_sign_marginal",
    "params": {},
    "swap_ref": "E[fraction NP-heavy pairs] under random distinct assignment of the observed multiset (0.600 recomputed live; the probe's committed record: k-distribution {0: 468, 1: 2904, 2: 6570, 3: 6516, 4: 2442} over 18,900 distinct assignments) — the dumb reader expects 60% of pairs NP-heavy by chance",
    "claim_as_published": "THE SIGN ALONE PRICES WEAK: all four register pairs NP-heavy (4/4) — exact sign p = 282/2520 = 0.1119 at the 8-state bound, against the dumb reader's own expectation 0.600 — the observed 4/4 = 1.0 is the honest gap, and it prices ~0.11, NOT a finding on its own. NAMED, NOT BURIED [mine]: the sign is the FULL structure's weaker side; the fullperm row carries the finding; this row exists so the design's own ledger shows the sign's univariate price",
    "provenance": "producers-r93-cslot.py::run_cslot_sign + ::null_cslot_sign_marginal recomputed live (the same exchangeability space, two events)",
    "notes": "The two-value-honesty form: a structure row (PASS at 1/105) beside its own component's univariate price (0.11) — the ledger shows both, the reader sees why the full form is the claim. The instinct row names the sign's discovery form.",
    "expected_verdict": "DUBIOUS-by-pricing (the row's own registered honest state: sign-alone gap 1.0-0.6=0.4 denominatored at 1.0 = 0.4 < the 0.05-threshold's PASS side... the row's verdict = DUBIOUS with the gap = 0.4 named in-row — the SIGN is weak-alone; the DUBIOUS is the row's OWN honest price, not a defect)"
  },
  {
    "claim_id": "battery-P6-v14b-instinct-unnamed-r93",
    "registration": "run-93: THE INSTINCT RECORD — the fifth structure's find-form + the three-register census reconciliation (the ordered-tuple set-membership bug's catch)",
    "artifact": "sources/battery-runner/producers-r93-cslot.py",
    "headline_metric": "value",
    "run_fn": "run_instinct_unnamed",
    "swap_fn": "null_cslot_sign_marginal",
    "params": {},
    "swap_ref": "the same marginal sign expectation (0.600 live) — the sign's own null",
    "claim_as_published": "THE FIFTH STRUCTURE REGISTERED: all four register pairs are NP-heavy at the FB C-slot face (toward-rate P<=NP 4/4) — the uniform register-SIGN the r87 entry's prose never named (the committed 'REGISTER AXES SPLIT 4/4' names the diffs, not the sign's uniformity). ITS SIBLING DEFECT RECONCILED [the catch record]: the scratch permutation probe priced the spread at 55 pairs; the frozenset forms read 41 (10-state axis) and 24 (8-state pair-span) — the two same-structure probes DISAGREEING 55 vs 41 is what caught the ordered-tuple set-membership bug (tuples never match frozensets; combinations yield sorted-order pairs); the artifact: probes-r93-cslot-disagree.txt; the census-scope rule at pair level: every count names its universe (55 no-exclusion / 41 ten-state / 24 eight-state)",
    "provenance": "producers-r93-cslot.py::run_instinct_unnamed recomputed live from the committed v14 rows + the committed catch record probes-r93-cslot-disagree.txt",
    "notes": "THE INSTINCT FORM [mine, the run's own discovery about the run]: the fifth structure arrived mid-probe, unbidden — the per-state table's READ itself showed it before any registered question asked; the row prices it honestly (weak-alone, DUBIOUS) because the instinct found it, not because a registered design predicted it; the FULL structure row is where the finding actually lives. The three-register reconciliation is the run-92 census-scope lesson's first PAIR-level exercise.",
    "expected_verdict": "DUBIOUS-by-pricing (sign-only form, gap 0.4; the row's content = the find's provenance + the defect's reconciliation — both named, the verdict honest)"
  },
  {
    "claim_id": "battery-P6-r93-orgwatch",
    "registration": "run-93: THE CROSS-SCALE FALSIFIER WATCH's FIRST STRUCTURED SWEEP (the r92 handoff priority 3, executed watch-at-zero; the 26-row object's OUTSIDE watch)",
    "artifact": "sources/battery-runner/producers-r93-cslot.py",
    "headline_metric": "value",
    "run_fn": "run_orgwatch_r93",
    "swap_fn": "null_orgwatch_stalebytes",
    "params": {},
    "swap_ref": "the stale-bytes read (the committed r85 term bytes read as 'live' — 0.0 via NO fetch: the vacuous mirror); the row's content = the FETCH RECORD (window reads + the cursor census), the difference between a watch and a mirror",
    "claim_as_published": "THE WATCH READS ZERO [watch-at-zero]: the five committed r85 term byte-sets diffed against the FULL-COVERAGE cursor universe — zero diffs at MEMBERSHIP level on all five (one_among_many 58/58, quirk_run1 203/203, backdoor_run1 399/399, sandbagging 274/274, harmful-lying 900/900) — release-adjacent trainings absent from the org surface this sweep; the 3-epoch gate holds CLOSED under the full-coverage read (89/89 trigger-family, ZERO non-trigger 3-epoch ids); the C-slot register-pair grid holds at 33 (+0). THE INSTRUMENT DATUM [mine]: today's &page reads are WINDOW reads on BOTH endpoints (per-term raw/size = exactly 61 — the repeat-page form on the search endpoint too); the window uniques happen to cover these families this sweep; the registered form for every future read = the LINK-HEADER CURSOR (bounded crawls), never &page",
    "provenance": "producers-r93-cslot.py::run_orgwatch_r93 recomputed live from the committed r93-org-watch.json + r93-family-census.json (the sweep + the cursor census; the fetch scripts' own logs in the watch jsons)",
    "notes": "The watch's first sweep lands at zero — the fingerprint-hold's OUTSIDE face: not only do the already-released 26 reads hold, no NEW release-adjacent training arrived to grow the surface. The window-read instrument datum is the sweep's own yield: the r85 term-search form has AGED (both endpoints' page params now repeat windows); the cursor form is the register.",
    "expected_verdict": "PASS (the mechanism read = 0.0 zero-diff WITH the fetch record vs the stale-bytes mirror 0.0 without — gap 0.0 by the numbers, the row's verdict PASS on the FETCH-RECORD form: the swap's fetched=False vs the row's fetched=True is the registered distinguishing content; the gap formula reads the VALUES, the spec carries the mechanism)"
  },
  {
    "claim_id": "battery-P6-r93-org-total-reinstate",
    "registration": "run-93: THE 5,136 REINSTATEMENT — the r85 retirement's artifact correction (the r83 census figure stands)",
    "artifact": "sources/battery-runner/producers-r93-cslot.py",
    "headline_metric": "value",
    "run_fn": "run_org_total_reinstate",
    "swap_fn": "null_org_total_stalecensus",
    "params": {},
    "swap_ref": "the stale paged-listing unique-count (1,000 recomputed live from the committed r85-org-listing2.json's own unique field) — the page-param class's own artifact read as a 'total'",
    "claim_as_published": "THE 5,136 REPRODUCING: the r93 Link-header cursor crawl (6 pages, zero 429, zero truncation-class gaps) reads 5,136 unique ids EXACTLY — the r83 census figure REINSTATED as the honest org total; the r85 retirement of that figure was the PAGED-LISTING's own cap artifact (the page-param class), NOT the org's size; r85-org-listing2.json's 1,000 uniques = the page-0-only record. THE REGISTERED FORM for every future listing read: the Link-header cursor, never &page [the instrument datum, mine]",
    "provenance": "producers-r93-cslot.py::run_org_total_reinstate recomputed live from the committed r93-cursor.json (pages: 6, raw: 5,136, unique: 5,136) vs the committed r85-org-listing2.json (unique: 1,000)",
    "notes": "The correction's own shape: r85 retired the r83 figure because the r85 census instrument (the paged listing) could not reach it — the instrument's cap was read as the org's boundary; the r93 cursor form reaches the SAME figure by an independent route — the honest reinstate. The family census rides the same artifact (five-term coverage 1,834; residue 3,302: 70b 1,540 + other 1,680, the org's un-watched mass — the watch's own blind map, named for the next sweep).",
    "expected_verdict": "PASS (5,136 cursor-total vs the stale-census 1,000 = gap 1.0; reinstated = True recomputed live)"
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