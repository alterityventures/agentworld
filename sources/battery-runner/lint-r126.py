"""lint-r126.py — the run's lint pass over its own artifacts, file-readers
only (the heredoc guard honored). Checks:
A. the r126 NOTES entry sits ABOVE the live r125 heading's FIRST copy
   (byte-needle anchored at the boundary; the D79 form);
B. the temporal line verbatim in the r126 entry (read from the
   appender's own registered capture, not hardcoded);
C. no %%TEMPORAL-LINE%% placeholder residue anywhere in NOTES;
D. claims rows==107, last name matches, sha chain held (the sha file
   the appender wrote);
E. all r126-run artifacts exist with nonzero size;
F. the sweep-28 record's certificate arithmetic re-read at gate level;
G. git working tree carries ONLY expected r126-run files;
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

needle125 = ("# 2026-10-15, research cron run 125 (~17:1x-18:3x AEDT) "
             "\u2014 SWEEP-27 LANDED\n").encode()
needle126 = b"# 2026-10-15, research cron run 126"
needle121 = ("# 2026-10-15, research cron run 121 (~09:1x-10:2x AEDT) "
             "\u2014 SWEEP-23 + THE\n").encode()
pos125 = data.find(needle125)

c125 = data.count(needle125)
check("H1 the r125 anchor count==1 held", c125 == 1, str(c125))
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

pos126 = data.find(needle126)
check("A1 r126 entry exists exactly once",
      data.count(needle126) == 1, "")
check("A2 r126 entry sits ABOVE the r125 FIRST copy",
      0 < pos126 < pos125, f"{pos126} < {pos125}")

# B: temporal verbatim (from the appender's registered capture)
try:
    tline = open("/Users/curtisfox/.hermes/cache/scratch/"
                 "r126-append-temporal.txt").read().strip()
    entry = data[pos126:pos125]
    check("B temporal verbatim in r126 entry",
          tline.encode() in entry and tline.startswith(
              "(elapsed since last entry:"), tline)
except FileNotFoundError:
    check("B temporal capture present", False,
          "r126-append-temporal.txt MISSING")

check("C no placeholder residue", b"%%TEMPORAL-LINE%%" not in data, "")

claims = json.load(open(f"{REP}/sources/battery-runner/CLAIMS.json"))
check("D1 claims rows==107", len(claims) == 107, str(len(claims)))
check("D2 last row name", claims[-1]["name"] ==
      "battery-P6-r126-sweep28-citation-watch", "")
shas = json.load(open("/Users/curtisfox/.hermes/cache/scratch/r126-shas.json"))
check("D3 sha chain", claims[-1]["sha_prev"][:12] == shas["pre"],
      claims[-1]["sha_prev"])

arts = ["sources/battery-runner/results/r125-watch-sweep28.json",
        "sources/battery-runner/results/r125-headline.json",
        "sources/battery-runner/watch-sweep28-r125.py",
        "sources/battery-runner/clone-sweep28-r125.py",
        "sources/battery-runner/prefire-sweep28-r125.py",
        "sources/battery-runner/check-sweep28-clone-scope-r125.py",
        "sources/battery-runner/check-sweep28-record-r125.py",
        "sources/battery-runner/stage-row-r126.py",
        "sources/battery-runner/append-claims-r126.py",
        "sources/battery-runner/append-notes-r126.py",
        "sources/battery-runner/probe-r126-needles.py",
        "sources/harness-probe/sweep-2026-10/abs-2609.38645-canonical-r126.html",
        "sources/harness-probe/sweep-2026-10/abs-2609.38645v2-recheck-r126.html"]
sizes_ok = True
for a in arts:
    p = f"{REP}/{a}"
    if not os.path.exists(p) or os.path.getsize(p) < 200:
        sizes_ok = False
        print("   missing/small:", a)
check("E artifacts exist nonzero", sizes_ok, "")
# E2: the two NEGATIVE-RESULT GitHub captures (65 bytes each is the
# CORRECT shape for total_count 0 — a non-empty negative is the point);
# checked for exact shape, not size
negs_ok = True
for neg in ("gh-repo-watch-matcha-r126.json",
            "gh-repo-watch-shardsae-r126.json"):
    p = f"{REP}/sources/harness-probe/sweep-2026-10/{neg}"
    try:
        d = json.load(open(p))
        if d.get("total_count", -1) != 0 or d.get("items") != []:
            negs_ok = False
            print("   bad negative shape:", neg)
    except Exception as e:
        negs_ok = False
        print("   unreadable negative:", neg, e)
check("E2 negative-result captures (shape-checked, size-exempt)", negs_ok, "")

# F: the sweep-28 record's certificate arithmetic (from the committed json)
rec = json.load(open(f"{REP}/sources/battery-runner/results/r125-watch-sweep28.json"))
c = rec["fetch_census"]
s = (c["org"] + c["route_legs"] + c["certified"] + c["certificate_set"]
     + c["tokenhead_direct"] + c["d1_cell"] + c["upstream_live"])
check("F1 census arithmetic 36", s == c["total"] == 36, str(s))
check("F2 org 5,136 0/0", rec["org"]["unique"] == 5136
      and rec["org"]["n_new"] == 0 and rec["org"]["n_gone"] == 0, "")
check("F3 epoch chain", rec.get("epoch_chain_equal") is True, "")
check("F4 tokenhead cert", rec.get("tokenhead_certificate_holds") is True, "")
check("F5 counters", rec["run"] == 125 and rec["sweep_n"] == 28
      and rec["maintenance_read_n"] == 22, "")
check("F6 r124 chain key", rec.get("new_legs_r124_set_equal") ==
      {"qwen06": True, "qwen4b": True, "qwen14b": True}, "")
hbr = rec["hole_block_census_rider"]
check("F7 hole rider EIGHTEENTH",
      (hbr["rows_with_holes"], hbr["singleton"], hbr["multi_block"],
       hbr["head_blocked_n"], hbr["tail_blocked_n"]) == (30, 9, 21, 0, 0), "")

r = subprocess.run(["git", "status", "--porcelain"], cwd=REP,
                   capture_output=True, text=True)
files = [l.split(maxsplit=1)[1].strip() for l in r.stdout.splitlines() if l.strip()]
run_tokens = ("r126", "r125-watch-sweep28", "r125-headline", "watch-sweep28",
              "clone-sweep28", "prefire-sweep28", "check-sweep28",
              "probe-r126-needles", "NOTES.md", "CLAIMS.json",
              "abs-2609.38645", "gh-repo-watch")
bad = [f for f in files if not any(t in f for t in run_tokens)]
check("G tree carries only r126-run files", not bad, str(bad))

print("\nSUMMARY:", "ALL GREEN" if not fails else f"REDS: {fails}")
sys.exit(0 if not fails else 1)