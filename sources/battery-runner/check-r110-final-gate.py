"""check-r110-final-gate.py — RUN 110: the final gate (the
self-bootstrap form) at the committed tip: re-compiles the r110
instruments, re-reads the run-check + entry-check + lint verdicts,
verifies the NOTES + HANDOFF structure at the live tip, and carries
the cross-surface census leg (the hivemind cell's standing gate
leg)."""
import json
import os
import py_compile
import re
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(HERE, "results")
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
legs = []


def leg(name, cond):
    legs.append((name, bool(cond)))


INSTRUMENTS = [
    "watch-sweep15-r110.py", "append-claims-r110.py",
    "append-notes-r110.py", "prepend-handoff-r110.py",
    "check-r110-run.py", "check-r110-notes-entry.py",
    "lint-r110.py", "read-claims-tail-r110.py",
    "../harness-probe/extract-uav-r110.py",
    "../harness-probe/sweep-2026-10/read-abs-interface-r110.py",
    "../harness-probe/sweep-2026-10/read-abs-pair-r110.py",
    "../harness-probe/sweep-2026-10/read-abs-34033-r110.py",
    "../harness-probe/sweep-2026-10/read-abs-09521-r110.py",
]
ok = True
for f in INSTRUMENTS:
    p = os.path.normpath(os.path.join(HERE, f))
    if not os.path.exists(p):
        ok = False
        continue
    try:
        py_compile.compile(p, doraise=True)
    except Exception:
        ok = False
leg(f"all {len(INSTRUMENTS)} r110 instruments compile", ok)

rc = subprocess.run(["python3", os.path.join(HERE,
                                            "check-r110-run.py")],
                    capture_output=True, text=True)
leg("run-check 23/23", "LEGS 23 | GREEN 23 | RED 0" in rc.stdout)
ec = subprocess.run(["python3", os.path.join(HERE,
                     "check-r110-notes-entry.py")],
                    capture_output=True, text=True)
leg("entry-check 15/15", "LEGS 15 | GREEN 15 | RED 0" in ec.stdout)
li = subprocess.run(["python3", os.path.join(HERE, "lint-r110.py")],
                    capture_output=True, text=True)
leg("lint ALL GREEN", "LINT VERDICT: ALL GREEN" in li.stdout)

sw = json.load(open(os.path.join(R, "r110-watch-sweep15.json")))
c = json.load(open(os.path.join(HERE, "CLAIMS.json")))
leg("claims 91 + census 36 + tail is the r110 row",
    len(c) == 91
    and c[-1]["params"]["fetch_census"] == 36
    and c[-1]["claim_id"]
    == "battery-P6-r110-sweep15-uav-reread-interface-census"
    and sw["fetch_census"]["total"] == 36)
leg("certificate state in-record (4th reading + both faces)",
    sw["tokenhead_certificate_holds"] is True
    and sw["epoch_chain_equal"] is True
    and sw["naming_era_live"]["verdict"] == "NO-CHANGE upstream"
    and sw["org"]["unique"] == 5136)

notes = open(os.path.join(ROOT, "NOTES.md"), encoding="utf-8").read()
leg("NOTES r110 above r109, once each",
    notes.count("research cron run 110") == 1
    and notes.find("research cron run 110")
    < notes.find("research cron run 109"))
leg("NOTES no leaked sentinel", "%%RUN110-END%%" not in notes)
handoff = open(os.path.join(ROOT, "HANDOFF.md"),
               encoding="utf-8").read()
leg("HANDOFF r110 block on top (heading-structured)",
    handoff.split("\n")[0].startswith(
        "# 2026-10-14, research cron run 110"))
leg("HANDOFF r109 heading intact below",
    len(re.findall(r"(?m)^# 2026-10-14, research cron run 109",
                   handoff)) == 1)
leg("HANDOFF carries the D68 + D69 disclosures",
    "D68 THE DRAFT-PAGINATION DEFECT" in handoff
    and "D69" in handoff)

# the cross-surface census leg (the hivemind cell's standing gate
# leg): every novel fact of this run readable OUTSIDE the entry
leg("cross-surface census: the run's finds readable in records "
    "+ claims (not only the entry)",
    sw["prereg_bytes"]["glue_census_units"] == 115
    and "B-NEG-1" in json.dumps(c[-1])
    and "2608.09521" in json.dumps(c[-1]))

fails = [n for n, ok in legs if not ok]
print(f"LEGS {len(legs)} | GREEN {len(legs) - len(fails)} | "
      f"RED {len(fails)}")
for n in fails:
    print("  RED:", n)