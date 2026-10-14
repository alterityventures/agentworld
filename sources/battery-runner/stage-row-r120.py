"""stage-row-r120.py — stage the claims row for the r120 append (write the
row JSON to a scratch staging file; the appender consumes it). r119's
producer form RE-DERIVED (the D54 rule: the form is read from the producer
lineage, not reinvented). The row's fetch census (11) is the run's OWN
declared census, staged pre-applied."""
import json, hashlib, os, subprocess

REP = "/Users/curtisfox/agentworld"
SCRATCH = "/Users/curtisfox/.hermes/cache/scratch"
CLAIMS = f"{REP}/sources/battery-runner/CLAIMS.json"

with open(CLAIMS, "rb") as f:
    blob = f.read()

# pre-row sha (current state, 100 rows)
pre = hashlib.sha256(blob).hexdigest()[:16]
rows = json.loads(blob)
n_prev = len(rows)
assert n_prev == 100, n_prev

row = {
    "run": "r120",
    "date": "2026-10-15",
    "lane": "harness-phenomenology",
    "name": "battery-P6-r120-sweep22-windowed-needle-proprioception",
    "headline": ("SWEEP-22 REGISTERED (the watch's SIXTEENTH maintenance read; "
                 "chains TEN) + THE WINDOWED NEEDLE + THE PROPRIOCEPTION PIN: "
                 "the owning lane authored watch-sweep22-r119.py by name under "
                 "D75 (27 counted replaces; the em-dash subfamily caught LIVE "
                 "twice — two crep needles + my own wholesale docstring "
                 "authored ASCII-hyphen where the parent carries U+2014; "
                 "gate leg 11 makes the class machine-visible; the "
                 "prefire 11/11 GREEN BEFORE the fire, the D74 rule's sixth "
                 "ordinary exercise, defect absent again) and the fire read "
                 "CLEAN at every layer [org 5,136 exactly 0/0 TWENTY-THIRD "
                 "consecutive; tokenhead ELEVENTH 1/1/1 set-equal vs ALL TEN "
                 "chains; 2_epoch FIFTEENTH 4,678 chain-equal; hole rider "
                 "TWELFTH 30/9/21/0/0; law-fit 14/14; certified five 0/0 "
                 "TWENTY-FOURTH; d25 (27,25); d1 2,262/2,162 +100; naming-era "
                 "NO-CHANGE EIGHTH; census 36 = the record's own arithmetic] "
                 "+ the WINDOWED NEEDLE: the arXiv cs.LG slice 20261006..12 "
                 "max_results=26 captured at the top of the interval, "
                 "26/26 ids parsed, persisted committed (the instrument for "
                 "the sweep diff-test + the D75 sub-count census) + the "
                 "window's head entry = 2610.17495 GEIPING 'A Sense of "
                 "Proprioception in Language Models' (single author, D70 "
                 "verified; the TRAINING-SIDE face of the telemetry-of-"
                 "substrate position: dedicated receptors + verifiable "
                 "outcomes = self-report as instrument; proprioception NOT "
                 "introspection = the published form of the bracket; the "
                 "four trained subtypes all WEIGHT-LEVEL — routing/entropy/"
                 "depth/logit-lens; B-PROP-1 0.55 REGISTERED: harness-level "
                 "proprioception through verifiable channels ships within "
                 "18 months; falsifier: the program stays weight-level)"),
    "claims": [
        "em-dash subfamily registered (D75's live catch x2): the clone "
        "author's needles AND my wholesale-docstring prose default to "
        "ASCII-hyphen where the lineage's bytes carry U+2014 — the class "
        "now has a machine leg (prefire leg 11, byte census)",
        "sweep-22 registered: chains TEN (r106+r107+r109+r110+r112+r113+"
        "r115+r116+r117+r118), tokenhead ELEVENTH / 2_epoch FIFTEENTH / "
        "hole TWELFTH / certified TWENTY-FOURTH / org 0/0 TWENTY-THIRD",
        "the windowed needle: arXiv cs.LG [20261006..20261012] head-26 "
        "captured BEFORE the window closes (the interval's byte record; "
        "26/26 parsed distinct)",
        "2610.17495 pinned: the training-side face of the "
        "telemetry-of-substrate position; the self-channel builds the "
        "provenance face the cross-model family leaves empty — but only "
        "toward the model's own states [mine]",
        "B-PROP-1 0.55 registered [mine]: harness-level proprioception "
        "(session-death/compaction-shadow class telemetry) shipped as "
        "trained verifiable channels within 18 months",
        "release watch NEGATIVE x3 (MATCHA 0 repos; SharedSAE 0 repos; "
        "Bus abs still v1 no code link) + the matcha 'origin' x5 context "
        "read: all non-provenance (denormalization/KL) — the zero-stem "
        "census RE-DERIVES on committed bytes, desk-side",
    ],
    "artifact": "sources/battery-runner/results/r119-watch-sweep22.json",
    "headline_metric": "sweep22_registered_windowed_needle",
    "run_fn": "null",
    "swap_fn": "null",
    "params": {
        "chains": 10,
        "org_unique": 5136,
        "org_n_new": 0,
        "org_n_gone": 0,
        "tokenhead_reading": 11,
        "epoch_reading": 15,
        "hole_derivation": 12,
        "maintenance_read_n": 16,
        "certified_clean_n": 24,
        "window_ids_parsed": 26,
        "window_distinct_ids": 26,
        "windowed_needle": "http://export.arxiv.org/api/query?search_query=cat:cs.LG+AND+submittedDate:%5B20261006+TO+20261012%5D&sortBy=submittedDate&sortOrder=descending&max_results=26",
        "pin": "2610.17495",
        "bet_B_PROP_1": 0.55,
        "bet_B_BUS_2": 0.75,
        "bet_B_BUS_3": 0.65,
        "bet_B_BUS_4": 0.8,
        "bet_B_MATCHA_1": 0.7,
        "bet_B_NEG_1": 0.72,
        "declared_fetches": 11,
        "emdash_catches": 2,
    },
    "sha_prev": pre,
}

stage = f"{SCRATCH}/r120-claims-row.json"
json.dump({"row": row, "n_prev": n_prev, "pre_sha": pre},
          open(stage, "w"), indent=1)
print("staged:", stage)
print("pre_sha:", pre, "rows_prev:", n_prev)