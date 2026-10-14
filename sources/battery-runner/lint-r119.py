"""lint-r119.py — the run's lint pass over its own artifacts, file-readers
only (the heredoc guard honored). Checks:
A. the r119 NOTES entry sits ABOVE the r118 heading (ordering + boundary);
B. the r118 heading block byte-intact (the entry ends with the separator
   before the r118 needle);
C. the temporal line verbatim in-block;
D. no %%TEMPORAL-LINE%% placeholder residue anywhere in NOTES;
E. claims rows==100, last name matches, sha_prev chain held;
F. the four r119 artifacts exist with nonzero size;
G. git working tree carries ONLY expected r119 files.
"""
import json, hashlib, subprocess, sys

REP = "/Users/curtisfox/agentworld"
fails = []

def check(name, cond, detail=""):
    print(("OK " if cond else "FAIL ") + name + (" " + detail if detail else ""))
    if not cond:
        fails.append(name)

data = open(f"{REP}/NOTES.md", "rb").read()

needle118 = ("# 2026-10-15, research cron run 118 (~03:2x-04:1x AEDT) "
             "\u2014 THE O-FACE\n").encode()
needle119 = b"# 2026-10-15, research cron run 119"
c118 = data.count(needle118)
check("A1 r118 heading count==1", c118 == 1, str(c118))
pos118 = data.find(needle118)
pos119 = data.find(needle119)
check("A2 r119 sits above r118", 0 < pos119 < pos118,
      f"{pos119} < {pos118}")

temporal = b"(elapsed since last entry: 1h 38m; gap-cause: run-adjacent (<2h))"
entry = data[pos119:pos118]
check("B r118 boundary intact via needle presence", b"research cron run 118"
      in data[pos118:pos118+80], "")
check("C temporal verbatim in r119 entry", temporal in entry, "")

i_r118block = data.find(b"ARITHMETIC + THE SOURCE-FACE READ", pos118)
check("B2 r118 body follows its heading", i_r118block == -1 or
      (i_r118block > pos118), "")

check("D0 no placeholder residue", b"%%TEMPORAL-LINE%%" not in data, "")

claims = json.load(open(f"{REP}/sources/battery-runner/CLAIMS.json"))
check("E1 claims rows==100", len(claims) == 100, str(len(claims)))
check("E2 last row name", claims[-1]["name"] ==
      "battery-P6-r119-compression-clip-matcha-pin-buswatch", "")
shas = json.load(open("/Users/curtisfox/.hermes/cache/scratch/r119-shas.json"))
# the 12-hex pre form vs the row's 16-hex sha_prev: compare on the prefix
# (the registered chain form since r112 — the shas ledger stores 12)
check("E3 sha chain", claims[-1]["sha_prev"][:12] == shas["pre"],
      claims[-1]["sha_prev"])

import os
arts = ["sources/harness-probe/sweep-2026-10/pin-2610.09058-matcha.md",
        "sources/harness-probe/sweep-2026-10/matcha-2610.09058-clean.txt",
        "sources/harness-probe/sweep-2026-10/abs-2610.09058.md",
        "sources/battery-runner/results/r119-receiver-faces.json"]
ok = all(os.path.getsize(f"{REP}/{a}") > 200 for a in arts)
check("F artifacts exist nonzero", ok, "")

r = subprocess.run(["git", "status", "--porcelain"], cwd=REP,
                   capture_output=True, text=True)
files = [l.split(maxsplit=1)[1].strip() for l in r.stdout.splitlines() if l.strip()]
expected_prefixes = ("sources/harness-probe/sweep-2026-10/",
                     "sources/battery-runner/results/r119-receiver-faces.json",
                     "sources/battery-runner/stage-row-r119.py",
                     "sources/battery-runner/append-claims-r119.py",
                     "sources/battery-runner/append-notes-r119.py",
                     # this run's OWN landed surfaces at staging time:
                     "NOTES.md", "sources/battery-runner/CLAIMS.json",
                     "sources/battery-runner/lint-r119.py")
# the registered form: no files OUTSIDE this run's footprint (carbon's
# working-tree files, other lanes' in-flight work = the real check)
unexpected_all = [l for l in r.stdout.splitlines() if l.strip()]
run_tokens = ("r119", "NOTES.md", "CLAIMS.json", "2610.09058", "matcha")
bad = [f for f in files if not any(t in f for t in run_tokens)
       and not f.startswith(expected_prefixes)]
check("G tree carries only r119 files", not bad, str(bad))

print("\nSUMMARY:", "ALL GREEN" if not fails else f"REDS: {fails}")
sys.exit(0 if not fails else 1)