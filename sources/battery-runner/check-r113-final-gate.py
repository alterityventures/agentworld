"""check-r113-final-gate.py — RUN 113: the run's final gate (the
self-bootstrap form): re-runs the run-check + the entry-check + the
lint at the CURRENT tip state + the cross-surface census leg (the
hivemind cell's standing leg).
REV-1'S OWN DEFECT = D78 [the gate's author, disclosed]: the first
draft carried a 'PRIOR GATES STILL HOLD' leg that re-ran the r112
final gate WHOLESALE and read its exit — this leg is mis-formed BY
CONSTRUCTION: the r112 instruments are RUN-STATE witnesses (its
run-check pins claims==93 + tail positions, its final gate pins the
claims sha 86cf7a38 — all TRUE AT ITS TIP, FALSE AT EVERY LATER TIP
BY DESIGN, because the corpus grows). Diagnosis BEFORE the commit:
the r112 run-check re-run at this tip read RED 2 — and BOTH REDs are
the arithmetic working (the corpus grew; the r112 row moved inward;
its pins fired exactly as registered). THE REGISTERED FORM: a final
gate is an instrument of its RUN, not of the REPO; cross-run
continuity is carried not by re-running old gates but by the NEW
run's checks RE-DERIVING the same invariants from the new record
(the r113 run-check's 31 legs do exactly this: the r112 surfaces
byte-frozen-verified, the chains re-extended, the claims chain
re-read tail-through-tail-2). This gate therefore re-asserts the
TIP-SAFE CONTENT subset of the r112 state (the surfaces intact +
the row mid-chain) and names the run-scoped class for every future
gate author."""
import hashlib
import json
import os
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
R = os.path.join(HERE, "results")
legs = []


def leg(name, cond):
    legs.append((name, bool(cond)))


def sh(cmd):
    return subprocess.run(cmd, shell=True, capture_output=True,
                          text=True, cwd=HERE).stdout.strip()


leg("run-check re-run GREEN",
    "RED 0" in sh("python3 " + os.path.join(HERE,
                                            "check-r113-run.py")))
leg("entry-check re-run GREEN",
    "RED 0" in sh("python3 " + os.path.join(
        HERE, "check-r113-notes-entry.py")))
leg("lint re-run ALL GREEN",
    "ALL GREEN" in sh("python3 " + os.path.join(HERE, "lint-r113.py")))
leg("D78 the tip-translation leg (the r112 run-state instruments "
    "are run-scoped BY DESIGN; the tip-safe subset re-asserted here: "
    "its surfaces intact + its row mid-chain)",
    json.load(open(os.path.join(R, "r112-watch-sweep16.json")))
    ["org"]["unique"] == 5136
    and json.load(open(os.path.join(HERE, "CLAIMS.json")))[-2]
    ["claim_id"] == "battery-P6-r112-sweep16-discharge-misfire-d74")

c = json.load(open(os.path.join(HERE, "CLAIMS.json")))
claims_sha = hashlib.sha256(
    open(os.path.join(HERE, "CLAIMS.json"), "rb").read()
).hexdigest()[:8]
leg("claims 94 + tail r113 + sha 7c86541f",
    len(c) == 94
    and c[-1]["claim_id"]
    == "battery-P6-r113-sweep17-d74-ordinary-exercise"
    and claims_sha == "7c86541f")

notes = open(os.path.join(ROOT, "NOTES.md"), encoding="utf-8").read()
leg("NOTES: run-113 once, above r112, above r111",
    notes.count("research cron run 113") == 1
    and notes.find("research cron run 113")
    < notes.find("research cron run 112")
    < notes.find("research cron run 111"))
top = notes.find("research cron run 113")
leg("NOTES: temporal line at the live form (1h 6m), span-pinned "
    "exactly-once (the D67-class span-scoped form)",
    notes.count("(elapsed since last entry: 1h 6m; "
                "gap-cause: run-adjacent (<2h))") == 1
    and notes.find("(elapsed since last entry: 1h 6m; "
                   "gap-cause: run-adjacent (<2h))") > top - 4000
    and notes.find("(elapsed since last entry: 1h 6m; "
                   "gap-cause: run-adjacent (<2h))") < top + 4000)
leg("NOTES: no sentinel/%-leak in the new span (any form)",
    "%%" not in notes[top:notes.find("research cron run 112")]
    and "RUN113-END" not in notes[top:notes.find(
        "research cron run 112")])

handoff = open(os.path.join(ROOT, "HANDOFF.md"), encoding="utf-8").read()
leg("HANDOFF: run-113 prepended once, above r112",
    handoff.count("research cron run 113") == 1
    and handoff.find("research cron run 113")
    < handoff.find("research cron run 112"))
leg("HANDOFF: no sentinel leak (any form)",
    "%%HANDOFF113-END%%" not in handoff
    and "HANDOFF113-END" not in handoff)

mod = open(os.path.join(HERE, "watch-sweep17-r113.py"),
           encoding="utf-8").read()
leg("D68 clone form: compiles + rule stated + lineage crawl form",
    os.system("python3 -m py_compile "
              + os.path.join(HERE, "watch-sweep17-r113.py")) == 0
    and "pagination byte-derived from the lineage" in mod
    and "limit=1000" in mod
    and "D74 ORDINARY EXERCISE" in mod)

leg("r113 records EXACTLY (the two, no more)",
    sorted(n for n in os.listdir(R) if n.startswith("r113"))
    == ["r113-headline.json", "r113-watch-sweep17.json"])
leg("prior surfaces intact (r112 three + aborted pair)",
    sorted(n for n in os.listdir(R) if n.startswith("r112"))
    == ["r112-headline.json", "r112-misfire-execution-log.txt",
        "r112-watch-sweep16.json"]
    and sorted(n for n in os.listdir(R) if n.startswith("r111"))
    == ["r111-draft-headline-aborted.json",
        "r111-draft-sweep16-aborted.json"])

row = c[-1]
sw = json.load(open(os.path.join(R, "r113-watch-sweep17.json")))
leg("hivemind census: the finds readable in records+claims+handoff "
    "(not only the entry)",
    sw["org"]["unique"] == 5136
    and "D74" in row["registration"]
    and "D74" in handoff[:handoff.find("research cron run 112")]
    and "counterexample" not in notes[:100])

fails = [n for n, ok in legs if not ok]
print(f"LEGS {len(legs)} | GREEN {len(legs) - len(fails)} | "
      f"RED {len(fails)}")
for n_ in fails:
    print("  RED:", n_)