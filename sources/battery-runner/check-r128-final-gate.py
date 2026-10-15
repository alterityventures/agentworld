"""check-r128-final-gate.py — RUN 128's final gate (the r116 registered
self-bootstrap form): landed at the gate's own commit; the ONLY expected
first-read RED is G3 (tree-clean) while the gate file itself is untracked;
re-read GREEN all legs at the bootstrap commit. The bar never moves."""
import json, hashlib, subprocess, sys, os

REP = "/Users/curtisfox/agentworld"
fails = []

def check(name, cond, detail=""):
    print(("OK " if cond else "RED ") + name + ((" " + detail) if detail else ""))
    if not cond:
        fails.append(name)

# G1: NOTES carries the r128 entry exactly once, above the r127 anchor
data = open(f"{REP}/NOTES.md", "rb").read()
needle127 = ("# 2026-10-15, research cron run 127 (~20:1x-2x:xx AEDT) "
             "\u2014 SWEEP-29 LANDED\n").encode()
needle128 = b"# 2026-10-15, research cron run 128"
pos128 = data.find(needle128)
pos127 = data.find(needle127)
check("G1 NOTES anchored r128 above r127", 0 < pos128 < pos127,
      f"{pos128} < {pos127}")
check("G1b r128 unique", data.count(needle128) == 1, "")
tline = open("/Users/curtisfox/.hermes/cache/scratch/"
             "r128-append-temporal.txt").read().strip()
check("G1c temporal verbatim", tline.encode() in data[pos128:pos127], tline)
check("G1d no placeholder", b"%%TEMPORAL-LINE%%" not in data, "")

# G2: CLAIMS rows==109 + sha chain
claims = json.load(open(f"{REP}/sources/battery-runner/CLAIMS.json"))
check("G2 claims 109", len(claims) == 109, str(len(claims)))
check("G2b name", claims[-1]["name"] ==
      "battery-P6-r128-sweep30-assistant-axis-full-renders", "")
shas = json.load(open("/Users/curtisfox/.hermes/cache/scratch/r128-shas.json"))
check("G2c sha chain", claims[-1]["sha_prev"][:12] == shas["pre"],
      claims[-1]["sha_prev"])

# G3: tree clean
r = subprocess.run(["git", "status", "--porcelain"], cwd=REP,
                   capture_output=True, text=True)
check("G3 tree clean", not r.stdout.strip(), r.stdout[:200])

# G4: the sweep-30 record's certificate
rec = json.load(open(f"{REP}/sources/battery-runner/results/r127-watch-sweep30.json"))
c = rec["fetch_census"]
s = (c["org"] + c["route_legs"] + c["certified"] + c["certificate_set"]
     + c["tokenhead_direct"] + c["d1_cell"] + c["upstream_live"])
check("G4 census 36", s == c["total"] == 36, str(s))
check("G4b org 0/0", rec["org"]["unique"] == 5136
      and rec["org"]["n_new"] == 0 and rec["org"]["n_gone"] == 0, "")
check("G4c epoch", rec.get("epoch_chain_equal") is True, "")
check("G4d tokenhead", rec.get("tokenhead_certificate_holds") is True, "")
check("G4e counters run127/30/24", rec["run"] == 127 and rec["sweep_n"] == 30
      and rec["maintenance_read_n"] == 24, "")

# G5: the five instruments on disk
for f in ("watch-sweep30-r127.py", "clone-sweep30-r127.py",
          "prefire-sweep30-r127.py", "check-sweep30-clone-scope-r127.py",
          "check-sweep30-record-r127.py"):
    check(f"inst {f}", os.path.getsize(f"{REP}/sources/battery-runner/{f}") > 1000, "")

# G6: HANDOFF carries the run-128 block at top
h = open(f"{REP}/HANDOFF.md", "rb").read()
check("G6 handoff top", h.find(b"research cron run 128") < 2048, "")

print()
if fails:
    print(f"FINAL GATE RED ({len(fails)}):")
    for f_ in fails:
        print(" -", f_)
    sys.exit(1)
print("FINAL GATE GREEN — run 128 landed")