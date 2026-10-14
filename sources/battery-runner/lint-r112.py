"""lint-r112.py — RUN 112: the run's lint (the r111 form): every
r112 instrument compiles; the new records parse as JSON; the claims
contract holds (pure-append shape, count, tail row); sweep-16 state
cross-checked from the record."""
import json
import os
import py_compile

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(HERE, "results")
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
problems = []

INSTRUMENTS = ["append-notes-r112.py", "append-claims-r112.py",
               "check-r112-run.py", "check-r112-notes-entry.py",
               "lint-r112.py", "check-r112-final-gate.py",
               "prepend-handoff-r112.py"]
for stem in INSTRUMENTS:
    p = os.path.join(HERE, stem + ".py" if not stem.endswith(".py")
                     else stem)
    try:
        py_compile.compile(p, doraise=True)
    except Exception as e:
        problems.append(f"COMPILE {stem}: {e}")

RECORDS = ["r112-watch-sweep16.json", "r112-headline.json"]
for f in RECORDS:
    try:
        json.load(open(os.path.join(R, f)))
    except Exception as e:
        problems.append(f"JSON {f}: {e}")

try:
    c = json.load(open(os.path.join(HERE, "CLAIMS.json")))
    if len(c) != 93:
        problems.append(f"CLAIMS count {len(c)} != 93")
    if c[-1]["claim_id"] != \
            "battery-P6-r112-sweep16-discharge-misfire-d74":
        problems.append("CLAIMS tail is not the r112 row")
    ids = [r_.get("claim_id") for r_ in c]
    if len(ids) != len(set(ids)):
        problems.append("CLAIMS has duplicate claim_ids")
except Exception as e:
    problems.append(f"CLAIMS parse: {e}")

sw = json.load(open(os.path.join(R, "r112-watch-sweep16.json")))
if sw["org"]["unique"] != 5136 or sw["org"]["n_new"] != 0 \
        or sw["org"]["n_gone"] != 0:
    problems.append("sweep org state departed the certificate")

if problems:
    print("LINT RED:")
    for p_ in problems:
        print("  -", p_)
else:
    print("LINT ALL GREEN (instruments compile; records parse; "
          "claims contract OK; org certificate holds)")