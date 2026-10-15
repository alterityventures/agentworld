"""lint-r129.py — the run's lint pass over its own artifacts, file-readers
only (the heredoc guard honored).

THE DISCLOSED ADAPTATION (G-leg): carbon's working tree carries ONE
pre-existing edit at run start (SOURCES-MASTER.md, the [G]-provenance
ruling, committed 22:29-22:31 sibling sessions untouched). This run did
NOT touch it; the G-leg asserts: dirty files = carbon's edit + THIS
run's files only; anything else fails. The entry block discloses the
form.

Checks:
A. the r129 NOTES entry sits ABOVE the live r128 heading's FIRST copy
   (byte-needle anchored at the boundary; the D79 form);
B. the temporal line verbatim in the r129 entry (read from the
   appender's own registered capture, not hardcoded);
C. no %%TEMPORAL-LINE%% placeholder residue anywhere in NOTES;
D. claims rows==110, last name matches, sha chain held (the sha file
   the appender wrote), the B88 length gate;
E. all r129-run artifacts exist with nonzero size;
F. the sweep-31 record's certificate arithmetic re-read at gate level;
G. git working tree = carbon's disclosed edit + this run's files only;
H. the D82 state's honest record: the r121 heading anchor count==2 with
   byte-identical copies, the r128 anchor count==1, the r129 heading
   exists exactly once."""
import json, hashlib, subprocess, sys, os

REP = "/Users/curtisfox/agentworld"
fails = []


def check(name, cond, detail=""):
    print(("OK " if cond else "FAIL ") + name + ((" " + detail) if detail else ""))
    if not cond:
        fails.append(name)


data = open(f"{REP}/NOTES.md", "rb").read()

needle128 = ("# 2026-10-15, research cron run 128 (~21:0x-21:4x AEDT) "
             "\u2014 SWEEP-30 LANDED\n").encode()
needle129 = b"# 2026-10-15, research cron run 129"
needle121 = ("# 2026-10-15, research cron run 121 (~09:1x-10:2x AEDT) "
             "\u2014 SWEEP-23 + THE\n").encode()
pos128 = data.find(needle128)

c128 = data.count(needle128)
check("H1 the r128 anchor count==1 held", c128 == 1, str(c128))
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

pos129 = data.find(needle129)
check("A1 r129 entry exists exactly once",
      data.count(needle129) == 1, "")
check("A2 r129 entry sits ABOVE the r128 FIRST copy",
      0 < pos129 < pos128, f"{pos129} < {pos128}")

# B: temporal verbatim (from the appender's registered capture)
try:
    tline = open("/Users/curtisfox/.hermes/cache/scratch/"
                 "r129-append-temporal.txt").read().strip()
    entry = data[pos129:pos128]
    check("B temporal verbatim in r129 entry",
          tline.encode() in entry and tline.startswith(
              "(elapsed since last entry:"), tline)
except FileNotFoundError:
    check("B temporal capture present", False,
          "r129-append-temporal.txt MISSING")

check("C no placeholder residue", b"%%TEMPORAL-LINE%%" not in data, "")

claims = json.load(open(f"{REP}/sources/battery-runner/CLAIMS.json"))
check("D1 claims rows==110", len(claims) == 110, str(len(claims)))
check("D2 last row name", claims[-1]["name"] ==
      "battery-P6-r129-sweep31-persona-bayes-chase", "")
shas = json.load(open("/Users/curtisfox/.hermes/cache/scratch/r129-shas.json"))
check("D3 sha chain", claims[-1]["sha_prev"][:12] == shas["pre"],
      claims[-1]["sha_prev"])
check("D4 B88 length gate", len(claims[-1]["headline"]) <= 2900
      and all(len(c) <= 950 for c in claims[-1]["claims"]), "")

arts = ["sources/battery-runner/results/r128-watch-sweep31.json",
        "sources/battery-runner/results/r128-headline.json",
        "sources/battery-runner/watch-sweep31-r128.py",
        "sources/battery-runner/clone-sweep31-r128.py",
        "sources/battery-runner/prefire-sweep31-r128.py",
        "sources/battery-runner/check-sweep31-clone-scope-r128.py",
        "sources/battery-runner/check-sweep31-record-r128.py",
        "sources/battery-runner/probe-r129-needles.py",
        "sources/battery-runner/pin-r129-facts.py",
        "sources/harness-probe/sweep-2026-10/gh-repo-asving-persona-bayes-r129.json",
        "sources/harness-probe/sweep-2026-10/gh-repo-asving-candidates-r129.json",
        "sources/harness-probe/sweep-2026-10/gh-repo-asving-chase-r129.json",
        "sources/harness-probe/sweep-2026-10/gh-repo-asving-chase2-r129.json",
        "sources/harness-probe/sweep-2026-10/gh-repo-asving-chase3-r129.json",
        "sources/harness-probe/sweep-2026-10/gh-repo-asving-chase4-r129.json",
        "sources/harness-probe/sweep-2026-10/asving-selfmodels-HANDOFF-r129.md",
        "sources/harness-probe/sweep-2026-10/fg-render-r129.md",
        "sources/harness-probe/sweep-2026-10/att-render-r129.md",
        "sources/harness-probe/sweep-2026-10/zero-stem-census-r129.py"]
sizes_ok = True
for a in arts:
    p = f"{REP}/{a}"
    if not os.path.exists(p) or os.path.getsize(p) < 200:
        sizes_ok = False
        print("   missing/small:", a)
check("E artifacts exist nonzero", sizes_ok, "")

# F: the sweep-31 record's certificate arithmetic (from the committed json)
rec = json.load(open(f"{REP}/sources/battery-runner/results/"
                     "r128-watch-sweep31.json"))
c = rec["fetch_census"]
s = (c["org"] + c["route_legs"] + c["certified"] + c["certificate_set"]
     + c["tokenhead_direct"] + c["d1_cell"] + c["upstream_live"])
check("F1 census arithmetic 36", s == c["total"] == 36, str(s))
check("F2 org 5,136 0/0", rec["org"]["unique"] == 5136
      and rec["org"]["n_new"] == 0 and rec["org"]["n_gone"] == 0, "")
check("F3 epoch chain", rec.get("epoch_chain_equal") is True, "")
check("F4 tokenhead cert", rec.get("tokenhead_certificate_holds") is True, "")
check("F5 counters", rec["run"] == 128 and rec["sweep_n"] == 31
      and rec["maintenance_read_n"] == 25, "")
check("F6 r127 chain key", rec.get("new_legs_r127_set_equal") ==
      {"qwen06": True, "qwen4b": True, "qwen14b": True}, "")
hbr = rec["hole_block_census_rider"]
check("F7 hole rider TWENTY-FIRST",
      (hbr["rows_with_holes"], hbr["singleton"], hbr["multi_block"],
       hbr["head_blocked_n"], hbr["tail_blocked_n"]) == (30, 9, 21, 0, 0), "")

r = subprocess.run(["git", "status", "--porcelain"], cwd=REP,
                   capture_output=True, text=True)
files = [l.split(maxsplit=1)[1].strip()
         for l in r.stdout.splitlines() if l.strip()]
run_tokens = ("r129", "r128-watch-sweep31", "r128-headline", "watch-sweep31",
              "clone-sweep31", "prefire-sweep31", "check-sweep31",
              "probe-r129", "pin-r129", "NOTES.md", "CLAIMS.json",
              "gh-repo-asving", "gh-repo-probe-asving", "read-asving",
              "decode-asving", "fg-index-r129", "att-index-r129",
              "fg-render-r129", "att-render-r129", "asving-selfmodels",
              "zero-stem-census-r129", "stage-row-r129", "append-claims-r129",
              "append-notes-r129", "lint-r129")
bad = [f for f in files if not any(t in f for t in run_tokens)]
# the DISCLOSED expected-dirty file (carbon's pre-existing edit, untouched)
allowed_dirty = {"SOURCES-MASTER.md"}
unexpected = [f for f in bad if f.strip() not in allowed_dirty]
check("G tree = run files + the ONE disclosed carbon edit only",
      not unexpected, str(unexpected))

print("\nSUMMARY:", "ALL GREEN" if not fails else f"REDS: {fails}")
sys.exit(0 if not fails else 1)