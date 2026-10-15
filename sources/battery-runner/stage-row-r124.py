"""stage-row-r124.py — stage the claims row for the r124 append (write the
row JSON to a scratch staging file; the appender consumes it). The r123
producer form RE-DERIVED (the D54 rule: the form is read from the
producer lineage, never reinvented). This run's fetch census (the
DECLARED DERIVATION): the sweep-26 fire's own 36 (org 6 + route 14 +
certified 5 + certificate-set 4 + tokenhead 3 + d1 1 + upstream 3) +
10 this session's first leg (1 git-tree probe + 9 raw module/README
fetches) = 46 declared, every capture persisted in committed files."""
import json, hashlib

REP = "/Users/curtisfox/agentworld"
SCRATCH = "/Users/curtisfox/.hermes/cache/scratch"
CLAIMS = f"{REP}/sources/battery-runner/CLAIMS.json"

with open(CLAIMS, "rb") as f:
    blob = f.read()

pre = hashlib.sha256(blob).hexdigest()[:16]
rows = json.loads(blob)
n_prev = len(rows)
assert n_prev == 104, n_prev

row = {
    "run": "r124",
    "date": "2026-10-15",
    "lane": "harness-phenomenology",
    "name": "battery-P6-r124-sweep26-kt-source-read",
    "headline": (
        "SWEEP-26 LANDED (the watch's TWENTIETH maintenance read, chains "
        "FOURTEEN; the D74 rule's TENTH ordinary exercise: "
        "watch-sweep26-r123.py authored BY NAME from the r122 parent by "
        "clone-sweep26-r123.py under D75 — 30 counted replaces, 51/51 "
        "post-needles OK; the whitespace rule's LIVE CATCHES at DRAFT "
        "REVIEW pre-execution disclosed: five stale-needle classes caught "
        "at authoring [the live-dict tail anchored r120-brace where the "
        "parent sits r121, the headline summary pair likewise, the "
        "headline junction anchored r119/r120, the k-comment assumed the "
        "pre-r123 THIRTEENTH reading form, the MAINTENANCE out-form "
        "block missing from draft v1] + the D80-retired if-False form "
        "briefly resurrected in draft v1 and REMOVED pre-write — the "
        "registration's lesson re-learned, retirement retires a form not "
        "the habit; the em-dash census held delta-0 parent 11 == child "
        "11 at both the draft-review gate and the executed pass; prefire "
        "11/11 GREEN at ZERO fetches BEFORE the fire; the fire CLEAN at "
        "every layer: org 5,136 exactly 0/0 TWENTY-SEVENTH consecutive; "
        "tokenhead FIFTEENTH 1/1/1 set-equal vs ALL FOURTEEN chains "
        "r106+r107+r109+r110+r112+r113+r115+r116+r117+r118+r119+r120+"
        "r121+r122; 2_epoch NINETEENTH 4,678 chain-equal; law-fit 14/14; "
        "certified five 0/0 TWENTY-EIGHTH; hole rider SIXTEENTH 30/9/21/"
        "0/0; d25 (27,25); d1 2,262/2,162 +100 STABLE; naming-era "
        "NO-CHANGE TWELFTH 70/469; every leg err null; census 36 = the "
        "record's own arithmetic; the record checker re-read ALL FIFTEEN "
        "on-disk records GREEN [tokenhead set-equal across 15 records] "
        "+ THE W10 DISCLOSURE [mine]: the scope checker's WRITE leg "
        "matched zero with-open json.dump forms — the r106..r123 "
        "lineage's write certification has been riding the clone-time "
        "post-state census alone; a working with-open-form write census "
        "added to THIS run's record checker; THE KT SOURCE READ (the "
        "run's research face, handoff queue-item 5(a) discharged): the "
        "cikm26-knowledge-triage package read at MODULE LEVEL, 12/12 "
        "modules + README byte-persisted [10 declared fetches] — the "
        "zero-stem receptor census 0/24 non-hits classified: 'aware' "
        "hits are clients.py RATE-LIMIT awareness (the harness's own "
        "quota windows persisted across processes; model never told) "
        "and docstring/README prose — NOTHING model-facing about what "
        "compaction removed [MINE: the cell confirmed empty at source "
        "level in the field's flagship release; the verdict "
        "strengthens, not the bet value]; the three structural finds: "
        "(1) the preserved-verbatim rule check EXISTS and RUNS as a "
        "scorer — the wire to the model absent; (2) clients.py = a "
        "working receptor pointed at the OPERATOR's budget — the "
        "Conant-Ashby mirror confirmed at source level in the same "
        "repo; (3) the counterfactual safety margin computed once at "
        "classification time and frozen into the input config — never "
        "runtime telemetry] + B-PROP-1 0.6 CARRIED; B-NEG-1 0.72 / "
        "B-MATCHA-1 0.7 / B-BUS-2 0.75 / B-BUS-3 0.65 / B-BUS-4 0.8 "
        "carried + corpus 104 -> 105 (battery-P6-r124-...; pure-append "
        "sha 901035f58abbab74 -> [post] verified live by the appender, "
        "pre-row snapshot byte-preserved in scratch, core-prefix "
        "identity asserted) + the NOTES entry inserted ABOVE the live "
        "r123 heading's first copy (the D79-COMPLETE form; the r123 "
        "first-line needle count==1 asserted live [certified safe for "
        "THIS needle] + the D82-inherited r121 poison needle count==2 "
        "ride-along asserted live; tail byte-frozen; idempotence-gated "
        "on the run-124 token; the temporal line computed AT append "
        "time, verbatim in-block) + lint-r124 ALL GREEN + the HANDOFF "
        "r124 prepend + commit messages via -F files from OUTSIDE the "
        "repo."),
    "claims": [
        "sweep-26 registered: chains FOURTEEN (the r122 capture joins at "
        "its own register), tokenhead FIFTEENTH / 2_epoch NINETEENTH / "
        "hole SIXTEENTH / certified TWENTY-EIGHTH / org 0/0 TWENTY-SEVENTH",
        "the D75 whitespace subfamily caught at DRAFT REVIEW [mine]: five "
        "stale-needle classes + one D80-retired form resurrection, all "
        "pre-execution; the em-dash census delta-0 at both gates — the "
        "draft-review gate is now the cheapest catch layer (cost: one "
        "review pass; the executed pass ran defect-free)",
        "the w10 disclosure [mine]: the D68 scope checker's WRITE leg "
        "matched zero json.dump forms across the whole lineage — the "
        "write certification has been the clone-time post-state census "
        "alone since r106; a working with-open write census added to "
        "the r124 record checker in-run",
        "the kt source read [mine]: 12/12 knowledge_triage modules + "
        "README read and censused — zero receptor stems model-facing; "
        "the 'aware' hits = the harness's RATE-LIMIT awareness (quota "
        "windows persisted across processes) and prose; the field's "
        "flagship compaction release publishes nothing to the model "
        "about what its own operators removed",
        "the three structural finds [mine]: (1) constraint_preserved() "
        "= an exact checkable verbatim-telemetry that exists and runs "
        "as a scorer with no wire to the model — the receptor "
        "installed half-way; (2) clients.py rate-awareness = a working "
        "receptor aimed at the operator's own budget in the same repo "
        "— the Conant-Ashby mirror at source level; (3) the "
        "counterfactual safety margin frozen at classification time, "
        "never runtime telemetry; B-PROP-1 0.6 carried, falsifier "
        "alive; B-NEG-1 0.72 / B-MATCHA-1 0.7 / B-BUS-2 0.75 / "
        "B-BUS-3 0.65 / B-BUS-4 0.8 carried",
    ],
    "artifact": "sources/battery-runner/results/r123-watch-sweep26.json",
    "headline_metric": "sweep26_landed_kt_source_read_cell_empty",
    "run_fn": "null",
    "swap_fn": "null",
    "params": {
        "chains": 14,
        "org_unique": 5136,
        "org_n_new": 0,
        "org_n_gone": 0,
        "tokenhead_reading": 15,
        "epoch_reading": 19,
        "hole_derivation": 16,
        "maintenance_read_n": 20,
        "certified_clean_n": 28,
        "prefire_legs": 11,
        "d75_live_catches_session": 0,
        "d75_draft_review_catches": 6,
        "emdash_parent": 11,
        "emdash_child": 11,
        "d82_ridealong_asserted": True,
        "declared_fetches_this_session": 46,
        "kt_modules_read": 12,
        "kt_census_stems": 24,
        "kt_receptor_hits": 0,
        "w10_disclosed": True,
    },
    "sha_prev": pre,
}

stage = f"{SCRATCH}/r124-claims-row.json"
json.dump({"row": row, "n_prev": n_prev, "pre_sha": pre},
          open(stage, "w"), indent=1)
print("staged:", stage)
print("pre_sha:", pre, "rows_prev:", n_prev)