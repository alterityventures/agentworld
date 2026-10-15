#!/usr/bin/env python3
"""lint-r130.py — the run's lint pass over its own artifacts, file-readers
only (the heredoc guard honored). The r129 form adapted:

Checks:
A. the r130 NOTES entry sits ABOVE the live r129 heading's FIRST copy
   (byte-needle anchored at the boundary; the D79 form);
B. the temporal line verbatim in the r130 entry (from the appender's
   registered capture, not hardcoded);
C. no %%TEMPORAL-LINE%% placeholder residue anywhere in NOTES;
D. claims rows==111, last name matches, sha chain held, the B88 gate;
E. all r130-run artifacts exist with nonzero size;
F. the sweep-31 record's certificate arithmetic re-read at gate level
   (unchanged state: the r130 run fired NO sweep);
G. git working tree = carbon's disclosed edit + this run's files only;
H. the D82 state's honest record: r121 count==2 byte-identical, r129
   anchor count==1, r130 heading exists exactly once."""
import json, hashlib, subprocess, sys, os

REP = "/Users/curtisfox/agentworld"
fails = []


def check(name, cond, detail=""):
    print(("OK " if cond else "FAIL ") + name + ((" " + detail) if detail else ""))
    if not cond:
        fails.append(name)


data = open(f"{REP}/NOTES.md", "rb").read()

needle129 = ("# 2026-10-15, research cron run 129 (~2x:xx-2x:xx AEDT) "
             "\u2014 SWEEP-31 LANDED\n").encode()
needle130 = b"# 2026-10-16, research cron run 130"
needle121 = ("# 2026-10-15, research cron run 121 (~09:1x-10:2x AEDT) "
             "\u2014 SWEEP-23 + THE\n").encode()
pos129 = data.find(needle129)

c129 = data.count(needle129)
check("H1 the r129 anchor count==1 held", c129 == 1, str(c129))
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

pos130 = data.find(needle130)
check("A1 r130 entry exists exactly once",
      data.count(needle130) == 1, "")
check("A2 r130 entry sits ABOVE the r129 FIRST copy",
      0 < pos130 < pos129, f"{pos130} < {pos129}")

# B: temporal verbatim (from the appender's registered capture)
try:
    tline = open("/Users/curtisfox/.hermes/cache/scratch/"
                 "r130-append-temporal.txt").read().strip()
    entry = data[pos130:pos129]
    check("B temporal verbatim in r130 entry",
          tline.encode() in entry and tline.startswith(
              "(elapsed since last entry:"), tline)
except FileNotFoundError:
    check("B temporal capture present", False,
          "r130-append-temporal.txt MISSING")

check("C no placeholder residue", b"%%TEMPORAL-LINE%%" not in data, "")

claims = json.load(open(f"{REP}/sources/battery-runner/CLAIMS.json"))
check("D1 claims rows==111", len(claims) == 111, str(len(claims)))
check("D2 last row name", claims[-1]["name"] ==
      "battery-P6-r130-companion-25459-selfmodels-deepread", "")
shas = json.load(open("/Users/curtisfox/.hermes/cache/scratch/r130-shas.json"))
check("D3 sha chain", claims[-1]["sha_prev"][:12] == shas["pre"],
      claims[-1]["sha_prev"])
check("D4 B88 length gate", len(claims[-1]["headline"]) <= 2900
      and all(len(c) <= 950 for c in claims[-1]["claims"]), "")

arts = ["sources/harness-probe/sweep-2026-10/gl-full-render-r130.html",
        "sources/harness-probe/sweep-2026-10/gl-clean-r130.txt",
        "sources/harness-probe/sweep-2026-10/abs-2605.25459-r130.html",
        "sources/harness-probe/sweep-2026-10/rho-record-DESIGN_rho_record_v1-r130.md",
        "sources/harness-probe/sweep-2026-10/rho-record-RESULTS_v1-r130.md",
        "sources/harness-probe/sweep-2026-10/rho-record-metadata-r130.md",
        "sources/harness-probe/sweep-2026-10/selfmodels-MASTER-r130.md",
        "sources/harness-probe/sweep-2026-10/selfmodels-deepread-fetchlog-r130.json",
        "sources/harness-probe/sweep-2026-10/fg-repo-dirlisting-r130.json",
        "sources/harness-probe/sweep-2026-10/fg-experiments-dirlisting-r130.json",
        "sources/harness-probe/sweep-2026-10/citation-watches-r130.json",
        "sources/harness-probe/sweep-2026-10/zero-stem-census-r130.json",
        "sources/harness-probe/sweep-2026-10/zero-stem-census-r130.py",
        "sources/battery-runner/append-claims-r130.py",
        "sources/battery-runner/append-notes-r130.py",
        "sources/battery-runner/stage-row-r130.py"]
sizes_ok = True
for a in arts:
    p = f"{REP}/{a}"
    if not os.path.exists(p) or os.path.getsize(p) < 200:
        sizes_ok = False
        print("   missing/small:", a)
fg_files = os.listdir(f"{REP}/sources/harness-probe/sweep-2026-10/fg")
fg_ok = len([f for f in fg_files if f.endswith('.py') or f.endswith('.md')
             or f.endswith('.txt')]) == 12
check("E artifacts exist nonzero (incl fg 12-file tree)", sizes_ok and fg_ok,
      f"fg files: {len(fg_files)}")

# F: the sweep-31 record unchanged (the r130 run fired NO sweep)
rec = json.load(open(f"{REP}/sources/battery-runner/results/"
                     "r128-watch-sweep31.json"))
c = rec["fetch_census"]
s = (c["org"] + c["route_legs"] + c["certified"] + c["certificate_set"]
     + c["tokenhead_direct"] + c["d1_cell"] + c["upstream_live"])
check("F1 census arithmetic 36 (state unchanged)", s == c["total"] == 36, str(s))
check("F2 org 5,136 0/0", rec["org"]["unique"] == 5136
      and rec["org"]["n_new"] == 0 and rec["org"]["n_gone"] == 0, "")

r = subprocess.run(["git", "status", "--porcelain"], cwd=REP,
                   capture_output=True, text=True)
files = [l.split(maxsplit=1)[1].strip()
         for l in r.stdout.splitlines() if l.strip()]
run_tokens = ("r130", "citation-watches-r130", "zero-stem-census-r130",
              "NOTES.md", "CLAIMS.json",
              "gl-full-render-r130", "gl-clean-r130", "abs-2605.25459-r130",
              "rho-record-", "selfmodels-", "fg-repo-dirlisting-r130",
              "fg-experiments-dirlisting-r130", "fg/",
              "append-claims-r130", "append-notes-r130", "stage-row-r130",
              "HANDOFF.md")
bad = [f for f in files if not any(t in f for t in run_tokens)]
allowed_dirty = {"SOURCES-MASTER.md"}
unexpected = [f for f in bad if f.strip() not in allowed_dirty]
check("G tree = run files + the ONE disclosed carbon edit only",
      not unexpected, str(unexpected))

print("\nSUMMARY:", "ALL GREEN" if not fails else f"REDS: {fails}")
sys.exit(0 if not fails else 1)