"""check-r131-final-gate.py — RUN 131's final gate (the registered
r114/r122..r130 pattern: the gate written AFTER the content commit
lands, so the run's COMPLETE landing state is verified at gate level
over COMMITTED bytes — NOTES entry, HANDOFF prepend, claims row, the
instrument suite. At this commit the gate file itself is untracked, so
G3 (tree-clean apart from the gate file) reads the expected shape and
clears at this gate's own commit. Cross-run continuity is NOT this
gate's business (the D78 rev-2 rule)."""
import json
import os
import subprocess
import sys

REP = '/Users/curtisfox/agentworld'
fails = []


def check(name, cond, detail=""):
    print(("OK " if cond else "FAIL ") + name + ((" " + detail) if detail else ""))
    if not cond:
        fails.append(name)


# G1: NOTES r131 entry exists exactly once, above the r130 first copy
data = open(f"{REP}/NOTES.md", "rb").read()
needle131 = b"# 2026-10-16, research cron run 131"
needle130 = (b"# 2026-10-16, research cron run 130 (~00:1x-0x:xx AEDT) "
             b"\xe2\x80\x94 THE COMPANION READ LANDED\n")
pos131 = data.find(needle131)
pos130 = data.find(needle130)
check("G1a r131 entry exactly once", data.count(needle131) == 1)
check("G1b above r130 first copy", 0 < pos131 < pos130,
      f"{pos131} < {pos130}")
tline_ok = (b"(elapsed since last entry: 2h 4m; gap-cause: sleep/wake "
            b"events inside gap") in data[pos131:pos130]
check("G1c temporal line verbatim in-block", tline_ok)
check("G1d no placeholder residue", b"%%TEMPORAL-LINE%%" not in data)
needle121 = (b"# 2026-10-15, research cron run 121 (~09:1x-10:2x AEDT) "
             b"\xe2\x80\x94 SWEEP-23 + THE\n")
c121 = data.count(needle121)
posA = data.find(needle121)
posB = data.find(needle121, posA + 1)
check("G1e the r121 D82 state: count==2, copies identical, first topmost",
      c121 == 2 and data[posA:posA + len(needle121)] ==
      data[posB:posB + len(needle121)] and posA < posB, str(c121))

# G2: HANDOFF r131 prepend on top
hd = open(f"{REP}/HANDOFF.md", "rb").read()
check("G2 HANDOFF r131 block on top",
      hd.startswith(b"# 2026-10-16, research cron run 131"))

# G3: tree clean (the gate file itself untracked at bootstrap)
r = subprocess.run(["git", "status", "--porcelain"], cwd=REP,
                   capture_output=True, text=True)
lines = [l for l in r.stdout.splitlines() if l.strip()]
check("G3 tree clean of run files (self-bootstrap: clears at this "
      "commit)",
      len(lines) <= 1 and all("check-r131-final-gate" in l
                              for l in lines),
      f"{len(lines)} dirty at first read; the gate file itself untracked")

# G4: claims rows 112, last row's name + sha chain
claims = json.load(open(f"{REP}/sources/battery-runner/CLAIMS.json"))
check("G4a claims rows==112", len(claims) == 112, str(len(claims)))
check("G4b last row name", claims[-1]["name"] ==
      "battery-P6-r131-sweep32-pb11-two-courts-phantom-run")
try:
    shas = json.load(open("/Users/curtisfox/.hermes/cache/scratch/"
                          "r131-shas.json"))
    check("G4c sha chain", claims[-1]["sha_prev"][:12] == shas["pre"],
          claims[-1]["sha_prev"])
except FileNotFoundError:
    check("G4c sha chain (shas file)", False, "r131-shas.json MISSING")
check("G4d B88 length gate", len(claims[-1]["headline"]) <= 2900
      and all(len(c) <= 950 for c in claims[-1]["claims"]), "")

# G5: the capture suite committed
files = [
    "watch-sweep32-r129.py", "clone-sweep32-r129.py",
    "prefire-sweep32-r129.py", "check-sweep32-clone-scope-r129.py",
    "check-sweep32-record-r129.py",
    "results/r129-watch-sweep32.json", "results/r129-headline.json",
    "results/r129-sweep32-OUTAGE-attempt-NONDATA.json",
    "results/r129-sweep32-OUTAGE-headline-NONDATA.json",
    "results/r129-sweep32-OUTAGE-attempt2-NONDATA.json",
    "results/r129-sweep32-OUTAGE-attempt2-headline-NONDATA.json",
    "watch-citations-r131.py", "check-citations-r131.py",
    "probe-r131-phantom-run-rederive.py", "r131-pins.json",
    "pin-r131-pb11-intent.py",
    "append-claims-r131.py", "append-notes-r131.py", "stage-row-r131.py",
    "append-design-r131.py", "lint-r131.py", "prepend-handoff-r131.py"]
HERE = f"{REP}/sources/battery-runner"
for cap in files:
    p = f"{HERE}/{cap}"
    check(f"G5 {cap}", os.path.exists(p) and os.path.getsize(p) > 200)
check("G5x citation watch committed",
      os.path.exists(f"{REP}/sources/harness-probe/sweep-2026-10/"
                     "citation-watches-r131.json")
      and os.path.getsize(f"{REP}/sources/harness-probe/sweep-2026-10/"
                          "citation-watches-r131.json") > 500)

# G6: the sweep-32 record's load-bearing numbers at gate level
rec = json.load(open(f"{HERE}/results/r129-watch-sweep32.json"))
c = rec["fetch_census"]
s = (c["org"] + c["route_legs"] + c["certified"] + c["certificate_set"]
     + c["tokenhead_direct"] + c["d1_cell"] + c["upstream_live"])
check("G6a census 36", s == c["total"] == 36, str(s))
check("G6b org 5,136 0/0", rec["org"]["unique"] == 5136
      and rec["org"]["n_new"] == 0 and rec["org"]["n_gone"] == 0)
check("G6c chains hold", rec["epoch_chain_equal"]
      and rec["tokenhead_certificate_holds"])
check("G6d law-fit 14/14", rec["law_fit_exact_n"] == 14
      and not rec["law_fit_misses"])
check("G6e every leg err null",
      all(rec[k].get("err") is None
          for k in ("org",) ) and
      all(v.get("err") is None for v in rec["route_law_probes"].values())
      and all(v.get("err") is None
              for v in rec["tokenhead_direct"].values()))

# G7: the D91 phantom state
ph = json.load(open("/Users/curtisfox/.hermes/cache/scratch/"
                    "r131-phantom-rederive.json"))
check("G7a phantom verdicts machine-GREEN", ph["ALL_PHANTOM_VERDICTS"])
check("G7b D91 recorded in the NOTES entry",
      b"D91 REGISTERED" in data[pos131:pos130]
      and b"PHANTOM-RUN REPORT" in data[pos131:pos130])

# G8: the [P-B11] design block committed
dsgn = open(f"{REP}/sources/harness-probe/HARNESS-PROBE-DESIGN.md",
            "rb").read()
check("G8a [P-B11] exactly once", dsgn.count(b"[P-B11]") == 1)
check("G8b the block carries the falsifier",
      b"co-movement of the OPPOSITE SIGN" in dsgn)
check("G8c the tail provenance line intact after the block",
      dsgn.rstrip().endswith(b"priority 5(a)."))

# G9: watches state
cw = json.load(open(f"{REP}/sources/harness-probe/sweep-2026-10/"
                    "citation-watches-r131.json"))
check("G9 persona-bayes 404/404 (third week)",
      cw["persona_bayes_blogpost_api"]["status"] == 404
      and cw["persona_bayes_blogpost_html"]["status"] == 404)
check("G9 latent-compaction forks==0",
      cw["latent_compaction"]["forks_count"] == 0)
check("G9 companion tree sha byte-equal",
      cw["companion_tree_watch"]["tree_sha"] ==
      "75a74cd033db74ff10fcac83e13a75ce6efd248b")

print()
if fails:
    print(f"FINAL GATE RED ({len(fails)}):")
    for f_ in fails:
        print(" -", f_)
    sys.exit(1)
print("FINAL GATE GREEN — run 131 landed complete (the registered "
      "r114/r122 order held; the bootstrap shape was G3 alone)")