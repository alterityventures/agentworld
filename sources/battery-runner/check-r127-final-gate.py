#!/usr/bin/env python3
"""check-r127-final-gate.py — RUN 127's final gate (the self-bootstrap
form, per the registered r114/r115/r122/r123/r124/r125/r126 pattern): the
run's COMPLETE landing state verified at gate level — NOTES entry, HANDOFF
prepend, claims row, the sweep-29 record + its checkers, the
compaction-altitudes captures. The ONLY expected RED at the bootstrap
state = G3 (tree-clean) — the gate file itself is untracked at first
read; it clears at this gate's own commit. Cross-run continuity is NOT
this gate's business (the D78 rev-2 rule) — the run's own lint-r127 +
check-sweep29-record-r126 re-derived the invariants at landing."""
import json, os, re, subprocess, sys

REP = '/Users/curtisfox/agentworld'
fails = []

def check(name, cond, detail=""):
    print(("OK " if cond else "FAIL ") + name + ((" " + detail) if detail else ""))
    if not cond:
        fails.append(name)

# G1: NOTES r127 entry exists exactly once, above the r126 first copy
data = open(f"{REP}/NOTES.md", "rb").read()
needle127 = b"# 2026-10-15, research cron run 127"
needle126 = ("# 2026-10-15, research cron run 126 (~18:3x-1x:xx AEDT) "
             "\u2014 SWEEP-28 LANDED\n").encode()
pos127 = data.find(needle127)
pos126 = data.find(needle126)
check("G1a r127 entry exactly once", data.count(needle127) == 1)
check("G1b above r126 first copy", 0 < pos127 < pos126,
      f"{pos127} < {pos126}")
# G1c: temporal line in-block
tline_ok = b"(elapsed since last entry: 1h 14m; gap-cause: run-adjacent (<2h))" in data[pos127:pos126]
check("G1c temporal line verbatim in-block", tline_ok)
# G1d: no placeholder residue
check("G1d no placeholder residue", b"%%TEMPORAL-LINE%%" not in data)

# G2: HANDOFF r127 prepend on top
hd = open(f"{REP}/HANDOFF.md", "rb").read()
check("G2 HANDOFF r127 block on top",
      hd.startswith(b"# 2026-10-15, research cron run 127"))

# G3: tree clean (expected RED at bootstrap)
r = subprocess.run(["git", "status", "--porcelain"], cwd=REP,
                   capture_output=True, text=True)
n_dirty = len([l for l in r.stdout.splitlines() if l.strip()])
check("G3 tree clean (self-bootstrap: clears at this commit)", n_dirty == 0,
      f"{n_dirty} dirty at first read; the gate file itself untracked")

# G4: claims rows 108, last row's name + sha chain
claims = json.load(open(f"{REP}/sources/battery-runner/CLAIMS.json"))
check("G4a claims rows==108", len(claims) == 108, str(len(claims)))
check("G4b last row name", claims[-1]["name"] ==
      "battery-P6-r127-sweep29-compaction-altitudes")
try:
    shas = json.load(open("/Users/curtisfox/.hermes/cache/scratch/"
                          "r127-shas.json"))
    check("G4c sha chain", claims[-1]["sha_prev"][:12] == shas["pre"],
          claims[-1]["sha_prev"])
except FileNotFoundError:
    check("G4c sha chain (shas file)", False, "r127-shas.json MISSING")

# G5: the sweep-29 record's certificate legs (from the committed record)
rec = json.load(open(f"{REP}/sources/battery-runner/results/"
                     "r126-watch-sweep29.json"))
check("G5a org 5,136 0/0", rec["org"]["unique"] == 5136
      and rec["org"]["n_new"] == 0 and rec["org"]["n_gone"] == 0)
c = rec["fetch_census"]
s = (c["org"] + c["route_legs"] + c["certified"] + c["certificate_set"]
     + c["tokenhead_direct"] + c["d1_cell"] + c["upstream_live"])
check("G5b census 36", s == c["total"] == 36, str(s))
check("G5c epoch chain", rec.get("epoch_chain_equal") is True)
check("G5d tokenhead cert", rec.get("tokenhead_certificate_holds") is True)
check("G5e counters 126/29/23", rec["run"] == 126 and rec["sweep_n"] == 29
      and rec["maintenance_read_n"] == 23)
hbr = rec["hole_block_census_rider"]
check("G5f hole rider 30/9/21/0/0",
      (hbr["rows_with_holes"], hbr["singleton"], hbr["multi_block"],
       hbr["head_blocked_n"], hbr["tail_blocked_n"]) == (30, 9, 21, 0, 0))
check("G5g d25 (27,25)",
      (rec["d25_probe"]["live_f2_n"], rec["d25_probe"]["search_count"])
      == (27, 25))
check("G5h d1 (2262,2162)",
      (rec["d1_closure"]["search_count"], rec["d1_closure"]["pred_law"])
      == (2262, 2162))
check("G5i naming NO-CHANGE 70/469",
      rec["naming_era_live"]["live_listed_n"] ==
      {"meta-llama": 70, "Qwen": 469}
      and rec["naming_era_live"]["verdict"] == "NO-CHANGE upstream")
check("G5j law-fit 14/14", rec["law_fit_exact_n"] == 14
      and not rec["law_fit_misses"])
check("G5k r125 chain member", rec.get("new_legs_r125_set_equal") ==
      {"qwen06": True, "qwen4b": True, "qwen14b": True})

# G6: the 2_epoch live capture rides the record (4,678, byte-exact)
cap = rec["sweep15_certificate_legs"]["2_epoch"]["captured_ids_full"]
check("G6 2_epoch capture n=4,678", len(cap) == 4678)

# G7: the compaction-altitudes captures committed
for cap_file in ("lc-src-selection-r127.py", "lc-src-eviction-r127.py",
                 "lc-src-runner-r127.py", "lc-src-run-r127.py",
                 "lc-src-README-r127.md", "abs-2610.20582-r127.md",
                 "pin-2610.20582-release-read-r127.md",
                 "pin-2601.10387-assistant-axis-r127.md",
                 "arxiv-csLG-window2-2026-10-13_15-head.md",
                 "gh-forkwatch-kt-r127.json", "gh-uab-state-r127.json",
                 "gh-repo-watch-latentcompaction-r127.json",
                 "gh-repo-latentcompaction-tree-r127.json",
                 "lc-pkg-tree-r127.json"):
    p = f"{REP}/sources/harness-probe/sweep-2026-10/{cap_file}"
    check(f"G7 {cap_file}", os.path.exists(p) and os.path.getsize(p) > 200)

# G8: the fork watch's shape (the three dead mirrors present, fork:True)
fw = json.load(open(f"{REP}/sources/harness-probe/sweep-2026-10/"
                    "gh-forkwatch-kt-r127.json"))
names = {i["full_name"]: (i.get("fork"), i.get("pushed_at"))
         for i in fw.get("items", [])}
dead = [(n, f, p) for n, (f, p) in names.items()
        if n.startswith(("mrcloudchase/", "Pshyam17/",
                         "agent-memory-atlas-archive/"))
        and f is True and p == "2026-08-25T23:20:32Z"]
check("G8 three dead kt mirrors recorded (fork=True, pushed_at canonical)",
      len(dead) == 3, str([d[0] for d in dead]))

# G9: the five sweep-29 instruments on disk
HERE = f"{REP}/sources/battery-runner"
for m in ("watch-sweep29-r126.py", "clone-sweep29-r126.py",
          "prefire-sweep29-r126.py", "check-sweep29-clone-scope-r126.py",
          "check-sweep29-record-r126.py"):
    check(f"G9 {m}", os.path.exists(f"{HERE}/{m}")
          and os.path.getsize(f"{HERE}/{m}") > 500)

# G10: the r127 producers + the committed probes
for m in ("stage-row-r127.py", "append-claims-r127.py",
          "append-notes-r127.py", "lint-r127.py", "prepend-handoff-r127.py",
          "probe-r127-needles.py", "fix-r127-linkesc.py",
          "check-r127-appends.py"):
    check(f"G10 {m}", os.path.exists(f"{HERE}/{m}")
          and os.path.getsize(f"{HERE}/{m}") > 300)

# G11: the r126 lineage still loads (the chain's parent re-read)
p126 = json.load(open(f"{HERE}/results/r125-watch-sweep28.json"))
check("G11 r125 record still reads (the parent's own register)",
      p126["run"] == 125 and p126["sweep_n"] == 28)

# G12: D82 poison state intact
needle121 = ("# 2026-10-15, research cron run 121 (~09:1x-10:2x AEDT) "
             "\u2014 SWEEP-23 + THE\n").encode()
check("G12 D82 r121 poison count==2 intact", data.count(needle121) == 2)

print()
if fails:
    print(f"FINAL GATE RED ({len(fails)}):")
    for f_ in fails:
        print(" -", f_)
    sys.exit(1)
print("FINAL GATE GREEN — run 127 landed (the compaction-altitudes + "
      "sweep-29 generation)")