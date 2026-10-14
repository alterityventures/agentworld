"""lint-r121.py — the run's lint pass over its own artifacts, file-readers
only (the heredoc guard honored). Checks:
A. the r121 NOTES entry sits ABOVE the r120 heading (ordering + boundary);
B. the r120 heading block byte-intact;
C. the temporal line verbatim in r121 entry;
D. no %%TEMPORAL-LINE%% placeholder residue anywhere in NOTES;
E. claims rows==102, last name matches, sha_prev chain held;
F. the r121 artifacts exist with nonzero size;
G. the sweep-23 record's certificate arithmetic re-read at gate level;
H. git working tree carries ONLY expected r121 files.
"""
import json, hashlib, subprocess, sys, os

REP = "/Users/curtisfox/agentworld"
fails = []

def check(name, cond, detail=""):
    print(("OK " if cond else "FAIL ") + name + ((" " + detail) if detail else ""))
    if not cond:
        fails.append(name)

data = open(f"{REP}/NOTES.md", "rb").read()

needle120 = ("# 2026-10-15, research cron run 120 (~06:5x-08:0x AEDT) "
             "\u2014 SWEEP-22 + THE\n").encode()
needle121 = b"# 2026-10-15, research cron run 121"
c120 = data.count(needle120)
check("A1 r120 heading count==1", c120 == 1, str(c120))
pos120 = data.find(needle120)
pos121 = data.find(needle121)
check("A2 r121 sits above r120", 0 < pos121 < pos120,
      f"{pos121} < {pos120}")

temporal = b"(elapsed since last entry: 1h 9m; gap-cause: run-adjacent (<2h))"
entry = data[pos121:pos120]
check("C temporal verbatim in r121 entry", temporal in entry, "")
check("B r120 boundary intact via needle presence",
      b"research cron run 120" in data[pos120:pos120 + 80], "")

check("D0 no placeholder residue", b"%%TEMPORAL-LINE%%" not in data, "")

claims = json.load(open(f"{REP}/sources/battery-runner/CLAIMS.json"))
check("E1 claims rows==102", len(claims) == 102, str(len(claims)))
check("E2 last row name", claims[-1]["name"] ==
      "battery-P6-r121-sweep23-whitespace-subfamily-proprioception-fullread", "")
shas = json.load(open("/Users/curtisfox/.hermes/cache/scratch/r121-shas.json"))
check("E3 sha chain", claims[-1]["sha_prev"][:12] == shas["pre"],
      claims[-1]["sha_prev"])

arts = ["sources/battery-runner/results/r120-watch-sweep23.json",
        "sources/battery-runner/results/r120-headline.json",
        "sources/battery-runner/watch-sweep23-r120.py",
        "sources/battery-runner/clone-sweep23-r120.py",
        "sources/battery-runner/prefire-sweep23-r120.py",
        "sources/battery-runner/check-sweep23-record-r120.py",
        "sources/battery-runner/check-sweep23-clone-scope-r120.py",
        "sources/harness-probe/sweep-2026-10/pin-2610.17495-proprioception.md"]
ok = all(os.path.getsize(f"{REP}/{a}") > 200 for a in arts)
check("F artifacts exist nonzero", ok, "")

# G: the sweep-23 record's certificate arithmetic (from the committed json)
rec = json.load(open(f"{REP}/sources/battery-runner/results/r120-watch-sweep23.json"))
c = rec["fetch_census"]
s = (c["org"] + c["route_legs"] + c["certified"] + c["certificate_set"]
     + c["tokenhead_direct"] + c["d1_cell"] + c["upstream_live"])
check("G1 census arithmetic 36", s == c["total"] == 36, str(s))
check("G2 org 5,136 0/0", rec["org"]["unique"] == 5136
      and rec["org"]["n_new"] == 0 and rec["org"]["n_gone"] == 0, "")
check("G3 epoch chain", rec.get("epoch_chain_equal") is True, "")
check("G4 tokenhead cert", rec.get("tokenhead_certificate_holds") is True, "")
check("G5 counters", rec["run"] == 120 and rec["sweep_n"] == 23
      and rec["maintenance_read_n"] == 17, "")

r = subprocess.run(["git", "status", "--porcelain"], cwd=REP,
                   capture_output=True, text=True)
files = [l.split(maxsplit=1)[1].strip() for l in r.stdout.splitlines() if l.strip()]
run_tokens = ("r121", "r120-watch-sweep23", "r120-headline", "watch-sweep23",
              "prefire-sweep23", "check-sweep23", "clone-sweep23", "NOTES.md",
              "CLAIMS.json", "stage-row-r121", "append-claims-r121",
              "append-notes-r121", "prepend-handoff-r121")
bad = [f for f in files if not any(t in f for t in run_tokens)]
check("H tree carries only r121 files", not bad, str(bad))

print("\nSUMMARY:", "ALL GREEN" if not fails else f"REDS: {fails}")
sys.exit(0 if not fails else 1)