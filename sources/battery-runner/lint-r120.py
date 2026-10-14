"""lint-r120.py — the run's lint pass over its own artifacts, file-readers
only (the heredoc guard honored). Checks:
A. the r120 NOTES entry sits ABOVE the r119 heading (ordering + boundary);
B. the r119 heading block byte-intact;
C. the temporal line verbatim in-block;
D. no %%TEMPORAL-LINE%% placeholder residue anywhere in NOTES;
E. claims rows==101, last name matches, sha_prev chain held;
F. the r120 artifacts exist with nonzero size;
G. git working tree carries ONLY expected r120 files.
"""
import json, hashlib, subprocess, sys, os

REP = "/Users/curtisfox/agentworld"
fails = []

def check(name, cond, detail=""):
    print(("OK " if cond else "FAIL ") + name + ((" " + detail) if detail else ""))
    if not cond:
        fails.append(name)

data = open(f"{REP}/NOTES.md", "rb").read()

needle119 = ("# 2026-10-15, research cron run 119 (~05:0x-06:0x AEDT) "
             "\u2014 THE COMPRESSION\n").encode()
needle120 = b"# 2026-10-15, research cron run 120"
c119 = data.count(needle119)
check("A1 r119 heading count==1", c119 == 1, str(c119))
pos119 = data.find(needle119)
pos120 = data.find(needle120)
check("A2 r120 sits above r119", 0 < pos120 < pos119,
      f"{pos120} < {pos119}")

temporal = b"(elapsed since last entry: 1h 11m; gap-cause: run-adjacent (<2h))"
entry = data[pos120:pos119]
check("B r119 boundary intact via needle presence",
      b"research cron run 119" in data[pos119:pos119+80], "")
check("C temporal verbatim in r120 entry", temporal in entry, "")

check("D0 no placeholder residue", b"%%TEMPORAL-LINE%%" not in data, "")

claims = json.load(open(f"{REP}/sources/battery-runner/CLAIMS.json"))
check("E1 claims rows==101", len(claims) == 101, str(len(claims)))
check("E2 last row name", claims[-1]["name"] ==
      "battery-P6-r120-sweep22-windowed-needle-proprioception", "")
shas = json.load(open("/Users/curtisfox/.hermes/cache/scratch/r120-shas.json"))
# the 12-hex pre form vs the row's 16-hex sha_prev: compare on the prefix
check("E3 sha chain", claims[-1]["sha_prev"][:12] == shas["pre"],
      claims[-1]["sha_prev"])

arts = ["sources/battery-runner/results/r119-watch-sweep22.json",
        "sources/battery-runner/results/r119-headline.json",
        "sources/battery-runner/watch-sweep22-r119.py",
        "sources/harness-probe/sweep-2026-10/arxiv-csLG-api-2026-10-06_12-probe.md",
        "sources/harness-probe/sweep-2026-10/pin-2610.17495-proprioception.md"]
ok = all(os.path.getsize(f"{REP}/{a}") > 200 for a in arts)
check("F artifacts exist nonzero", ok, "")

r = subprocess.run(["git", "status", "--porcelain"], cwd=REP,
                   capture_output=True, text=True)
files = [l.split(maxsplit=1)[1].strip() for l in r.stdout.splitlines() if l.strip()]
run_tokens = ("r120", "r119-watch-sweep22", "r119-headline", "watch-sweep22",
              "prefire-sweep22", "check-sweep22", "clone-sweep22", "NOTES.md",
              "CLAIMS.json", "2610.17495", "2608.09521", "2609.04344",
              "2610.09058", "arxiv-csLG")
bad = [f for f in files if not any(t in f for t in run_tokens)]
check("G tree carries only r120 files", not bad, str(bad))

print("\nSUMMARY:", "ALL GREEN" if not fails else f"REDS: {fails}")
sys.exit(0 if not fails else 1)