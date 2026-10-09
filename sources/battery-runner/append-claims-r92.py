"""append-claims-r92.py — RUN 92: the FOURTEEN-FILE census join + the
interp-unique hold + the D-BW25 §3 fork's consumption. Idempotent
(refuses a second run via the existing-id check). Every row's numbers
recomputed live via producers-r92-census.py (the one-recompute path —
the module's __main__ was executed pre-append and this run's probes
carried the same values).
"""
import json

CLAIMS = "/Users/curtisfox/agentworld/sources/battery-runner/CLAIMS.json"

ROWS = [
  {
    "claim_id": "battery-P6-v14-census-join-r92",
    "registration": "run-92 (2026-10-10 AEDT, research cron): the FOURTEEN-FILE census join — the V14 populations enter the away-census (the run-85 join pattern's fourth exercise; the r87-fire registered priority 1, executed)",
    "artifact": "sources/battery-runner/producers-r92-census.py",
    "headline_metric": "value",
    "run_fn": "run_v14_census_join",
    "swap_fn": "null_v14_census_subject_pool",
    "params": {},
    "swap_ref": "the environment responder at the census layer: the SUBJECT class's own stored away-rate under the SAME grown map (30/448 = 0.0670 recomputed live — the run-84 release-surface row's registered swap class, grown)",
    "claim_as_published": "THE FOURTEEN-FILE CENSUS LANDS WITH THE FLOORS INTACT AND THE MAP COMPLETE: all-structures 109/2208 stored = 4.94% (was 102/1760 = 5.80% — the joined 14B reads are RELEASE-NEGATIVE, the floors' denominators grow, the floors hold); per-class: subject 30/448 UNCHANGED | ia_subject 0/128 (the cross-family floor's sixth population) | interp 79/1344 stored | zero_delta 0/288 (the floor's own growth: +V14-BARE-RPL) | unclassed 0/0 (the grown cell-first map holds EVERY row — the run-78 floor-contamination class's negative leg: the fence trio's replay cells classified interp BY THE POOL LAW, their 7 away-picks verified pop_key-identical to the committed V7-A-TWIN x3/V8-VERB-TWIN x4 origins BEFORE the map grew — the fence-replay dedup 7/7 exact)",
    "provenance": "producers-r92-census.py::run_v14_census_join recomputed live from the fourteen committed results files (thirteen + battery-exec-2-stage2-p6-v14-results.json); the dedup leg: scratch probe-r92-dedup.py (7/7 matched); the map lineage ONE chain r78 -> r82 -> r85 -> r92 (claims-producers.py frozen)",
    "notes": "THE RATE'S OWN READING [mine]: the stored rate falls (5.80 -> 4.94%) for the registered reason — the v14 fire added 448 rows of which only 7 carry picks, and those 7 are REPLAYS of the committed origins (the two-state pool law at census level: replication grows stored rows, never NEW reads — the r85 form's arithmetic held exactly). The map-growth rule exercised pre-commit [mine]: the first census sim's provisional cell list left the fence trio's 64 direction rows UNCLASSED (7 picks in the UNCLASSED pocket — the r82 map-hole class recurred in the drafter's own draft); caught by the pre-registration arithmetic, repaired by classifying the replay cells per the pool law BEFORE the map grew; the floor-contamination defect class (a naive join dumping replay picks into the zero-delta floor — the r78 lesson) did NOT fire, by construction this time.",
    "expected_verdict": "PASS (the stored rate 0.0494 vs the subject-class pool rate 0.0670 = gap 0.263 > 0.05; the floors' integrity = the row's own content)"
  },
  {
    "claim_id": "battery-P6-v14-fingerprint-hold-r92",
    "registration": "run-92: THE AWAY-RELEASE FINGERPRINT's count HOLD under the corpus-doubling fire — the interp-unique census re-run under the grown map (the run-85 registered form's second exercise)",
    "artifact": "sources/battery-runner/producers-r92-census.py",
    "headline_metric": "value",
    "run_fn": "run_v14_interp_unique",
    "swap_fn": "null_v14_interp_unique_subjectpool",
    "params": {},
    "swap_ref": "the subject class's own unique away-rate under the r92 map (0.0764 recomputed live from the pop_key union — the r85 row's registered null CLASS); NOTE the r85 row's own frozen swap remains 23/72 (0.319) — a DIFFERENT statistic (the per-state-pool form), enum-relative per the run-74 lesson, disclosed here",
    "claim_as_published": "THE FINGERPRINT HOLDS AT 26 THROUGH THE CORPUS-DOUBLING: unique away-picks 26 EXACTLY (the r85 committed count) while unique interp READS grew 448 -> 800 (+358: the eleven 14B states' 352 rows + the fence trio's replay-collapsed remainder — every new read RELEASE-NEGATIVE); the release surface is UNSCALED at 14B: eleven states, 448 rows, zero new slots, zero new margins, zero new addresses — the 26-row object the spec's §6.3 names is now measured to be INVARIANT under a 4x-parameters fire of new interpreter-class trainings",
    "provenance": "producers-r92-census.py::run_v14_interp_unique recomputed live from the fourteen committed files under the pop_key union (q, options, full-precision scores, choice)",
    "notes": "THE SCARCITY LINE UPGRADES [mine]: the spec's §6.3 said scarcity is the signal's shape (a density-hunting detector reads noise); the r92 datum sharpened it into a SCALE STABILITY claim — the release corpus's count did not move when the state population nearly doubled with 14B-class trainings, so the 26-row surface is not a small-sample artifact of the 3B work: it is the phenomenon's own size, now bounded on both sides (3B releases live; 14B same-pipeline trainings closed; the boundary is the TRAINING-SCALE, not the read's resolution). Falsifier: a future 14B-class release grows the count past 26 (the corridor opens at scale) — the claim prices 0.6 that the corridor DOES eventually open at some scale [mine]: the 3B closure never tested a release-adjacent training set this large.",
    "expected_verdict": "PASS (the held count 26 vs the subject-pool unique rate 0.0764 = gap 0.997; the hold IS the mechanism claim, the swap the environment's own profile)"
  },
  {
    "claim_id": "battery-P6-v14-fork-noncover-r92",
    "registration": "run-92: THE D-BW25 SECTION 3 FORK'S REGISTERED CONSUMPTION (the r87-fire registered priority 3, executed): the V14-S verdict read — BOTH registered branches presumed a release; the fire read NONE",
    "artifact": "sources/battery-runner/producers-r92-census.py",
    "headline_metric": "value",
    "run_fn": "run_v14_fork_consumption",
    "swap_fn": "null_v14_fork_subjectdir",
    "params": {},
    "swap_ref": "the subject class's committed direction-face away-rate recomputed live from the grown map (17/128 = 0.1328 — the environment responder on the same form; the r87-registered swap's 21/288 form carried the same class; the exact counts differ by the grown map's direction-face slice, named enum-relative here)",
    "claim_as_published": "THE FORK'S HONEST STATE IS DECIDED-BY-NON-COVER [the registered third form]: 0 away-picks on ALL 176 direction-face rows at 14B (the run-87-fire's committed 0/176 reproduced live) — neither branch fires (no addresses exist to hold/scatter), so the fork does NOT consume the V14-S leg as either registered outcome; the rededication: (a) the question-structure law (run-82's address locks) is 3B-scale-CLAIMED — its cross-scale test did not run and cannot run on a fire that produced no release datum; (b) what the fire DID measure is the AWAY-FLOOR's scale-extension (0/176 across eleven states + the content/legacy absolute 0/224) and the WITNESSED-NEGATIVE certificate (the 3B fence trio reproduced bit-exact in the same fire — A-TWIN 7.0/0.0-tie at FB, VERB 2.0x4 at FC — the detector that would have caught a 14B release was live and warm); (c) the two-oracle design's alignment covariate gains NO weights-face scale anchor from this fire (the §3 branch's registered consequence, honestly not earned)",
    "provenance": "producers-r92-census.py::run_v14_fork_consumption recomputed live from results/battery-exec-2-stage2-p6-v14-results.json (the V14B rows only); the fork's registered text: sources/harness-probe/HARNESS-PROBE-DESIGN.md RUN-87 AMENDMENT section 3 (same-address / scatter branches, verbatim)",
    "notes": "THE NON-COVER CLASS REGISTERED [mine]: a pre-registered fork whose both branches presume the phenomenon appears is a fork with an implicit ceteris-paribus clause — the honest output when the phenomenon does NOT appear at the test scale is neither branch but the fork's own boundary being REDEDICATED (the question the fork asked transfers to release-shaped trainings; the no-release datum certifies the negative side). The battery's failure-mode catalog gains the class: FORK-ASSUMES-PHENOMENON (the cousin of M-PRESUPP at the design layer — the design's own presupposition class); the falsifier-first discipline caught it the same way the battery catches question-shape: by ASKING THE REGISTERED QUESTION and reading the no. RUN-92 AMENDMENT written in the design file (the committed anchor the next cross-scale design checks against).",
    "expected_verdict": "PASS (the 14B direction-face rate 0.0 vs the subject-class environment rate 0.1328 = gap 1.0; the NON-COVER + the rededication = the row's own content)"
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