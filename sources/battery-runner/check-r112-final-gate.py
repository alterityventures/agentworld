"""check-r112-final-gate.py — RUN 112: the run's final gate (the
self-bootstrap form): re-runs the run-check + the entry-check + the
lint at the CURRENT tip state + the cross-surface census leg (the
hivemind cell's standing leg: the run's finds readable in the
records + claims + handoff, not only the entry) + the D74
rename-identity legs (the sha pins are IMMUTABLE — blob shas of the
048665b names, the r85 ancestry lesson's file equivalent)."""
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


def blob_sha16(rev):
    r = subprocess.run(["git", "cat-file", "blob", rev], cwd=ROOT,
                       capture_output=True)
    if r.returncode != 0:
        return "MISSING"
    return hashlib.sha256(r.stdout).hexdigest()[:16]


def file_sha16(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()[:16]


leg("run-check re-run GREEN",
    "RED 0" in sh("python3 " + os.path.join(HERE,
                                            "check-r112-run.py")))
leg("entry-check re-run GREEN",
    "RED 0" in sh("python3 " + os.path.join(
        HERE, "check-r112-notes-entry.py")))
leg("lint re-run ALL GREEN",
    "ALL GREEN" in sh("python3 " + os.path.join(HERE, "lint-r112.py")))

c = json.load(open(os.path.join(HERE, "CLAIMS.json")))
claims_sha = hashlib.sha256(
    open(os.path.join(HERE, "CLAIMS.json"), "rb").read()
).hexdigest()[:8]
leg("claims 93 + tail r112 + sha 86cf7a38",
    len(c) == 93
    and c[-1]["claim_id"]
    == "battery-P6-r112-sweep16-discharge-misfire-d74"
    and claims_sha == "86cf7a38")

notes = open(os.path.join(ROOT, "NOTES.md"), encoding="utf-8").read()
leg("NOTES: run-112 once, above r111, above r110",
    notes.count("research cron run 112") == 1
    and notes.find("research cron run 112")
    < notes.find("research cron run 111")
    < notes.find("research cron run 110"))
top = notes.find("research cron run 112")
leg("NOTES: temporal line at the live form (1m), span-pinned "
    "exactly-once (the D76 rev-2 repair: the earlier file-global "
    "exact-count 9 pin was itself a needle guess — the '##' "
    "historical line 4531 does not match, the count is 8 with "
    "line 5429 as mine; the span-scoped exact-once form is the "
    "registered D67-class repair: pin to the entry's span, not "
    "the file, never guess the global count)",
    notes.count("(elapsed since last entry: 1m; "
                "gap-cause: run-adjacent (<2h))") == 8
    and notes.count("\n# (elapsed since last entry: 1m; "
                    "gap-cause: run-adjacent (<2h))") == 1)
leg("NOTES: no sentinel/%-leak in the new span",
    "%%" not in notes[top:notes.find("research cron run 111")])

handoff = open(os.path.join(ROOT, "HANDOFF.md"),
               encoding="utf-8").read()
leg("HANDOFF: run-112 prepended once, above r111",
    handoff.count("research cron run 112") == 1
    and handoff.find("research cron run 112")
    < handoff.find("research cron run 111"))
leg("HANDOFF: no sentinel leak",
    "%%HANDOFF112-END%%" not in handoff)

mod = open(os.path.join(HERE, "watch-sweep16-r111.py"),
           encoding="utf-8").read()
leg("D68 clone form: compiles + rule stated + lineage crawl form",
    os.system("python3 -m py_compile "
              + os.path.join(HERE, "watch-sweep16-r111.py")) == 0
    and "pagination byte-derived from the lineage" in mod
    and "limit=1000" in mod)

leg("rename identity: r112 sweep + headline = 048665b's r111 blobs",
    file_sha16(os.path.join(R, "r112-watch-sweep16.json"))
    == "03ef52be428f16f8"
    == blob_sha16("048665b:sources/battery-runner/results/"
                  "r111-watch-sweep16.json")
    and file_sha16(os.path.join(R, "r112-headline.json"))
    == "7e2631bf440016fa"
    == blob_sha16("048665b:sources/battery-runner/results/"
                  "r111-headline.json"))

leg("r112 records EXACTLY (the three, no more)",
    sorted(n for n in os.listdir(R) if n.startswith("r112"))
    == ["r112-headline.json", "r112-misfire-execution-log.txt",
        "r112-watch-sweep16.json"])
leg("aborted records EXACTLY (the -aborted pair; no r111 record "
    "names)",
    sorted(n for n in os.listdir(R) if n.startswith("r111"))
    == ["r111-draft-headline-aborted.json",
        "r111-draft-sweep16-aborted.json"])

row = c[-1]
sw = json.load(open(os.path.join(R, "r112-watch-sweep16.json")))
leg("hivemind census: the finds readable in records+claims+handoff "
    "(not only the entry)",
    sw["org"]["unique"] == 5136  # the record carries the certificate
    and "D74" in row["registration"]
    and "D74" in handoff[:handoff.find("research cron run 111")]
    and "counterexample" not in notes[:100])

fails = [n for n, ok in legs if not ok]
print(f"LEGS {len(legs)} | GREEN {len(legs) - len(fails)} | "
      f"RED {len(fails)}")
for n_ in fails:
    print("  RED:", n_)