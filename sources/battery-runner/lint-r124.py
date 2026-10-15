"""lint-r124.py — the run's lint pass over its own artifacts, file-readers
only (the heredoc guard honored). Checks:
A. the r124 NOTES entry sits ABOVE the live r123 heading's FIRST copy
   (byte-needle anchored at the boundary; the D79 form);
B. the temporal line verbatim in the r124 entry (read from the
   appender's own registered capture, not hardcoded);
C. no %%TEMPORAL-LINE%% placeholder residue anywhere in NOTES;
D. claims rows==105, last name matches, sha chain held (the sha file
   the appender wrote);
E. all r124-run artifacts exist with nonzero size;
F. the sweep-26 record's certificate arithmetic re-read at gate level;
G. git working tree carries ONLY expected r124-run files;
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

needle123 = ("# 2026-10-15, research cron run 123 (~12:0x-14:2x AEDT) "
             "\u2014 SWEEP-25 LANDED\n").encode()
needle124 = b"# 2026-10-15, research cron run 124"
needle121 = ("# 2026-10-15, research cron run 121 (~09:1x-10:2x AEDT) "
             "\u2014 SWEEP-23 + THE\n").encode()
pos123 = data.find(needle123)

c123 = data.count(needle123)
check("H1 the r123 anchor count==1 held", c123 == 1, str(c123))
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

pos124 = data.find(needle124)
check("A1 r124 entry exists exactly once",
      data.count(needle124) == 1, "")
check("A2 r124 entry sits ABOVE the r123 FIRST copy",
      0 < pos124 < pos123, f"{pos124} < {pos123}")

# B: temporal verbatim (from the appender's registered capture)
try:
    tline = open("/Users/curtisfox/.hermes/cache/scratch/"
                 "r124-append-temporal.txt").read().strip()
    entry = data[pos124:pos123]
    check("B temporal verbatim in r124 entry",
          tline.encode() in entry and tline.startswith(
              "(elapsed since last entry:"), tline)
except FileNotFoundError:
    check("B temporal capture present", False, "r124-append-temporal.txt MISSING")

check("C no placeholder residue", b"%%TEMPORAL-LINE%%" not in data, "")

claims = json.load(open(f"{REP}/sources/battery-runner/CLAIMS.json"))
check("D1 claims rows==105", len(claims) == 105, str(len(claims)))
check("D2 last row name", claims[-1]["name"] ==
      "battery-P6-r124-sweep26-kt-source-read", "")
shas = json.load(open("/Users/curtisfox/.hermes/cache/scratch/r124-shas.json"))
check("D3 sha chain", claims[-1]["sha_prev"][:12] == shas["pre"],
      claims[-1]["sha_prev"])

arts = ["sources/battery-runner/results/r123-watch-sweep26.json",
        "sources/battery-runner/results/r123-headline.json",
        "sources/battery-runner/watch-sweep26-r123.py",
        "sources/battery-runner/clone-sweep26-r123.py",
        "sources/battery-runner/prefire-sweep26-r123.py",
        "sources/battery-runner/check-sweep26-clone-scope-r123.py",
        "sources/battery-runner/check-sweep26-record-r123.py",
        "sources/battery-runner/stage-row-r124.py",
        "sources/battery-runner/append-claims-r124.py",
        "sources/battery-runner/append-notes-r124.py",
        "sources/harness-probe/sweep-2026-10/pin-cikm26-kt-source-read.md",
        "sources/harness-probe/sweep-2026-10/kt-census-r124.py",
        "sources/harness-probe/sweep-2026-10/kt-src/kt-operators.py",
        "sources/harness-probe/sweep-2026-10/kt-src/_tree.json"]
sizes_ok = True
for a in arts:
    p = f"{REP}/{a}"
    if not os.path.exists(p) or os.path.getsize(p) < 200:
        sizes_ok = False
        print("   missing/small:", a)
check("E artifacts exist nonzero", sizes_ok, "")

# F: the sweep-26 record's certificate arithmetic (from the committed json)
rec = json.load(open(f"{REP}/sources/battery-runner/results/r123-watch-sweep26.json"))
c = rec["fetch_census"]
s = (c["org"] + c["route_legs"] + c["certified"] + c["certificate_set"]
     + c["tokenhead_direct"] + c["d1_cell"] + c["upstream_live"])
check("F1 census arithmetic 36", s == c["total"] == 36, str(s))
check("F2 org 5,136 0/0", rec["org"]["unique"] == 5136
      and rec["org"]["n_new"] == 0 and rec["org"]["n_gone"] == 0, "")
check("F3 epoch chain", rec.get("epoch_chain_equal") is True, "")
check("F4 tokenhead cert", rec.get("tokenhead_certificate_holds") is True, "")
check("F5 counters", rec["run"] == 123 and rec["sweep_n"] == 26
      and rec["maintenance_read_n"] == 20, "")
check("F6 r122 chain key", rec.get("new_legs_r122_set_equal") ==
      {"qwen06": True, "qwen4b": True, "qwen14b": True}, "")
check("F7 hole rider SIXTEENTH", rec["hole_block_census_rider"]
      == dict(rec["hole_block_census_rider"], rows_with_holes=30,
              singleton=9, multi_block=21, head_blocked_n=0,
              tail_blocked_n=0) or (rec["hole_block_census_rider"]["rows_with_holes"],
                                    rec["hole_block_census_rider"]["singleton"],
                                    rec["hole_block_census_rider"]["multi_block"],
                                    rec["hole_block_census_rider"]["head_blocked_n"],
                                    rec["hole_block_census_rider"]["tail_blocked_n"])
      == (30, 9, 21, 0, 0), "")

r = subprocess.run(["git", "status", "--porcelain"], cwd=REP,
                   capture_output=True, text=True)
files = [l.split(maxsplit=1)[1].strip() for l in r.stdout.splitlines() if l.strip()]
run_tokens = ("r124", "r123-watch-sweep26", "r123-headline", "watch-sweep26",
              "clone-sweep26", "prefire-sweep26", "check-sweep26",
              "kt-src", "kt-census-r124", "pin-cikm26-kt-source-read",
              "NOTES.md", "CLAIMS.json")
bad = [f for f in files if not any(t in f for t in run_tokens)]
check("G tree carries only r124-run files", not bad, str(bad))

print("\nSUMMARY:", "ALL GREEN" if not fails else f"REDS: {fails}")
sys.exit(0 if not fails else 1)