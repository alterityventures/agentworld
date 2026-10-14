"""check-r111-final-gate.py — RUN 111: the run's final gate (the
self-bootstrap form): re-runs the run-check + the entry-check + the
lint at the CURRENT tip state + the cross-surface census leg (the
hivemind cell's standing leg: the run's finds readable in the records
+ claims + pin, not only the entry)."""
import hashlib
import json
import os
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
R = os.path.join(HERE, "results")
SWBASE = os.path.join(HERE, "..", "harness-probe", "sweep-2026-10")
legs = []


def leg(name, cond):
    legs.append((name, bool(cond)))


def sh(cmd):
    return subprocess.run(cmd, shell=True, capture_output=True,
                          text=True, cwd=ROOT).stdout.strip()


leg("run-check re-run GREEN",
    "RED 0" in sh("python3 " + os.path.join(HERE,
                                            "check-r111-run.py")))
leg("entry-check re-run GREEN",
    "RED 0" in sh("python3 " + os.path.join(
        HERE, "check-r111-notes-entry.py")))
leg("lint re-run ALL GREEN",
    "ALL GREEN" in sh("python3 " + os.path.join(HERE, "lint-r111.py")))

c = json.load(open(os.path.join(HERE, "CLAIMS.json")))
claims_sha = hashlib.sha256(
    open(os.path.join(HERE, "CLAIMS.json"), "rb").read()
).hexdigest()[:8]
leg("claims 92 + tail r111 + sha ea-chain",
    len(c) == 92
    and c[-1]["claim_id"] == "battery-P6-r111-bus-fullread-sweep16-abort"
    and claims_sha == "eebe4c6f")

notes = open(os.path.join(ROOT, "NOTES.md"), encoding="utf-8").read()
leg("NOTES: run-111 once, above r110, above r109",
    notes.count("research cron run 111") == 1
    and notes.find("research cron run 111")
    < notes.find("research cron run 110")
    < notes.find("research cron run 109"))
entry_top = notes.find("research cron run 111")
leg("NOTES: temporal line at the live form (1h 14m)",
    notes.count("## (elapsed since last entry: 1h 14m; "
                "gap-cause: run-adjacent (<2h))") == 1)
leg("NOTES: no sentinel/%-leak in the new span",
    "%%" not in notes[entry_top:notes.find("research cron run 110")])

handoff = open(os.path.join(ROOT, "HANDOFF.md"),
               encoding="utf-8").read()
leg("HANDOFF: run-111 prepended once, above r110",
    handoff.count("research cron run 111") == 1
    and handoff.find("research cron run 111")
    < handoff.find("research cron run 110"))
leg("HANDOFF: no sentinel leak",
    "%%HANDOFF111-END%%" not in handoff)

mod = open(os.path.join(HERE, "watch-sweep16-r111.py"),
           encoding="utf-8").read()
leg("D68 clone form: compiles + rule stated + lineage crawl form",
    os.system("python3 -m py_compile "
              + os.path.join(HERE, "watch-sweep16-r111.py")) == 0
    and "pagination byte-derived from the lineage" in mod
    and "limit=1000" in mod)

ART = ["2608.09521-v1.pdf", "2608.09521-clean.txt",
       "2608.09521-pdf-clean.txt", "pin-2608.09521.md",
       "bus-readme-snapshot.md", "bus-repo-tree.json",
       "bus-uab-tree.json", "bus-scripts-tree.json"]
pdf_sha = hashlib.sha256(
    open(os.path.join(SWBASE, "2608.09521-v1.pdf"), "rb").read()
).hexdigest()[:16]
leg("Bus artifacts 8/8 on disk + PDF sha",
    all(os.path.exists(os.path.join(SWBASE, a)) for a in ART)
    and pdf_sha == "3c3fdb26a34df504")

leg("aborted records EXACTLY (the -aborted form; no record names)",
    sorted(n for n in os.listdir(R) if n.startswith("r111"))
    == ["r111-draft-headline-aborted.json",
        "r111-draft-sweep16-aborted.json"]
    and os.path.exists(os.path.join(HERE, "probe-draft-r111.py")))

row = c[-1]
sw = json.load(open(os.path.join(R, "r111-draft-sweep16-aborted.json")))
pin = open(os.path.join(SWBASE, "pin-2608.09521.md"),
           encoding="utf-8").read()
leg("hivemind census: the finds readable in records+claims+pin "
    "(not only the entry)",
    sw["org"]["unique"] == 2000  # the record carries the signature
    and "YONSEI" in row["registration"]
    and "B-BUS-1" in pin
    and "counterexample" not in notes[:100])

fails = [n for n, ok in legs if not ok]
print(f"LEGS {len(legs)} | GREEN {len(legs) - len(fails)} | "
      f"RED {len(fails)}")
for n_ in fails:
    print("  RED:", n_)