"""lint-r113.py — RUN 113: the run's lint (the r112 form): every
r113 instrument compiles; the new records parse as JSON; the claims
contract holds (pure-append shape, count, tail row); sweep-17 state
cross-checked from the record."""
import json
import os
import py_compile

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(HERE, "results")
problems = []

INSTRUMENTS = ["append-notes-r113.py", "append-claims-r113.py",
               "check-r113-run.py", "check-r113-notes-entry.py",
               "lint-r113.py", "check-r113-final-gate.py",
               "prepend-handoff-r113.py", "watch-sweep17-r113.py"]
for stem in INSTRUMENTS:
    p = os.path.join(HERE, stem)
    try:
        py_compile.compile(p, doraise=True)
    except Exception as e:
        problems.append(f"COMPILE {stem}: {e}")

RECORDS = ["r113-watch-sweep17.json", "r113-headline.json"]
for f in RECORDS:
    try:
        json.load(open(os.path.join(R, f)))
    except Exception as e:
        problems.append(f"JSON {f}: {e}")

try:
    c = json.load(open(os.path.join(HERE, "CLAIMS.json")))
    if len(c) != 94:
        problems.append(f"CLAIMS count {len(c)} != 94")
    if c[-1]["claim_id"] != \
            "battery-P6-r113-sweep17-d74-ordinary-exercise":
        problems.append("CLAIMS tail is not the r113 row")
    ids = [r_.get("claim_id") for r_ in c]
    if len(ids) != len(set(ids)):
        problems.append("CLAIMS has duplicate claim_ids")
except Exception as e:
    problems.append(f"CLAIMS parse: {e}")

sw = json.load(open(os.path.join(R, "r113-watch-sweep17.json")))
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