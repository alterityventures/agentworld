"""lint-r132.py — the run's lint pass over its own artifacts, file-readers
only (the heredoc guard honored). The r131 form adapted:

Checks:
A. the r132 NOTES entry sits ABOVE the live r131 heading's FIRST copy
   (byte-needle anchored at the boundary; the D79 form);
B. the temporal line verbatim in the r132 entry (from the appender's
   registered capture, not hardcoded);
C. no %%TEMPORAL-LINE%% placeholder residue anywhere in NOTES;
D. claims rows==113, last name matches, sha chain held, the B88 gate;
E. all r132-run artifacts exist with nonzero size;
F. the sweep-33 record's certificate arithmetic re-read at gate level
   (this run FIRED the sweep; the record is the run's own);
G. git working tree = this run's files only;
H. the D82 state's honest record: r121 count==2 byte-identical, r131
   anchor count==1, r132 heading exists exactly once;
I. the D92 + Lu state: the render + release pin + README on disk,
   [P-B11a] once in DESIGN.md with the falsifier + the tail intact.
"""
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

needle131 = ("# 2026-10-16, research cron run 131 (~02:0x-0x:xx AEDT) "
             "\u2014 RUN-131: THE PHANTOM-RUN INTERCEPTED (D91) + "
             "SWEEP-32\n").encode()
needle132 = b"# 2026-10-16, research cron run 132"
needle121 = ("# 2026-10-15, research cron run 121 (~09:1x-10:2x AEDT) "
             "\u2014 SWEEP-23 + THE\n").encode()
pos131 = data.find(needle131)

c131 = data.count(needle131)
check("H1 the r131 anchor count==1 held", c131 == 1, str(c131))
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

pos132 = data.find(needle132)
check("A1 r132 entry exists exactly once",
      data.count(needle132) == 1, "")
check("A2 r132 entry sits ABOVE the r131 FIRST copy",
      0 < pos132 < pos131, f"{pos132} < {pos131}")

# B: temporal verbatim (from the appender's registered capture)
try:
    tline = open("/Users/curtisfox/.hermes/cache/scratch/"
                 "r132-append-temporal.txt").read().strip()
    entry = data[pos132:pos131]
    check("B temporal verbatim in r132 entry",
          tline.encode() in entry and tline.startswith(
              "(elapsed since last entry:"), tline)
except FileNotFoundError:
    check("B temporal capture present", False,
          "r132-append-temporal.txt MISSING")

check("C no placeholder residue", b"%%TEMPORAL-LINE%%" not in data, "")

claims = json.load(open(f"{REP}/sources/battery-runner/CLAIMS.json"))
check("D1 claims rows==113", len(claims) == 113, str(len(claims)))
check("D2 last row name", claims[-1]["name"] ==
      "battery-P6-r132-sweep33-lu-full-read-d92-release-instrument", "")
shas = json.load(open("/Users/curtisfox/.hermes/cache/scratch/r132-shas.json"))
check("D3 sha chain", claims[-1]["sha_prev"][:12] == shas["pre"],
      claims[-1]["sha_prev"])
check("D4 B88 length gate", len(claims[-1]["headline"]) <= 2900
      and all(len(c) <= 950 for c in claims[-1]["claims"]), "")

arts = ["sources/battery-runner/watch-sweep33-r130.py",
        "sources/battery-runner/clone-sweep33-r130.py",
        "sources/battery-runner/prefire-sweep33-r130.py",
        "sources/battery-runner/check-sweep33-clone-scope-r130.py",
        "sources/battery-runner/check-sweep33-record-r130.py",
        "sources/battery-runner/results/r130-watch-sweep33.json",
        "sources/battery-runner/results/r130-headline.json",
        "sources/battery-runner/watch-citations-r132.py",
        "sources/battery-runner/check-citations-r132.py",
        "sources/battery-runner/zero-stem-census-r132.py",
        "sources/battery-runner/pin-2601-10387-release-r132.py",
        "sources/battery-runner/append-claims-r132.py",
        "sources/battery-runner/append-notes-r132.py",
        "sources/battery-runner/stage-row-r132.py",
        "sources/battery-runner/append-design-r132.py",
        "sources/battery-runner/lint-r132.py",
        "sources/battery-runner/prepend-handoff-r132.py",
        "sources/harness-probe/sweep-2026-10/citation-watches-r132.json",
        "sources/harness-probe/sweep-2026-10/"
        "lu-2601-10387-full-render-r132.md",
        "sources/harness-probe/sweep-2026-10/"
        "lu-assistant-axis-README-r132.md",
        "sources/harness-probe/sweep-2026-10/"
        "lu-assistant-axis-release-r132.json"]
sizes_ok = True
for a in arts:
    p = f"{REP}/{a}"
    if not os.path.exists(p) or os.path.getsize(p) < 200:
        sizes_ok = False
        print("   missing/small:", a)
check("E artifacts exist nonzero", sizes_ok, "")

# F: the sweep-33 record (this run's own fire)
rec = json.load(open(f"{REP}/sources/battery-runner/results/"
                     "r130-watch-sweep33.json"))
c = rec["fetch_census"]
s = (c["org"] + c["route_legs"] + c["certified"] + c["certificate_set"]
     + c["tokenhead_direct"] + c["d1_cell"] + c["upstream_live"])
check("F1 census arithmetic 36", s == c["total"] == 36, str(s))
check("F2 org 5,136 0/0", rec["org"]["unique"] == 5136
      and rec["org"]["n_new"] == 0 and rec["org"]["n_gone"] == 0, "")
check("F3 chains hold", rec["epoch_chain_equal"]
      and rec["tokenhead_certificate_holds"], "")

# I: the Lu + design state
lu = open(f"{REP}/sources/harness-probe/sweep-2026-10/"
          "lu-2601-10387-full-render-r132.md", "rb").read()
check("I1 the Lu render carries the title", b"The Assistant Axis" in lu)
check("I2 the render carries the release footnote",
      b"safety-research/assistant-axis" in lu)
dsgn = open(f"{REP}/sources/harness-probe/HARNESS-PROBE-DESIGN.md",
            "rb").read()
check("I3 [P-B11] exactly once in DESIGN.md",
      dsgn.count(b"[P-B11]") == 1, str(dsgn.count(b"[P-B11]")))
check("I4 [P-B11a] exactly once in DESIGN.md",
      dsgn.count(b"[P-B11a]") == 1, str(dsgn.count(b"[P-B11a]")))
check("I5 [D92 registered in DESIGN.md", dsgn.count(b"[D92") == 1,
      str(dsgn.count(b"[D92")))
check("I6 the P-B11 falsifier intact (the landed-bytes needle)",
      b"co-movement of the OPPOSITE SIGN" in dsgn)
check("I7 the P-B11a design falsifier intact",
      b"paired face cannot be measured independently" in dsgn)
check("I8 the tail provenance line intact after the block",
      dsgn.rstrip().endswith(b"priority 5(c).")
      or dsgn.rstrip().endswith(b"priority 5(a)."),
      dsgn[-80:].decode("utf-8", "replace"))

r = subprocess.run(["git", "status", "--porcelain"], cwd=REP,
                   capture_output=True, text=True)
files = [l.split(maxsplit=1)[1].strip()
         for l in r.stdout.splitlines() if l.strip()]
run_tokens = ("r132", "r130-watch-sweep33", "r130-headline",
              "watch-sweep33", "clone-sweep33", "prefire-sweep33",
              "check-sweep33", "citation-watches-r132",
              "lu-2601", "lu-assistant-axis",
              "NOTES.md", "CLAIMS.json", "HANDOFF.md",
              "HARNESS-PROBE-DESIGN.md")
bad = [f for f in files if not any(t in f for t in run_tokens)]
check("G tree = this run's files only", not bad, str(bad))

print("\nSUMMARY:", "ALL GREEN" if not fails else f"REDS: {fails}")
sys.exit(0 if not fails else 1)