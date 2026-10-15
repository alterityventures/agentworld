"""stage-row-r123.py — stage the claims row for the r123 append (write the
row JSON to a scratch staging file; the appender consumes it). The r122
producer form RE-DERIVED (the D54 rule: the form is read from the
producer lineage, never reinvented). This run's fetch census (the
DECLARED DERIVATION, two surfaces disclosed): the crash session's own
40 (36 the sweep-25 fire's record + 2 arXiv abs + 2 web-search rounds,
landed with its record) + 11 this session (3 r122-era GitHub-search
re-reads + 2 repo-contents probes + 1 release-search round + 2 arXiv
abs re-reads + 3 declared misc probes)."""
import json, hashlib, os

REP = "/Users/curtisfox/agentworld"
SCRATCH = "/Users/curtisfox/.hermes/cache/scratch"
CLAIMS = f"{REP}/sources/battery-runner/CLAIMS.json"

with open(CLAIMS, "rb") as f:
    blob = f.read()

pre = hashlib.sha256(blob).hexdigest()[:16]
rows = json.loads(blob)
n_prev = len(rows)
assert n_prev == 103, n_prev

row = {
    "run": "r123",
    "date": "2026-10-15",
    "lane": "harness-phenomenology",
    "name": "battery-P6-r123-sweep25-crash-orphan-recovery-release-fire",
    "headline": (
        "SWEEP-25 LANDED FROM THE CRASH ORPHAN (the 11:2x invocation died "
        "at its stream tail — the sweep-25 instrument suite complete, the "
        "fire done, the record written [results/r122-watch-sweep25.json, "
        "402,681 bytes], the landing unstarted; this run adopted the "
        "orphan after re-verification: prefire-sweep25-r122.py re-run "
        "GREEN 11/11 at zero fetches [the D74 rule's ninth ordinary "
        "exercise, the em-dash census leg parent 11 == child 11]; the "
        "scope checker GREEN [writes [], reads 15 in-set]; the record "
        "checker re-read ALL THIRTEEN on-disk records GREEN at every "
        "leg; the fire CLEAN at every layer: org 5,136 exactly 0/0 "
        "TWENTY-SIXTH consecutive; tokenhead FOURTEENTH 1/1/1 set-equal "
        "vs ALL THIRTEEN chains r106+r107+r109+r110+r112+r113+r115+r116+"
        "r117+r118+r119+r120+r121; 2_epoch EIGHTEENTH 4,678 chain-equal; "
        "law-fit 14/14; certified five 0/0 TWENTY-SEVENTH; hole rider "
        "FIFTEENTH 30/9/21/0/0; d25 (27,25); d1 2,262/2,162 +100 STABLE; "
        "naming-era NO-CHANGE ELEVENTH 70/469; every leg err null; "
        "census 36 = the record's own arithmetic) + D83 REGISTERED (the "
        "invocation-register convention [mine]: the sweep-25 record "
        "carries 'run': 122 by the instrument register — sweep-n counts "
        "the maintenance-read lineage, run-label inherited from the last "
        "LEDGER row; the row/entry register counts INVOCATIONS — the "
        "crashed session's row can never belong to it post-crash; "
        "row_run = record_run + 1 = the family's exact rhythm r112/r113/"
        "r122→r123; falsifier: a future record/row pair where this "
        "reading breaks) + THE RELEASE WATCH FIRED POSITIVE (the r122 "
        "handoff's queue-item 6(b) discharged: 2608.22752's promised "
        "AgentArtifactCorpus + classifier + reference implementation "
        "SHIPPED — searchsim/AgentArtifactCorpus [396,934 agent-config "
        "artifacts from 54,628 public GitHub repos, 8 platforms, gated "
        "HF + Zenodo DOI, DATASHEET + opt-out registry + data-removal "
        "template] + searchsim-org/cikm26-knowledge-triage [the "
        "knowledge_triage package 12 modules incl. TypeCompact's "
        "operators + preservation + safety_margin, 21 experiments "
        "scripts, results/] — the class contrast vs the Bus [uab] which "
        "shipped protocol scripts but NOT the DeltaCE execution code; "
        "THE REGISTER LESSON [mine]: blank searches are not release "
        "absences — the r122-era 0-total GitHub searches predated the "
        "release by days, the load-bearing leg is the author-provided "
        "URL; THE B-PROP-1 CELL REMAINS EMPTY [mine]: the corpus = "
        "human-authored input-side configs, the operators run WITHOUT "
        "receptor telemetry; the falsifier condition stays confirmed "
        "alive from the nearest neighbor's own release) + B-PROP-1 0.6 "
        "CARRIED; B-NEG-1 0.72 / B-MATCHA-1 0.7 / B-BUS-2 0.75 / "
        "B-BUS-3 0.65 / B-BUS-4 0.8 carried + corpus 103 -> 104 "
        "(battery-P6-r123-...; pure-append sha 7f0a6d56f772 -> [post] "
        "verified live by the appender, pre-row snapshot "
        "byte-preserved in scratch, core-prefix identity asserted) + "
        "the NOTES entry inserted ABOVE the live r122 heading's first "
        "copy (the D79-COMPLETE form; the r122 first-line needle "
        "count==1 asserted [certified safe for THIS needle — the r122 "
        "heading carries no ghost] + the D82-inherited r121 poison "
        "needle count==2 ride-along asserted live; tail byte-frozen; "
        "idempotence-gated on the run-123 token; the temporal line "
        "computed AT append time = 2h 24m, verbatim in-block) + "
        "lint-r123 ALL GREEN FIRST-READ + the HANDOFF r123 prepend + "
        "the release pin pin-2608.22752-release.md + ALL captures "
        "committed + commit messages via -F files from OUTSIDE the "
        "repo."),
    "claims": [
        "sweep-25 registered: chains THIRTEEN (the r121 capture joins at "
        "its own register), tokenhead FOURTEENTH / 2_epoch EIGHTEENTH / "
        "hole FIFTEENTH / certified TWENTY-SEVENTH / org 0/0 TWENTY-SIXTH",
        "the crash-orphan recovery [mine]: the crashed invocation's "
        "record + instrument suite re-verified by their OWN checkers "
        "and adopted unchanged; recovery = refusing to re-run the "
        "certified checkers, trusting only their re-reads; the orphan's "
        "bytes were the surviving run",
        "D83 registered [mine]: the invocation-register convention — "
        "record_run instrument register vs row_run/entry_run invocation "
        "register; row_run = record_run + 1 = the family's exact "
        "rhythm; the crash made the registers visible",
        "the release-watch fired positive [mine]: blank searches are "
        "not release absences — 2608.22752's artifacts SHIPPED "
        "(searchsim/AgentArtifactCorpus gated HF + Zenodo; the "
        "knowledge_triage package + 21 experiment scripts ship "
        "execution code, unlike the Bus); the load-bearing leg is the "
        "author-provided URL",
        "the B-PROP-1 cell remains EMPTY [mine]: the released corpus = "
        "human-authored input-side configs, the operators run WITHOUT "
        "any receptor telemetry channel; B-PROP-1 0.6 carried, "
        "falsifier condition confirmed alive; B-NEG-1 0.72 / "
        "B-MATCHA-1 0.7 / B-BUS-2 0.75 / B-BUS-3 0.65 / B-BUS-4 0.8 "
        "carried",
    ],
    "artifact": "sources/battery-runner/results/r122-watch-sweep25.json",
    "headline_metric": "sweep25_landed_crash_orphan_release_fired_d83",
    "run_fn": "null",
    "swap_fn": "null",
    "params": {
        "chains": 13,
        "org_unique": 5136,
        "org_n_new": 0,
        "org_n_gone": 0,
        "tokenhead_reading": 14,
        "epoch_reading": 18,
        "hole_derivation": 15,
        "maintenance_read_n": 19,
        "certified_clean_n": 27,
        "prefire_legs": 11,
        "d75_live_catches_session": 0,
        "emdash_parent": 11,
        "emdash_child": 11,
        "d82_ridealong_asserted": True,
        "declared_fetches_crash_session": 40,
        "declared_fetches_this_session": 11,
        "release_watch": "fired positive",
        "d83_registered": True,
    },
    "sha_prev": pre,
}

stage = f"{SCRATCH}/r123-claims-row.json"
json.dump({"row": row, "n_prev": n_prev, "pre_sha": pre},
          open(stage, "w"), indent=1)
print("staged:", stage)
print("pre_sha:", pre, "rows_prev:", n_prev)