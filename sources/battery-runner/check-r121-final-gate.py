"""check-r121-final-gate.py — RUN 121's final gate (the self-bootstrap
form, the r114-r120 protocol: the gate lands AFTER the content commit,
committing last; the only RED expected at its own first run = tree-clean
while the gate file itself is untracked — clears at the bootstrap
commit). Instruments of THIS run's landing state (the D78 rule: a final
gate is an instrument of its RUN, not of the REPO).

Legs:
 A. claims rows==102 + last name + sha chain f2919ee4f4a6 (the row-102
    producer's own chain);
 B. the NOTES needles: r121 above r120, the temporal line verbatim
    (1h 9m), the whitespace-subfamily + proprioception-full-read +
    B-PROP-1-0.6 + chains-eleven headings, the owned-module needle, no
    placeholder residue;
 C. HANDOFF r121-first + r120 intact;
 D. the four r121 artifacts nonzero (the sweep record + headline + the
    PDF capture + the full-read pin);
 E. the tip on main + the r121 CONTENT commit touched NOTES+CLAIMS;
 F. the sweep record's own certificate arithmetic re-read at the gate
    level (census 36 = 6+14+5+4+3+1+3, org 5,136 exactly 0/0,
    tokenhead+epoch chain forms TRUE, counters run-120/sweep-23/
    maintenance-17, the em-dash census parent==child at the module
    level).
"""
import json, os, subprocess, sys, hashlib

REP = "/Users/curtisfox/agentworld"
fails = []

def check(name, cond, detail=""):
    print(("OK " if cond else "FAIL ") + name + ((" " + detail) if detail else ""))
    if not cond:
        fails.append(name)

# --- A: claims ---
claims = json.load(open(f"{REP}/sources/battery-runner/CLAIMS.json"))
check("A1 claims rows==102", len(claims) == 102, str(len(claims)))
check("A2 last row name", claims[-1]["name"] ==
      "battery-P6-r121-sweep23-whitespace-subfamily-proprioception-fullread", "")
check("A3 sha chain f2919ee4f4a6", claims[-1]["sha_prev"].startswith("f2919ee4f4a6"),
      claims[-1]["sha_prev"])

# --- B: NOTES needles ---
data = open(f"{REP}/NOTES.md", "rb").read()
needle120 = ("# 2026-10-15, research cron run 120 (~06:5x-08:0x AEDT) "
             "\u2014 SWEEP-22 + THE\n").encode()
needle121 = b"# 2026-10-15, research cron run 121"
pos120 = data.find(needle120)
pos121 = data.find(needle121)
check("B1 r120 heading count==1", data.count(needle120) == 1,
      str(data.count(needle120)))
check("B2 r121 sits above r120", 0 < pos121 < pos120,
      f"{pos121} < {pos120}")
entry = data[pos121:pos120]
temporal = b"(elapsed since last entry: 1h 9m; gap-cause: run-adjacent (<2h))"
check("B3 temporal line verbatim", temporal in entry, "")
for tok in (b"WHITESPACE SUBFAMILY", b"PROPRIOCEPTION FULL READ",
            b"B-PROP-1 0.55 -> 0.6", b"chains ELEVEN"):
    check(f"B4 entry carries {tok.decode()}", tok in entry, "")
check("B5 owned-module needle", b"watch-sweep23-r120.py" in entry, "")
check("B6 no placeholder residue", b"%%TEMPORAL-LINE%%" not in data, "")

# --- C: HANDOFF ---
h = open(f"{REP}/HANDOFF.md", "rb").read()
check("C1 HANDOFF r121-first", b"research cron run 121" in h[:400], "")
check("C2 HANDOFF r120 intact", b"research cron run 120" in h[:8000], "")

# --- D: artifacts ---
arts = ["sources/battery-runner/results/r120-watch-sweep23.json",
        "sources/battery-runner/results/r120-headline.json",
        "sources/harness-probe/sweep-2026-10/2610.17495.pdf",
        "sources/harness-probe/sweep-2026-10/pin-2610.17495-full-read.md",
        "sources/battery-runner/watch-sweep23-r120.py",
        "sources/battery-runner/prefire-sweep23-r120.py"]
ok = all(os.path.getsize(f"{REP}/{a}") > 500 for a in arts)
check("D artifacts exist nonzero", ok, "")

# --- E: tip + content commit ---
r = subprocess.run(["git", "rev-parse", "--abbrev-ref", "HEAD"], cwd=REP,
                   capture_output=True, text=True)
check("E1 tip on main", r.stdout.strip() == "main", r.stdout.strip())
r2 = subprocess.run(["git", "log", "--format=%H %s", "-20"], cwd=REP,
                    capture_output=True, text=True)
content = [l for l in r2.stdout.splitlines() if "RUN 121" in l]
check("E2 the r121 content commit is in history with RUN 121",
      bool(content) and content[0].startswith("e18b5f0"),
      (content[0][:60] if content else "none"))
r3 = subprocess.run(["git", "show", "--name-only", "--format=",
                     "e18b5f0"], cwd=REP, capture_output=True, text=True)
touched = r3.stdout
check("E3 content commit touched NOTES",
      "NOTES.md" in touched, "")
check("E4 content commit touched CLAIMS",
      "CLAIMS.json" in touched, "")

# --- F: the sweep record's certificate arithmetic ---
rec = json.load(open(f"{REP}/sources/battery-runner/results/r120-watch-sweep23.json"))
c = rec["fetch_census"]
s = (c["org"] + c["route_legs"] + c["certified"] + c["certificate_set"]
     + c["tokenhead_direct"] + c["d1_cell"] + c["upstream_live"])
check("F1 census arithmetic 36", s == c["total"] == 36, str(s))
check("F2 org 5,136 exactly 0/0", rec["org"]["unique"] == 5136
      and rec["org"]["n_new"] == 0 and rec["org"]["n_gone"] == 0, "")
check("F3 epoch chain TRUE", rec.get("epoch_chain_equal") is True, "")
check("F4 tokenhead cert TRUE", rec.get("tokenhead_certificate_holds") is True, "")
check("F5 counters run-120/sweep-23/maint-17",
      rec["run"] == 120 and rec["sweep_n"] == 23
      and rec["maintenance_read_n"] == 17, "")
# the em-dash census at the module level (the leg-11 form, re-read)
psrc = open(f"{REP}/sources/battery-runner/watch-sweep22-r119.py",
            encoding="utf-8").read()
csrc = open(f"{REP}/sources/battery-runner/watch-sweep23-r120.py",
            encoding="utf-8").read()
paren, child = psrc.count("\u2014"), csrc.count("\u2014")
check("F6 em-dash census delta-0 (parent==child)", paren == child,
      f"parent {paren} == child {child}")

# --- tree-clean (expected RED at first run: the gate's own file untracked) ---
r4 = subprocess.run(["git", "status", "--porcelain"], cwd=REP,
                    capture_output=True, text=True)
untracked = [l for l in r4.stdout.splitlines() if l.strip()]
bad = [l for l in untracked if "check-r121-final-gate" not in l]
check("G tree clean except the gate itself", not bad, str(bad))

print()
if fails:
    print(f"FINAL GATE RED ({len(fails)}):")
    for f_ in fails:
        print(" -", f_)
    sys.exit(1)
print("FINAL GATE GREEN — run 121 landing state verified")