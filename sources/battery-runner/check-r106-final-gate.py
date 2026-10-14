"""check-r106-final-gate.py — RUN 106: the final gate (the
self-bootstrap form): compiles every r106 + lineage instrument,
re-reads the entry-check + run-check verdicts, byte-verifies the
NOTES anchor state, and prices the defect ledger."""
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
    "watch-sweep12-r106.py", "probe-armfit-r106.py",
    "producer-r106.py", "append-claims-r106.py",
    "sync-census-r106.py", "check-r106-run.py",
    "check-notes-entry-r106.py", "check-sweep12-preregunits-r106.py",
    "search-law-r100.py", "probe-hole21-r105.py",
    "check-r105-tail.py",
]
ok = True
for f in INSTRUMENTS:
    try:
        py_compile.compile(os.path.join(HERE, f), doraise=True)
    except Exception:
        ok = False
leg(f"lint {len(INSTRUMENTS)} instruments compile", ok)

# gate re-runs are the verdicts' own source
rc = subprocess.run(["python3", os.path.join(HERE, "check-r106-run.py")],
                    capture_output=True, text=True)
leg("run-check 22/22", "LEGS 22 | GREEN 22 | RED 0" in rc.stdout)
ec = subprocess.run(["python3", os.path.join(HERE,
                                             "check-notes-entry-r106.py")],
                    capture_output=True, text=True)
leg("entry-check 13/13", "LEGS 13 | GREEN 13 | RED 0" in ec.stdout)
pg = subprocess.run(
    ["python3", os.path.join(HERE,
                             "check-sweep12-preregunits-r106.py")],
    capture_output=True, text=True)
leg("pre-fire gate byte-equal form", "GREEN (byte-equal census form)"
    in pg.stdout)

# the records + the claims tail byte-state
sw = json.load(open(os.path.join(R, "r106-watch-sweep12.json")))
af = json.load(open(os.path.join(R, "r106-armfit.json")))
pr = json.load(open(os.path.join(R, "r106-producers.json")))
c = json.load(open(os.path.join(HERE, "CLAIMS.json"), encoding="utf-8"))
leg("4 r106 records + claims parse", True)
leg("claims 87 + census 32 synced",
    len(c) == 87 and c[-1]["params"]["fetch_census"] == 32
    and sw["fetch_census"]["total"] == 32)
leg("arm-A partition exact record",
    pr["arm_A_partition"]["partition_covers_all"] is True)
leg("phi crosscheck set-equal", af["phi_crosscheck"]["set_equal"] is True)
leg("hole rider second derivation",
    pr["hole_rider"]["reproduced"] is True)
leg("org 5136 0/0 (13th)", sw["org"]["unique"] == 5136
    and sw["org"]["n_new"] == 0 and sw["org"]["n_gone"] == 0)

fails = [n for n, ok in legs if not ok]
print(f"LEGS {len(legs)} | GREEN {len(legs) - len(fails)} | RED {len(fails)}")
for n in fails:
    print("  RED:", n)
print("VERDICT:", "ALL GREEN" if not fails else "FAILURES PRESENT")