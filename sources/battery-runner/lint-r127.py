"""lint-r127.py — the run's lint pass over its own artifacts, file-readers
only (the heredoc guard honored). Checks:
A. the r127 NOTES entry sits ABOVE the live r126 heading's FIRST copy
   (byte-needle anchored at the boundary; the D79 form);
B. the temporal line verbatim in the r127 entry (read from the
   appender's own registered capture, not hardcoded);
C. no %%TEMPORAL-LINE%% placeholder residue anywhere in NOTES;
D. claims rows==108, last name matches, sha chain held (the sha file
   the appender wrote);
E. all r127-run artifacts exist with nonzero size;
F. the sweep-29 record's certificate arithmetic re-read at gate level;
G. git working tree carries ONLY expected r127-run files;
H. the D82 state's honest record: the r121 heading anchor count==2 with
   byte-identical copies, and the r126 anchor count==1."""
import json, hashlib, subprocess, sys, os

REP = "/Users/curtisfox/agentworld"
fails = []

def check(name, cond, detail=""):
    print(("OK " if cond else "FAIL ") + name + ((" " + detail) if detail else ""))
    if not cond:
        fails.append(name)

data = open(f"{REP}/NOTES.md", "rb").read()

needle126 = ("# 2026-10-15, research cron run 126 (~18:3x-1x:xx AEDT) "
             "\u2014 SWEEP-28 LANDED\n").encode()
needle127 = b"# 2026-10-15, research cron run 127"
needle121 = ("# 2026-10-15, research cron run 121 (~09:1x-10:2x AEDT) "
             "\u2014 SWEEP-23 + THE\n").encode()
pos126 = data.find(needle126)

c126 = data.count(needle126)
check("H1 the r126 anchor count==1 held", c126 == 1, str(c126))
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

pos127 = data.find(needle127)
check("A1 r127 entry exists exactly once",
      data.count(needle127) == 1, "")
check("A2 r127 entry sits ABOVE the r126 FIRST copy",
      0 < pos127 < pos126, f"{pos127} < {pos126}")

# B: temporal verbatim (from the appender's registered capture)
try:
    tline = open("/Users/curtisfox/.hermes/cache/scratch/"
                 "r127-append-temporal.txt").read().strip()
    entry = data[pos127:pos126]
    check("B temporal verbatim in r127 entry",
          tline.encode() in entry and tline.startswith(
              "(elapsed since last entry:"), tline)
except FileNotFoundError:
    check("B temporal capture present", False,
          "r127-append-temporal.txt MISSING")

check("C no placeholder residue", b"%%TEMPORAL-LINE%%" not in data, "")

claims = json.load(open(f"{REP}/sources/battery-runner/CLAIMS.json"))
check("D1 claims rows==108", len(claims) == 108, str(len(claims)))
check("D2 last row name", claims[-1]["name"] ==
      "battery-P6-r127-sweep29-compaction-altitudes", "")
shas = json.load(open("/Users/curtisfox/.hermes/cache/scratch/r127-shas.json"))
check("D3 sha chain", claims[-1]["sha_prev"][:12] == shas["pre"],
      claims[-1]["sha_prev"])

arts = ["sources/battery-runner/results/r126-watch-sweep29.json",
        "sources/battery-runner/results/r126-headline.json",
        "sources/battery-runner/watch-sweep29-r126.py",
        "sources/battery-runner/clone-sweep29-r126.py",
        "sources/battery-runner/prefire-sweep29-r126.py",
        "sources/battery-runner/check-sweep29-clone-scope-r126.py",
        "sources/battery-runner/check-sweep29-record-r126.py",
        "sources/battery-runner/probe-r127-needles.py",
        "sources/battery-runner/stage-row-r127.py",
        "sources/battery-runner/append-claims-r127.py",
        "sources/battery-runner/append-notes-r127.py",
        "sources/battery-runner/stage-window2-r127.py",
        "sources/harness-probe/sweep-2026-10/pin-2610.20582-release-read-r127.md",
        "sources/harness-probe/sweep-2026-10/pin-2601.10387-assistant-axis-r127.md",
        "sources/harness-probe/sweep-2026-10/lc-src-selection-r127.py",
        "sources/harness-probe/sweep-2026-10/lc-src-eviction-r127.py",
        "sources/harness-probe/sweep-2026-10/lc-src-runner-r127.py",
        "sources/harness-probe/sweep-2026-10/lc-src-run-r127.py",
        "sources/harness-probe/sweep-2026-10/lc-src-README-r127.md",
        "sources/harness-probe/sweep-2026-10/abs-2610.20582-r127.md",
        "sources/harness-probe/sweep-2026-10/arxiv-csLG-window2-2026-10-13_15-head.md",
        "sources/harness-probe/sweep-2026-10/gh-forkwatch-kt-r127.json",
        "sources/harness-probe/sweep-2026-10/gh-uab-state-r127.json"]
sizes_ok = True
for a in arts:
    p = f"{REP}/{a}"
    if not os.path.exists(p) or os.path.getsize(p) < 200:
        sizes_ok = False
        print("   missing/small:", a)
check("E artifacts exist nonzero", sizes_ok, "")

# F: the sweep-29 record's certificate arithmetic (from the committed json)
rec = json.load(open(f"{REP}/sources/battery-runner/results/r126-watch-sweep29.json"))
c = rec["fetch_census"]
s = (c["org"] + c["route_legs"] + c["certified"] + c["certificate_set"]
     + c["tokenhead_direct"] + c["d1_cell"] + c["upstream_live"])
check("F1 census arithmetic 36", s == c["total"] == 36, str(s))
check("F2 org 5,136 0/0", rec["org"]["unique"] == 5136
      and rec["org"]["n_new"] == 0 and rec["org"]["n_gone"] == 0, "")
check("F3 epoch chain", rec.get("epoch_chain_equal") is True, "")
check("F4 tokenhead cert", rec.get("tokenhead_certificate_holds") is True, "")
check("F5 counters", rec["run"] == 126 and rec["sweep_n"] == 29
      and rec["maintenance_read_n"] == 23, "")
check("F6 r125 chain key", rec.get("new_legs_r125_set_equal") ==
      {"qwen06": True, "qwen4b": True, "qwen14b": True}, "")
hbr = rec["hole_block_census_rider"]
check("F7 hole rider NINETEENTH",
      (hbr["rows_with_holes"], hbr["singleton"], hbr["multi_block"],
       hbr["head_blocked_n"], hbr["tail_blocked_n"]) == (30, 9, 21, 0, 0), "")

r = subprocess.run(["git", "status", "--porcelain"], cwd=REP,
                   capture_output=True, text=True)
files = [l.split(maxsplit=1)[1].strip() for l in r.stdout.splitlines() if l.strip()]
run_tokens = ("r127", "r126-watch-sweep29", "r126-headline", "watch-sweep29",
              "clone-sweep29", "prefire-sweep29", "check-sweep29",
              "probe-r127", "NOTES.md", "CLAIMS.json",
              "2610.20582", "2601.10387", "lc-src", "lc-pkg",
              "gh-repo-latentcompaction", "gh-repo-watch-latentcompaction",
              "gh-forkwatch-kt", "gh-uab-state", "stage-window2-r127",
              "window2-2026-10-13_15-head",
              "pin-latentcompaction", "watch-forks-uab")
bad = [f for f in files if not any(t in f for t in run_tokens)]
check("G tree carries only r127-run files", not bad, str(bad))

print("\nSUMMARY:", "ALL GREEN" if not fails else f"REDS: {fails}")
sys.exit(0 if not fails else 1)