"""lint-r111.py — RUN 111: the instruments compile + the records parse
+ the claims contract (the r110's lint form)."""
import json
import os
import py_compile

import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(HERE, "results")
SWBASE = os.path.join(HERE, "..", "harness-probe", "sweep-2026-10")
problems = []

INSTRUMENTS = [
    "watch-sweep16-r111.py", "append-claims-r111.py",
    "append-notes-r111.py", "check-r111-run.py",
    "check-r111-notes-entry.py", "lint-r111.py",
    "probe-draft-r111.py", "diag-r111-checks.py",
    os.path.join("..", "harness-probe", "extract-bus-r111.py"),
    os.path.join("..", "harness-probe", "sweep-2026-10",
                 "zpdf-bus-r111.py"),
]
for rel in INSTRUMENTS:
    p = os.path.join(HERE, rel)
    if not os.path.exists(p):
        problems.append(f"missing instrument: {rel}")
        continue
    try:
        py_compile.compile(p, doraise=True)
    except Exception as e:
        problems.append(f"compile {rel}: {e!r}")

RECORDS = ["r111-draft-sweep16-aborted.json",
           "r111-draft-headline-aborted.json"]
for name in RECORDS:
    try:
        json.load(open(os.path.join(R, name)))
    except Exception as e:
        problems.append(f"parse {name}: {e!r}")

for name in ("bus-repo-tree.json", "bus-uab-tree.json",
             "bus-scripts-tree.json"):
    try:
        json.load(open(os.path.join(SWBASE, name)))
    except Exception as e:
        problems.append(f"parse {name}: {e!r}")

try:
    c = json.load(open(os.path.join(HERE, "CLAIMS.json")))
    if not isinstance(c, list) or len(c) != 92:
        problems.append(f"claims contract: len {len(c)} want 92")
    if c[-1]["claim_id"] != "battery-P6-r111-bus-fullread-sweep16-abort":
        problems.append("claims contract: tail not the r111 row")
except Exception as e:
    problems.append(f"claims parse: {e!r}")

for name in ("2608.09521-clean.txt", "2608.09521-pdf-clean.txt",
             "pin-2608.09521.md", "bus-readme-snapshot.md"):
    p = os.path.join(SWBASE, name)
    if not os.path.exists(p) or os.path.getsize(p) == 0:
        problems.append(f"bus artifact missing/empty: {name}")

print("problems:", len(problems))
for p_ in problems:
    print("  PROBLEM:", p_)
print("verdict:", "ALL GREEN" if not problems else "RED")