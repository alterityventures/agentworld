#!/usr/bin/env python3
"""check-r126-final-gate.py — RUN 126's final gate (the self-bootstrap
form, per the registered r114/r115/r122/r123/r124/r125 pattern): the run's
COMPLETE landing state verified at gate level — NOTES entry, HANDOFF
prepend, claims row, the sweep-28 record + its checkers, the
citation-watch captures. The ONLY expected RED at the bootstrap state =
G3 (tree-clean) — the gate file itself is untracked at first read; it
clears at this gate's own commit. Cross-run continuity is NOT this
gate's business (the D78 rev-2 rule) — the run's own lint-r126 +
check-sweep28-record-r125 re-derived the invariants at landing."""
import json, os, re, subprocess, sys

REP = '/Users/curtisfox/agentworld'
fails = []

def check(name, cond, detail=""):
    print(("OK " if cond else "FAIL ") + name + ((" " + detail) if detail else ""))
    if not cond:
        fails.append(name)

# G1: NOTES r126 entry exists exactly once, above the r125 first copy
data = open(f"{REP}/NOTES.md", "rb").read()
needle126 = b"# 2026-10-15, research cron run 126"
needle125 = ("# 2026-10-15, research cron run 125 (~17:1x-18:3x AEDT) "
             "\u2014 SWEEP-27 LANDED\n").encode()
pos126 = data.find(needle126)
pos125 = data.find(needle125)
check("G1a r126 entry exactly once", data.count(needle126) == 1)
check("G1b above r125 first copy", 0 < pos126 < pos125,
      f"{pos126} < {pos125}")
# G1c: temporal line in-block
tline_ok = b"(elapsed since last entry: 1h 10m; gap-cause: run-adjacent (<2h))" in data[pos126:pos125]
check("G1c temporal line verbatim in-block", tline_ok)
# G1d: no placeholder residue
check("G1d no placeholder residue", b"%%TEMPORAL-LINE%%" not in data)

# G2: HANDOFF r126 prepend on top
hd = open(f"{REP}/HANDOFF.md", "rb").read()
check("G2 HANDOFF r126 block on top",
      hd.startswith(b"# 2026-10-15, research cron run 126"))

# G3: tree clean (expected RED at bootstrap)
r = subprocess.run(["git", "status", "--porcelain"], cwd=REP,
                   capture_output=True, text=True)
n_dirty = len([l for l in r.stdout.splitlines() if l.strip()])
check("G3 tree clean (self-bootstrap: clears at this commit)", n_dirty == 0,
      f"{n_dirty} dirty at first read; the gate file itself untracked")

# G4: claims rows 107, last row's name + sha chain
claims = json.load(open(f"{REP}/sources/battery-runner/CLAIMS.json"))
check("G4a claims rows==107", len(claims) == 107, str(len(claims)))
check("G4b last row name", claims[-1]["name"] ==
      "battery-P6-r126-sweep28-citation-watch")
try:
    shas = json.load(open("/Users/curtisfox/.hermes/cache/scratch/"
                          "r126-shas.json"))
    check("G4c sha chain", claims[-1]["sha_prev"][:12] == shas["pre"],
          claims[-1]["sha_prev"])
except FileNotFoundError:
    check("G4c sha chain (shas file)", False, "r126-shas.json MISSING")

# G5: the sweep-28 record's certificate legs (from the committed record)
rec = json.load(open(f"{REP}/sources/battery-runner/results/"
                     "r125-watch-sweep28.json"))
check("G5a org 5,136 0/0", rec["org"]["unique"] == 5136
      and rec["org"]["n_new"] == 0 and rec["org"]["n_gone"] == 0)
c = rec["fetch_census"]
s = (c["org"] + c["route_legs"] + c["certified"] + c["certificate_set"]
     + c["tokenhead_direct"] + c["d1_cell"] + c["upstream_live"])
check("G5b census 36", s == c["total"] == 36, str(s))
check("G5c epoch chain", rec.get("epoch_chain_equal") is True)
check("G5d tokenhead cert", rec.get("tokenhead_certificate_holds") is True)
check("G5e counters 125/28/22", rec["run"] == 125 and rec["sweep_n"] == 28
      and rec["maintenance_read_n"] == 22)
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
check("G5k r124 chain member", rec.get("new_legs_r124_set_equal") ==
      {"qwen06": True, "qwen4b": True, "qwen14b": True})

# G6: the 2_epoch live capture rides the record (4,678, byte-exact)
cap = rec["sweep15_certificate_legs"]["2_epoch"]["captured_ids_full"]
check("G6 2_epoch capture n=4,678", len(cap) == 4678)

# G7: the citation-watch captures committed
for cap_file, kind in (
        ("abs-2609.38645-canonical-r126.html", "abs canonical"),
        ("abs-2609.38645v2-recheck-r126.html", "abs v2"),
        ("gh-repo-watch-matcha-r126.json", "gh matcha"),
        ("gh-repo-watch-shardsae-r126.json", "gh shardsae")):
    p = f"{REP}/sources/harness-probe/sweep-2026-10/{cap_file}"
    check(f"G7 {kind} committed", os.path.exists(p) and
          os.path.getsize(p) > 50, cap_file)
gh_m = json.load(open(f"{REP}/sources/harness-probe/sweep-2026-10/"
                      "gh-repo-watch-matcha-r126.json"))
gh_s = json.load(open(f"{REP}/sources/harness-probe/sweep-2026-10/"
                      "gh-repo-watch-shardsae-r126.json"))
check("G8 both gh watches total_count 0",
      gh_m.get("total_count") == 0 and gh_s.get("total_count") == 0)

# G9: the five sweep-28 instruments on disk
HERE = f"{REP}/sources/battery-runner"
for m in ("watch-sweep28-r125.py", "clone-sweep28-r125.py",
          "prefire-sweep28-r125.py", "check-sweep28-clone-scope-r125.py",
          "check-sweep28-record-r125.py"):
    check(f"G9 {m}", os.path.exists(f"{HERE}/{m}")
          and os.path.getsize(f"{HERE}/{m}") > 500)

# G10: the r126 producers + the committed probe
for m in ("stage-row-r126.py", "append-claims-r126.py",
          "append-notes-r126.py", "lint-r126.py", "prepend-handoff-r126.py",
          "probe-r126-needles.py"):
    check(f"G10 {m}", os.path.exists(f"{HERE}/{m}")
          and os.path.getsize(f"{HERE}/{m}") > 300)

# G11: the r125 lineage still loads (the chain's parent re-read)
import json as j
p125 = j.load(open(f"{HERE}/results/r124-watch-sweep27.json"))
check("G11 r124 record still reads (the parent's own register)",
      p125["run"] == 124 and p125["sweep_n"] == 27)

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
print("FINAL GATE GREEN — run 126 landed (the citation-watch + sweep-28 "
      "generation)")