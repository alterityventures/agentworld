"""lint-r123.py — the run's lint pass over its own artifacts, file-readers
only (the heredoc guard honored). Checks:
A. the r123 NOTES entry sits ABOVE the live r122 heading's FIRST copy
   (byte-needle anchored at the boundary; the D79 form);
B. the temporal line verbatim in the r123 entry (read from the
   appender's own registered capture, not hardcoded);
C. no %%TEMPORAL-LINE%% placeholder residue anywhere in NOTES;
D. claims rows==104, last name matches, sha chain held (the sha file
   the appender wrote);
E. all r123-run artifacts exist with nonzero size;
F. the sweep-25 record's certificate arithmetic re-read at gate level;
G. git working tree carries ONLY expected r123-run files;
H. the D82 state's honest record: the r121 heading anchor count==2 with
   byte-identical copies (asserted live, not hidden), and BOTH survive
   the insert with the same counts (the ride-along discipline)."""
import json, hashlib, subprocess, sys, os

REP = "/Users/curtisfox/agentworld"
fails = []

def check(name, cond, detail=""):
    print(("OK " if cond else "FAIL ") + name + ((" " + detail) if detail else ""))
    if not cond:
        fails.append(name)

data = open(f"{REP}/NOTES.md", "rb").read()

needle122 = ("# 2026-10-15, research cron run 122 (~10:2x-11:2x AEDT) "
             "\u2014 SWEEP-24 + D82 +\n").encode()
needle123 = b"# 2026-10-15, research cron run 123"
needle121 = ("# 2026-10-15, research cron run 121 (~09:1x-10:2x AEDT) "
             "\u2014 SWEEP-23 + THE\n").encode()
pos122 = data.find(needle122)

c122 = data.count(needle122)
check("H1 the r122 anchor count==1 held", c122 == 1, str(c122))
c121 = data.count(needle121)
check("H2 the D82 poison state asserted LIVE: r121 count==2",
      c121 == 2, str(c121))
pos121a = data.find(needle121)
pos121b = data.find(needle121, pos121a + 1)
check("H3 the two r121 copies byte-identical",
      data[pos121a:pos121a + len(needle121)] ==
      data[pos121b:pos121b + len(needle121)], "")
check("H4 the first r121 copy topmost", pos121a < pos121b,
      f"{pos121a} < {pos121b}")

pos123 = data.find(needle123)
check("A1 r123 entry exists exactly once",
      data.count(needle123) == 1, "")
check("A2 r123 entry sits ABOVE the r122 FIRST copy",
      0 < pos123 < pos122, f"{pos123} < {pos122}")

# B: temporal verbatim (from the appender's registered capture)
try:
    tline = open("/Users/curtisfox/.hermes/cache/scratch/"
                 "r123-append-temporal.txt").read().strip()
    entry = data[pos123:pos122]
    check("B temporal verbatim in r123 entry",
          tline.encode() in entry and tline.startswith(
              "(elapsed since last entry:"), tline)
except FileNotFoundError:
    check("B temporal capture present", False, "r123-append-temporal.txt MISSING")

check("C no placeholder residue", b"%%TEMPORAL-LINE%%" not in data, "")

claims = json.load(open(f"{REP}/sources/battery-runner/CLAIMS.json"))
check("D1 claims rows==104", len(claims) == 104, str(len(claims)))
check("D2 last row name", claims[-1]["name"] ==
      "battery-P6-r123-sweep25-crash-orphan-recovery-release-fire", "")
shas = json.load(open("/Users/curtisfox/.hermes/cache/scratch/r123-shas.json"))
check("D3 sha chain", claims[-1]["sha_prev"][:12] == shas["pre"],
      claims[-1]["sha_prev"])

arts = ["sources/battery-runner/results/r122-watch-sweep25.json",
        "sources/battery-runner/results/r122-headline.json",
        "sources/battery-runner/watch-sweep25-r122.py",
        "sources/battery-runner/clone-sweep25-r122.py",
        "sources/battery-runner/prefire-sweep25-r122.py",
        "sources/battery-runner/check-sweep25-clone-scope-r122.py",
        "sources/battery-runner/check-sweep25-record-r122.py",
        "sources/battery-runner/stage-row-r123.py",
        "sources/battery-runner/append-claims-r123.py",
        "sources/battery-runner/append-notes-r123.py",
        "sources/battery-runner/prepend-handoff-r123.py",
        "sources/harness-probe/sweep-2026-10/pin-2608.22752-release.md",
        "sources/harness-probe/sweep-2026-10/pin-2609.32961-compaction-shadow.md",
        "sources/harness-probe/sweep-2026-10/pin-2609.38645-training-against-probes.md",
        "sources/harness-probe/sweep-2026-10/abs-2609.32961-beyondtokensavings.md",
        "sources/harness-probe/sweep-2026-10/abs-2608.22752-compaction-cliff.md"]
sizes_ok = True
for a in arts:
    p = f"{REP}/{a}"
    if not os.path.exists(p) or os.path.getsize(p) < 200:
        sizes_ok = False
        print("   missing/small:", a)
check("E artifacts exist nonzero", sizes_ok, "")

# F: the sweep-25 record's certificate arithmetic (from the committed json)
rec = json.load(open(f"{REP}/sources/battery-runner/results/r122-watch-sweep25.json"))
c = rec["fetch_census"]
s = (c["org"] + c["route_legs"] + c["certified"] + c["certificate_set"]
     + c["tokenhead_direct"] + c["d1_cell"] + c["upstream_live"])
check("F1 census arithmetic 36", s == c["total"] == 36, str(s))
check("F2 org 5,136 0/0", rec["org"]["unique"] == 5136
      and rec["org"]["n_new"] == 0 and rec["org"]["n_gone"] == 0, "")
check("F3 epoch chain", rec.get("epoch_chain_equal") is True, "")
check("F4 tokenhead cert", rec.get("tokenhead_certificate_holds") is True, "")
check("F5 counters", rec["run"] == 122 and rec["sweep_n"] == 25
      and rec["maintenance_read_n"] == 19, "")
check("F6 r121 chain key", rec.get("new_legs_r121_set_equal") ==
      {"qwen06": True, "qwen4b": True, "qwen14b": True}, "")

r = subprocess.run(["git", "status", "--porcelain"], cwd=REP,
                   capture_output=True, text=True)
files = [l.split(maxsplit=1)[1].strip() for l in r.stdout.splitlines() if l.strip()]
run_tokens = ("r123", "r122-watch-sweep25", "r122-headline", "watch-sweep25",
              "clone-sweep25", "prefire-sweep25", "check-sweep25",
              "pin-2608.22752-release", "NOTES.md", "CLAIMS.json")
bad = [f for f in files if not any(t in f for t in run_tokens)]
check("G tree carries only r123-run files", not bad, str(bad))

print("\nSUMMARY:", "ALL GREEN" if not fails else f"REDS: {fails}")
sys.exit(0 if not fails else 1)