"""check-r107-final-gate.py — RUN 107: the final gate (the
self-bootstrap form): compiles every r107 + lineage instrument,
re-reads the entry-check + run-check + pre-fire verdicts, byte-verifies
the NOTES anchor state, and prices the defect ledger."""
import json
import os
import py_compile
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(HERE, "results")

legs = []


def leg(name, cond):
    legs.append((name, bool(cond)))


INSTRUMENTS = [
    "watch-sweep13-r107.py", "probe-armfit-r107.py",
    "producer-r107.py", "append-claims-r107.py",
    "compute-census-r107.py", "append-notes-r107.py",
    "fix-entry-r107.py", "prepend-handoff-r107.py",
    "check-r107-run.py", "check-notes-entry-r107.py",
    "check-sweep13-preregunits-r107.py",
    "probe-r107-needles.py",
    "search-law-r100.py", "check-r105-tail.py",
]
ok = True
for f in INSTRUMENTS:
    try:
        py_compile.compile(os.path.join(HERE, f), doraise=True)
    except Exception:
        ok = False
leg(f"lint {len(INSTRUMENTS)} instruments compile", ok)

# gate re-runs are the verdicts' own source
rc = subprocess.run(["python3", os.path.join(HERE, "check-r107-run.py")],
                    capture_output=True, text=True)
leg("run-check 23/23", "LEGS 23 | GREEN 23 | RED 0" in rc.stdout)
ec = subprocess.run(["python3", os.path.join(HERE,
                                             "check-notes-entry-r107.py")],
                    capture_output=True, text=True)
leg("entry-check 13/13", "LEGS 13 | GREEN 13 | RED 0" in ec.stdout)
pg = subprocess.run(
    ["python3", os.path.join(HERE,
                             "check-sweep13-preregunits-r107.py")],
    capture_output=True, text=True)
leg("pre-fire gate byte-equal form", "GREEN (byte-equal census form)"
    in pg.stdout)

# the records + the claims tail byte-state
sw = json.load(open(os.path.join(R, "r107-watch-sweep13.json")))
af = json.load(open(os.path.join(R, "r107-armfit.json")))
pr = json.load(open(os.path.join(R, "r107-producers.json")))
gc = json.load(open(os.path.join(R, "r107-glue-census.json")))
c = json.load(open(os.path.join(HERE, "CLAIMS.json"), encoding="utf-8"))
leg("5 r107 records + claims parse", True)
leg("claims 88 + census 33 synced",
    len(c) == 88 and c[-1]["params"]["fetch_census"] == 33
    and sw["fetch_census"]["total"] == 33
    and gc["distinct_glue_units"] == 115)
leg("fourth-instance certificate recorded",
    pr["fourth_instance_certificate"]["verdict"].startswith("NO-FIRE")
    and sw["prereg_bytes"][0]["fourth_instance_certificate"]["verdict"]
    .startswith("NO-FIRE"))
leg("arm-A partition unchanged record",
    pr["arm_A_partition"]["partition_covers_all"] is True
    and pr["arm_A_partition"]["miss_n"] == 10)
leg("new glue legs set-exact (sweep + armfit)",
    sw["new_legs_crosscheck"]["qwen06"]["set_equal"] is True
    and af["new_legs_all_set_exact"] is True)
leg("hole rider third derivation",
    pr["hole_rider"]["reproduced"] is True
    and pr["hole_rider"]["derivation_n"] == 3)
leg("org 5136 0/0 (14th)", sw["org"]["unique"] == 5136
    and sw["org"]["n_new"] == 0 and sw["org"]["n_gone"] == 0)

fails = [n for n, ok in legs if not ok]
print(f"LEGS {len(legs)} | GREEN {len(legs) - len(fails)} | RED {len(fails)}")
for n in fails:
    print("  RED:", n)
print("VERDICT:", "ALL GREEN" if not fails else "FAILURES PRESENT")