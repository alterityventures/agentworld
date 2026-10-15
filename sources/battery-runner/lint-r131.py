"""lint-r131.py — the run's lint pass over its own artifacts, file-readers
only (the heredoc guard honored). The r130 form adapted:

Checks:
A. the r131 NOTES entry sits ABOVE the live r130 heading's FIRST copy
   (byte-needle anchored at the boundary; the D79 form);
B. the temporal line verbatim in the r131 entry (from the appender's
   registered capture, not hardcoded);
C. no %%TEMPORAL-LINE%% placeholder residue anywhere in NOTES;
D. claims rows==112, last name matches, sha chain held, the B88 gate;
E. all r131-run artifacts exist with nonzero size;
F. the sweep-32 record's certificate arithmetic re-read at gate level
   (this run FIRED the sweep; the record is the run's own);
G. git working tree = carbon's disclosed edit + this run's files only;
H. the D82 state's honest record: r121 count==2 byte-identical, r130
   anchor count==1, r131 heading exists exactly once;
I. the D91 phantom-rederive state: the probe on disk, its result JSON
   carrying ALL_PHANTOM_VERDICTS true;
J. the [P-B11] design block: count==1, tail provenance line intact."""
import json
import hashlib
import subprocess
import sys
import os

REP = "/Users/curtisfox/agentworld"
fails = []


def check(name, cond, detail=""):
    print(("OK " if cond else "FAIL ") + name + ((" " + detail) if detail else ""))
    if not cond:
        fails.append(name)


data = open(f"{REP}/NOTES.md", "rb").read()

needle130 = ("# 2026-10-16, research cron run 130 (~00:1x-0x:xx AEDT) "
             "\u2014 THE COMPANION READ LANDED\n").encode()
needle131 = b"# 2026-10-16, research cron run 131"
needle121 = ("# 2026-10-15, research cron run 121 (~09:1x-10:2x AEDT) "
             "\u2014 SWEEP-23 + THE\n").encode()
pos130 = data.find(needle130)

c130 = data.count(needle130)
check("H1 the r130 anchor count==1 held", c130 == 1, str(c130))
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

pos131 = data.find(needle131)
check("A1 r131 entry exists exactly once",
      data.count(needle131) == 1, "")
check("A2 r131 entry sits ABOVE the r130 FIRST copy",
      0 < pos131 < pos130, f"{pos131} < {pos130}")

# B: temporal verbatim (from the appender's registered capture)
try:
    tline = open("/Users/curtisfox/.hermes/cache/scratch/"
                 "r131-append-temporal.txt").read().strip()
    entry = data[pos131:pos130]
    check("B temporal verbatim in r131 entry",
          tline.encode() in entry and tline.startswith(
              "(elapsed since last entry:"), tline)
except FileNotFoundError:
    check("B temporal capture present", False,
          "r131-append-temporal.txt MISSING")

check("C no placeholder residue", b"%%TEMPORAL-LINE%%" not in data, "")

claims = json.load(open(f"{REP}/sources/battery-runner/CLAIMS.json"))
check("D1 claims rows==112", len(claims) == 112, str(len(claims)))
check("D2 last row name", claims[-1]["name"] ==
      "battery-P6-r131-sweep32-pb11-two-courts-phantom-run", "")
shas = json.load(open("/Users/curtisfox/.hermes/cache/scratch/r131-shas.json"))
check("D3 sha chain", claims[-1]["sha_prev"][:12] == shas["pre"],
      claims[-1]["sha_prev"])
check("D4 B88 length gate", len(claims[-1]["headline"]) <= 2900
      and all(len(c) <= 950 for c in claims[-1]["claims"]), "")

arts = ["sources/battery-runner/watch-sweep32-r129.py",
        "sources/battery-runner/clone-sweep32-r129.py",
        "sources/battery-runner/prefire-sweep32-r129.py",
        "sources/battery-runner/check-sweep32-clone-scope-r129.py",
        "sources/battery-runner/check-sweep32-record-r129.py",
        "sources/battery-runner/results/r129-watch-sweep32.json",
        "sources/battery-runner/results/r129-headline.json",
        "sources/battery-runner/results/r129-sweep32-OUTAGE-attempt-NONDATA.json",
        "sources/battery-runner/results/r129-sweep32-OUTAGE-headline-NONDATA.json",
        "sources/battery-runner/results/r129-sweep32-OUTAGE-attempt2-NONDATA.json",
        "sources/battery-runner/results/r129-sweep32-OUTAGE-attempt2-headline-NONDATA.json",
        "sources/battery-runner/watch-citations-r131.py",
        "sources/battery-runner/check-citations-r131.py",
        "sources/battery-runner/probe-r131-phantom-run-rederive.py",
        "sources/battery-runner/r131-pins.json",
        "sources/battery-runner/append-claims-r131.py",
        "sources/battery-runner/append-notes-r131.py",
        "sources/battery-runner/stage-row-r131.py",
        "sources/battery-runner/pin-r131-pb11-intent.py",
        "sources/harness-probe/sweep-2026-10/citation-watches-r131.json"]
sizes_ok = True
for a in arts:
    p = f"{REP}/{a}"
    if not os.path.exists(p) or os.path.getsize(p) < 200:
        sizes_ok = False
        print("   missing/small:", a)
check("E artifacts exist nonzero", sizes_ok, "")

# F: the sweep-32 record (this run's own fire)
rec = json.load(open(f"{REP}/sources/battery-runner/results/"
                     "r129-watch-sweep32.json"))
c = rec["fetch_census"]
s = (c["org"] + c["route_legs"] + c["certified"] + c["certificate_set"]
     + c["tokenhead_direct"] + c["d1_cell"] + c["upstream_live"])
check("F1 census arithmetic 36", s == c["total"] == 36, str(s))
check("F2 org 5,136 0/0", rec["org"]["unique"] == 5136
      and rec["org"]["n_new"] == 0 and rec["org"]["n_gone"] == 0, "")
check("F3 chains hold", rec["epoch_chain_equal"]
      and rec["tokenhead_certificate_holds"], "")

# I: the D91 state
ph = json.load(open("/Users/curtisfox/.hermes/cache/scratch/"
                    "r131-phantom-rederive.json"))
check("I1 phantom verdicts machine-GREEN",
      ph["ALL_PHANTOM_VERDICTS"] is True
      and ph["v3_phantom_sha_absent"] is True)
check("I2 phantom probe committed",
      os.path.exists(f"{REP}/sources/battery-runner/"
                     "probe-r131-phantom-run-rederive.py"))
check("I3 D91 in the NOTES entry",
      b"D91 REGISTERED" in data[pos131:pos130]
      and b"PHANTOM-RUN REPORT" in data[pos131:pos130])

# J: the [P-B11] design block
dsgn = open(f"{REP}/sources/harness-probe/HARNESS-PROBE-DESIGN.md",
            "rb").read()
check("J1 [P-B11] exactly once in DESIGN.md",
      dsgn.count(b"[P-B11]") == 1, str(dsgn.count(b"[P-B11]")))
check("J2 the tail provenance line intact",
      dsgn.endswith(b"or dispute.\n") or
      dsgn.rstrip(b"\n").endswith(b"priority 5(a)."), "")
pos_pb11 = dsgn.find(b"[P-B11]")
check("J3 the block carries the falsifier (the needle from the LANDED "
      "bytes, repaired from OPPOSITE-SIGN — the D88 ride-along)",
      pos_pb11 > 0 and b"co-movement of the OPPOSITE SIGN" in
      dsgn[pos_pb11:])

r = subprocess.run(["git", "status", "--porcelain"], cwd=REP,
                   capture_output=True, text=True)
files = [l.split(maxsplit=1)[1].strip()
         for l in r.stdout.splitlines() if l.strip()]
run_tokens = ("r131", "r129-sweep32", "r129-headline", "r129-watch-sweep32",
              "watch-sweep32", "clone-sweep32",
              "prefire-sweep32", "check-sweep32", "citation-watches-r131",
              "NOTES.md", "CLAIMS.json", "HANDOFF.md",
              "HARNESS-PROBE-DESIGN.md")
bad = [f for f in files if not any(t in f for t in run_tokens)]
allowed_dirty = {"SOURCES-MASTER.md"}
unexpected = [f for f in bad if f.strip() not in allowed_dirty]
check("G tree = run files + the ONE disclosed carbon edit only",
      not unexpected, str(unexpected))

print("\nSUMMARY:", "ALL GREEN" if not fails else f"REDS: {fails}")
sys.exit(0 if not fails else 1)