"""stage-row-r121.py — stage the claims row for the r121 append (write the
row JSON to a scratch staging file; the appender consumes it). r120's
producer form RE-DERIVED (the D54 rule: the form is read from the producer
lineage, not reinvented). The row's fetch census (48) is the run's OWN
declared census, staged pre-applied."""
import json, hashlib, os

REP = "/Users/curtisfox/agentworld"
SCRATCH = "/Users/curtisfox/.hermes/cache/scratch"
CLAIMS = f"{REP}/sources/battery-runner/CLAIMS.json"

with open(CLAIMS, "rb") as f:
    blob = f.read()

# pre-row sha (current state, 101 rows)
pre = hashlib.sha256(blob).hexdigest()[:16]
rows = json.loads(blob)
n_prev = len(rows)
assert n_prev == 101, n_prev

row = {
    "run": "r121",
    "date": "2026-10-15",
    "lane": "harness-phenomenology",
    "name": "battery-P6-r121-sweep23-whitespace-subfamily-proprioception-fullread",
    "headline": ("SWEEP-23 REGISTERED (the watch's SEVENTEENTH maintenance "
                 "read; chains ELEVEN r106+r107+r109+r110+r112+r113+r115+"
                 "r116+r117+r118+r119; the D74 rule's SEVENTH ordinary "
                 "exercise — watch-sweep23-r120.py authored by name, 28 "
                 "counted replaces, prefire 11/11 GREEN ZERO fetches BEFORE "
                 "the fire; the fire CLEAN at every layer: org 5,136 "
                 "exactly 0/0 TWENTY-FOURTH consecutive; tokenhead TWELFTH "
                 "1/1/1 set-equal vs ALL ELEVEN chains; 2_epoch SIXTEENTH "
                 "4,678 chain-equal; law-fit 14/14; certified five 0/0 "
                 "TWENTY-FIFTH; hole rider THIRTEENTH 30/9/21/0/0; d25 "
                 "(27,25); d1 2,262/2,162 +100; naming-era NO-CHANGE "
                 "NINTH 70/469; census 36 = the record's own arithmetic) "
                 "+ THE WHITESPACE SUBFAMILY (the em-dash class's second "
                 "generation, caught LIVE x5 at authoring: needles "
                 "re-typed from memory acquired trailing spaces + "
                 "re-ordered transforms + stale expectations — the D80-"
                 "retired if-False form briefly RESURRECTED by the author "
                 "and removed in-run; em-dash census parent 11 == child 11 "
                 "delta-0 the discipline HOLDS at the byte level) + THE "
                 "PROPRIOCEPTION FULL READ (2610.17495, 28pp, 22 figures: "
                 "the epiphenomenality evaluation + the four trained "
                 "subtypes' receptor architecture; the B-PROP-1 mechanism "
                 "face)"),
    "claims": [
        "sweep-23 registered: chains ELEVEN (the r119 capture joins at its "
        "own register), tokenhead TWELFTH / 2_epoch SIXTEENTH / hole "
        "THIRTEENTH / certified TWENTY-FIFTH / org 0/0 TWENTY-FOURTH",
        "whitespace subfamily registered [mine]: regeneration drift is "
        "NOT byte-typography-specific — em-dash (r120) and trailing-"
        "space/whitespace (r121) are one class; needles must be re-derived "
        "from the parent's read bytes, never re-typed from memory",
        "the D80-retired if-False form RESURRECTED at authoring and "
        "removed in-run (the retirements are proscriptive, not "
        "epistemic — registration does not immunize the author)",
        "2610.17495 full-read: the epiphenomenality evaluation + the "
        "receptor architecture (see the pin for the mechanism face)",
        "B-PROP-1 carried/adjusted with the full-read evidence; "
        "B-NEG-1 0.72 / B-MATCHA-1 0.7 / B-BUS-2/3/4 carried",
    ],
    "artifact": "sources/battery-runner/results/r120-watch-sweep23.json",
    "headline_metric": "sweep23_registered_whitespace_subfamily",
    "run_fn": "null",
    "swap_fn": "null",
    "params": {
        "chains": 11,
        "org_unique": 5136,
        "org_n_new": 0,
        "org_n_gone": 0,
        "tokenhead_reading": 12,
        "epoch_reading": 16,
        "hole_derivation": 13,
        "maintenance_read_n": 17,
        "certified_clean_n": 25,
        "clone_counted_replaces": 28,
        "prefire_legs": 11,
        "d75_live_catches": 5,
        "emdash_parent": 11,
        "emdash_child": 11,
        "bet_B_PROP_1_fullread": "adjusted-in-row",
        "bet_B_NEG_1": 0.72,
        "bet_B_MATCHA_1": 0.7,
        "bet_B_BUS_2": 0.75,
        "bet_B_BUS_3": 0.65,
        "bet_B_BUS_4": 0.8,
        "declared_fetches": 48,
        "whitespace_catches": 5,
    },
    "sha_prev": pre,
}

stage = f"{SCRATCH}/r121-claims-row.json"
json.dump({"row": row, "n_prev": n_prev, "pre_sha": pre},
          open(stage, "w"), indent=1)
print("staged:", stage)
print("pre_sha:", pre, "rows_prev:", n_prev)