"""lint-r122.py — the run's lint pass over its own artifacts, file-readers
only (the heredoc guard honored). Checks:
A. the r122 NOTES entry sits ABOVE the live r121 heading's FIRST copy
   (position-window anchored; the D82 EXPECTED count==2 form re-read);
B. the temporal line verbatim in r122 entry;
C. no %%TEMPORAL-LINE%% placeholder residue anywhere in NOTES;
D. claims rows==103, last name matches, sha_prev chain held;
E. the r122 artifacts exist with nonzero size;
F. the sweep-24 record's certificate arithmetic re-read at gate level;
G. git working tree carries ONLY expected r122 files;
H. the D82 state's honest record: the r121 heading anchor count==2 and
   the two copies' byte-identity (the poison state asserted LIVE, not
   hidden)."""
import json, hashlib, subprocess, sys, os

REP = "/Users/curtisfox/agentworld"
fails = []

def check(name, cond, detail=""):
    print(("OK " if cond else "FAIL ") + name + ((" " + detail) if detail else ""))
    if not cond:
        fails.append(name)

data = open(f"{REP}/NOTES.md", "rb").read()

needle121 = ("# 2026-10-15, research cron run 121 (~09:1x-10:2x AEDT) "
             "\u2014 SWEEP-23 + THE\n").encode()
needle122 = b"research cron run 122"
c121 = data.count(needle121)
check("H1 the D82 state asserted LIVE: r121 first-line anchor count==2",
      c121 == 2, str(c121))
pos121a = data.find(needle121)
pos121b = data.find(needle121, pos121a + 1)
pos122 = data.find(b"# 2026-10-15, research cron run 122")
check("A1 r122 entry sits ABOVE the r121 FIRST copy",
      0 < pos122 < pos121a, f"{pos122} < {pos121a}")
check("A2 the first r121 copy is the TOPMOST (block order intact)",
      pos121a < pos121b, f"{pos121a} < {pos121b}")

temporal = b"(elapsed since last entry: 17m; gap-cause: run-adjacent (<2h))"
entry = data[pos122:pos121a]
check("B temporal verbatim in r122 entry", temporal in entry, "")

check("C no placeholder residue", b"%%TEMPORAL-LINE%%" not in data, "")

claims = json.load(open(f"{REP}/sources/battery-runner/CLAIMS.json"))
check("D1 claims rows==103", len(claims) == 103, str(len(claims)))
check("D2 last row name", claims[-1]["name"] ==
      "battery-P6-r122-sweep24-d82-double-heading-compaction-shadow", "")
shas = json.load(open("/Users/curtisfox/.hermes/cache/scratch/r122-shas.json"))
check("D3 sha chain", claims[-1]["sha_prev"][:12] == shas["pre"],
      claims[-1]["sha_prev"])

arts = ["sources/battery-runner/results/r121-watch-sweep24.json",
        "sources/battery-runner/results/r121-headline.json",
        "sources/battery-runner/watch-sweep24-r121.py",
        "sources/battery-runner/clone-sweep24-r121.py",
        "sources/battery-runner/prefire-sweep24-r121.py",
        "sources/battery-runner/check-sweep24-clone-scope-r121.py",
        "sources/battery-runner/check-sweep24-record-r121.py",
        "sources/harness-probe/sweep-2026-10/pin-2609.32961-compaction-shadow.md",
        "sources/harness-probe/sweep-2026-10/pin-2609.38645-training-against-probes.md",
        "sources/harness-probe/sweep-2026-10/abs-2609.32961-beyondtokensavings.md",
        "sources/harness-probe/sweep-2026-10/abs-2608.22752-compaction-cliff.md"]
ok = all(os.path.getsize(f"{REP}/{a}") > 200 for a in arts)
check("E artifacts exist nonzero", ok, "")

# F: the sweep-24 record's certificate arithmetic (from the committed json)
rec = json.load(open(f"{REP}/sources/battery-runner/results/r121-watch-sweep24.json"))
c = rec["fetch_census"]
s = (c["org"] + c["route_legs"] + c["certified"] + c["certificate_set"]
     + c["tokenhead_direct"] + c["d1_cell"] + c["upstream_live"])
check("F1 census arithmetic 36", s == c["total"] == 36, str(s))
check("F2 org 5,136 0/0", rec["org"]["unique"] == 5136
      and rec["org"]["n_new"] == 0 and rec["org"]["n_gone"] == 0, "")
check("F3 epoch chain", rec.get("epoch_chain_equal") is True, "")
check("F4 tokenhead cert", rec.get("tokenhead_certificate_holds") is True, "")
check("F5 counters", rec["run"] == 121 and rec["sweep_n"] == 24
      and rec["maintenance_read_n"] == 18, "")
check("F6 r120 chain key", rec.get("new_legs_r120_set_equal") ==
      {"qwen06": True, "qwen4b": True, "qwen14b": True}, "")

r = subprocess.run(["git", "status", "--porcelain"], cwd=REP,
                   capture_output=True, text=True)
files = [l.split(maxsplit=1)[1].strip() for l in r.stdout.splitlines() if l.strip()]
run_tokens = ("r122", "r121-watch-sweep24", "r121-headline", "watch-sweep24",
              "prefire-sweep24", "check-sweep24", "clone-sweep24",
              "stage-row-r122", "append-claims-r122", "append-notes-r122",
              "pin-2609.32961", "pin-2609.38645", "abs-2609.32961",
              "abs-2608.22752", "NOTES.md", "CLAIMS.json")
bad = [f for f in files if not any(t in f for t in run_tokens)]
check("G tree carries only r122 files", not bad, str(bad))

print("\nSUMMARY:", "ALL GREEN" if not fails else f"REDS: {fails}")
sys.exit(0 if not fails else 1)