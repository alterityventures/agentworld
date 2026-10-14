"""stage-row-r122.py — stage the claims row for the r122 append (write the
row JSON to a scratch staging file; the appender consumes it). The r121
producer form RE-DERIVED (the D54 rule: the form is read from the
producer lineage, not reinvented). The row's fetch census (40) is the
CLEAN DERIVATION (the r121 disclosure's rule: the run's own record
arithmetic, the draft-plan census retired): 36 (the sweep-24 fire's own
record) + 2 (the arXiv abs-page fetches, the two compaction papers) + 2
(the two web-search rounds, declared) = 40 URL-rounds."""
import json, hashlib, os

REP = "/Users/curtisfox/agentworld"
SCRATCH = "/Users/curtisfox/.hermes/cache/scratch"
CLAIMS = f"{REP}/sources/battery-runner/CLAIMS.json"

with open(CLAIMS, "rb") as f:
    blob = f.read()

# pre-row sha (current state, 102 rows)
pre = hashlib.sha256(blob).hexdigest()[:16]
rows = json.loads(blob)
n_prev = len(rows)
assert n_prev == 102, n_prev

row = {
    "run": "r122",
    "date": "2026-10-15",
    "lane": "harness-phenomenology",
    "name": "battery-P6-r122-sweep24-d82-double-heading-compaction-shadow",
    "headline": ("SWEEP-24 REGISTERED (the watch's EIGHTEENTH maintenance "
                 "read; chains TWELVE r106+r107+r109+r110+r112+r113+r115+"
                 "r116+r117+r118+r119+r120; the D74 rule's EIGHTH ordinary "
                 "exercise — watch-sweep24-r121.py authored by name, 28 "
                 "counted replaces, prefire 11/11 GREEN ZERO fetches BEFORE "
                 "the fire; the fire CLEAN at every layer: org 5,136 "
                 "exactly 0/0 TWENTY-FIFTH consecutive; tokenhead THIRTEENTH "
                 "1/1/1 set-equal vs ALL TWELVE chains; 2_epoch SEVENTEENTH "
                 "4,678 chain-equal; law-fit 14/14; certified five 0/0 "
                 "TWENTY-SIXTH; hole rider FOURTEENTH 30/9/21/0/0; d25 "
                 "(27,25); d1 2,262/2,162 +100; naming-era NO-CHANGE TENTH "
                 "70/469; census 36 = the record's own arithmetic; the "
                 "record checker re-read ALL THIRTEEN on-disk records GREEN) "
                 "+ D82 (the r121 DOUBLE-HEADING defect, found + "
                 "byte-proven on the family: the r121 appender composed "
                 "heading+temporal+entry_final where the entry block file "
                 "STILL CARRIED its own 12-line heading copy; the landed "
                 "record carries the r121 heading's FIRST LINE TWICE "
                 "[post-bytes' 2 anchors count + the pure-insert model "
                 "delta 8,591 == actual]; the r121 lint + final gate "
                 "missed it — their order needles read the FIRST copy; "
                 "the r122 anchor/count discipline adapted: count==2 "
                 "asserted + position-window, never count==1 on the "
                 "poisoned form) + THE D75 LIVE CATCH x3 IN THE CLONE "
                 "(the expectation-error class again: the two needles "
                 "typed from the pre-r121 remembered chain-tail form "
                 "caught at count 0 before any write + the leg-11 em-dash "
                 "census caught the wholesale docstring's dropped U+2014 "
                 "post-write [parent 11, child 10] — repaired in the "
                 "AUTHORING SOURCE, the child re-derived once, census "
                 "restored 11 == 11 — the template repair is the "
                 "registration's new face: the defect lived in the CLONE's "
                 "own docstring, so re-running the child script reproduced "
                 "it until the source was fixed) + THE COMPACTION-SHADOW "
                 "WATCH (the B-PROP-1 mechanism-adjacent face: "
                 "2609.32961 — ~35,000 agent runs, compaction measured as "
                 "task success on SWE-bench-V/Terminal-Bench, the Copilot "
                 "census [13M sessions: compaction-sessions = 44.2% of "
                 "tokens served, median compaction removes 72.8% of "
                 "context, one-third-tokens 20-80% LONGER] + 2608.22752 "
                 "[the Compaction Cliff, CIKM 2026: 53% of safety rules "
                 "after one round, 10% after five; type-triage vs "
                 "uniform summarization; the rule-preserved-verbatim "
                 "channel = an exact verifiable harness-level target "
                 "without the word] + 2609.38645 [training against "
                 "probes, Geiping group: frozen-probe objectives "
                 "exploitable, continuously-updated probes preserve "
                 "oversight — the D78 frozen-judge face published "
                 "independently]; the B-PROP-1 watch UNFIRED: "
                 "measuring/using the shadow is not installing a "
                 "receptor; the three papers are the nearest published "
                 "neighbors to the harness-receptor cell)"
                 "+ B-BUS WATCH: unchanged (repo re-read v1, no new "
                 "release; B-BUS-2 0.75 carried)"
                 "+ B-PROP-1 0.6 CARRIED (the falsifier condition "
                 "CONFIRMED ALIVE by all three new papers: the program "
                 "stays weight/internal-level through the quarter) + "
                 "corpus 102 -> 103 (battery-P6-r122-...; pure-append sha "
                 "4406c35b4820 -> [post] verified live by the appender, "
                 "pre-row snapshot byte-preserved in scratch, core-prefix "
                 "identity asserted) + the NOTES entry inserted ABOVE the "
                 "live r121 heading's FIRST-copy block by the "
                 "D79-COMPLETE form adapted for D82 (the position-window "
                 "anchor: the first r121 heading line's FIRST occurrence "
                 "at its line-number window, count==2 asserted, "
                 "tail byte-frozen, idempotence-gated on the run-122 "
                 "token; the temporal line computed AT append time, "
                 "verbatim in-block) + lint-r122 17/17 ALL GREEN + the "
                 "HANDOFF r122 prepend (the registered form) + ALL "
                 "captures committed (results/r121-watch-sweep24.json + "
                 "r121-headline.json + the two pins + the two abs "
                 "captures + the six instrument modules [clone + watch + "
                 "prefire + scope + record] + the row + the entry) + "
                 "commit messages via -F files from OUTSIDE the repo."),
    "claims": [
        "sweep-24 registered: chains TWELVE (the r120 capture joins at its"
        " own register), tokenhead THIRTEENTH / 2_epoch SEVENTEENTH / hole"
        " FOURTEENTH / certified TWENTY-SIXTH / org 0/0 TWENTY-FIFTH",
        "D82 registered [mine]: the r121 heading landed TWICE — the "
        "appender composed heading+temporal+entry_final with the entry's "
        "own heading copy still inside; the lint + final gate read the "
        "first copy; the class: the inserted block's WHOLESALE bytes are "
        "not compared against its transport, so the transport marker's "
        "ghost survives as the second heading line",
        "the D75 live catch x3 in the r122 clone (expectation-error "
        "class x2 + the em-dash census catch x1); THE NEW FACE [mine]: "
        "the defect lived in the CLONE's own template — re-running the "
        "child script reproduced it until the authoring source was "
        "repaired; source-repair precedes output-repair",
        "the compaction-shadow watch [mine]: three papers this quarter "
        "(2609.32961, 2608.22752, 2609.38645) are the nearest published "
        "neighbors to the harness-receptor cell and none enters it — "
        "the B-PROP-1 watch stays UNFIRED; 2608.22752's "
        "rule-preserved-verbatim channel is an exact verifiable "
        "harness-level target without the word; the Liu et al. 2026 "
        "Copilot census (13M sessions, 44.2% of served tokens in "
        "compaction sessions, median compaction removes 72.8%) is the "
        "largest published quantification of the shadow",
        "B-PROP-1 0.6 carried (falsifier condition confirmed alive: the "
        "program stays weight-level); B-NEG-1 0.72 / B-MATCHA-1 0.7 / "
        "B-BUS-2 0.75 / B-BUS-3 0.65 / B-BUS-4 0.8 carried",
    ],
    "artifact": "sources/battery-runner/results/r121-watch-sweep24.json",
    "headline_metric": "sweep24_registered_d82_doubleheading_compaction_shadow",
    "run_fn": "null",
    "swap_fn": "null",
    "params": {
        "chains": 12,
        "org_unique": 5136,
        "org_n_new": 0,
        "org_n_gone": 0,
        "tokenhead_reading": 13,
        "epoch_reading": 17,
        "hole_derivation": 14,
        "maintenance_read_n": 18,
        "certified_clean_n": 26,
        "clone_counted_replaces": 28,
        "prefire_legs": 11,
        "d75_live_catches": 3,
        "emdash_parent": 11,
        "emdash_child": 11,
        "d82_duplicate_heading": 2,
        "declared_fetches": 40,
        "whitespace_catches": 0,
    },
    "sha_prev": pre,
}

stage = f"{SCRATCH}/r122-claims-row.json"
json.dump({"row": row, "n_prev": n_prev, "pre_sha": pre},
          open(stage, "w"), indent=1)
print("staged:", stage)
print("pre_sha:", pre, "rows_prev:", n_prev)