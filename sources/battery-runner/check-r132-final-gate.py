"""check-r132-final-gate.py — RUN 132's final gate (the registered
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


# G1: NOTES r132 entry exists exactly once, above the r131 first copy
data = open(f"{REP}/NOTES.md", "rb").read()
needle132 = b"# 2026-10-16, research cron run 132"
needle131 = (b"# 2026-10-16, research cron run 131 (~02:0x-0x:xx AEDT) "
             b"\xe2\x80\x94 RUN-131: THE PHANTOM-RUN INTERCEPTED (D91) + "
             b"SWEEP-32\n")
pos132 = data.find(needle132)
pos131 = data.find(needle131)
check("G1a r132 entry exactly once", data.count(needle132) == 1)
check("G1b above r131 first copy", 0 < pos132 < pos131,
      f"{pos132} < {pos131}")
tline_ok = (b"(elapsed since last entry: 2h 1m; gap-cause: sleep/wake "
            b"events inside gap") in data[pos132:pos131]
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

# G2: HANDOFF r132 prepend on top
hd = open(f"{REP}/HANDOFF.md", "rb").read()
check("G2 HANDOFF r132 block on top",
      hd.startswith(b"# 2026-10-16, research cron run 132"))

# G3: tree clean (the gate file itself untracked at bootstrap)
r = subprocess.run(["git", "status", "--porcelain"], cwd=REP,
                   capture_output=True, text=True)
lines = [l for l in r.stdout.splitlines() if l.strip()]
check("G3 tree clean of run files (self-bootstrap: clears at this "
      "commit)",
      len(lines) <= 1 and all("check-r132-final-gate" in l
                              for l in lines),
      f"{len(lines)} dirty at first read; the gate file itself untracked")

# G4: claims rows 113, last row's name + sha chain
claims = json.load(open(f"{REP}/sources/battery-runner/CLAIMS.json"))
check("G4a claims rows==113", len(claims) == 113, str(len(claims)))
check("G4b last row name", claims[-1]["name"] ==
      "battery-P6-r132-sweep33-lu-full-read-d92-release-instrument")
try:
    shas = json.load(open("/Users/curtisfox/.hermes/cache/scratch/"
                          "r132-shas.json"))
    check("G4c sha chain", claims[-1]["sha_prev"][:12] == shas["pre"],
          claims[-1]["sha_prev"])
    check("G4c2 sha chain post", shas["post"] == "6ddb38e6726f"
          and shas["rows"] == 113, str(shas))
except FileNotFoundError:
    check("G4c sha chain (shas file)", False, "r132-shas.json MISSING")
check("G4d B88 length gate", len(claims[-1]["headline"]) <= 2900
      and all(len(c) <= 950 for c in claims[-1]["claims"]), "")

# G5: the capture suite committed
files = [
    "watch-sweep33-r130.py", "clone-sweep33-r130.py",
    "prefire-sweep33-r130.py", "check-sweep33-clone-scope-r130.py",
    "check-sweep33-record-r130.py",
    "results/r130-watch-sweep33.json", "results/r130-headline.json",
    "watch-citations-r132.py", "check-citations-r132.py",
    "zero-stem-census-r132.py", "pin-2601-10387-release-r132.py",
    "append-claims-r132.py", "append-notes-r132.py", "stage-row-r132.py",
    "append-design-r132.py", "lint-r132.py", "prepend-handoff-r132.py"]
HERE = f"{REP}/sources/battery-runner"
for cap in files:
    p = f"{HERE}/{cap}"
    check(f"G5 {cap}", os.path.exists(p) and os.path.getsize(p) > 200)
check("G5x citation watch committed",
      os.path.exists(f"{REP}/sources/harness-probe/sweep-2026-10/"
                     "citation-watches-r132.json")
      and os.path.getsize(f"{REP}/sources/harness-probe/sweep-2026-10/"
                          "citation-watches-r132.json") > 500)
check("G5y the Lu render committed",
      os.path.getsize(f"{REP}/sources/harness-probe/sweep-2026-10/"
                      "lu-2601-10387-full-render-r132.md") > 45000)
check("G5z the release pin files committed",
      os.path.getsize(f"{REP}/sources/harness-probe/sweep-2026-10/"
                      "lu-assistant-axis-README-r132.md") > 5000
      and os.path.getsize(f"{REP}/sources/harness-probe/sweep-2026-10/"
                          "lu-assistant-axis-release-r132.json") > 1000)

# G6: the sweep-33 record's load-bearing numbers at gate level
rec = json.load(open(f"{HERE}/results/r130-watch-sweep33.json"))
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
          for k in ("org",)) and
      all(v.get("err") is None for v in rec["route_law_probes"].values())
      and all(v.get("err") is None
              for v in rec["tokenhead_direct"].values()))
check("G6f counters", rec["run"] == 130 and rec["sweep_n"] == 33
      and rec["maintenance_read_n"] == 27)

# G7: the D92 + Lu + pins state
rel = json.load(open(f"{REP}/sources/harness-probe/sweep-2026-10/"
                     "lu-assistant-axis-release-r132.json"))
check("G7a release meta", rel["repo_meta"]["full_name"] ==
      "safety-research/assistant-axis"
      and rel["repo_meta"]["stars"] == 178
      and rel["repo_meta"]["pushed_at"] == "2026-01-20T01:35:44Z")
check("G7b release tree 10 entries",
      rel["tree_watch"]["n_entries"] == 10)
check("G7c readme persisted",
      rel["readme"]["bytes"] == 8908)
# the zero-stem census read (its OUTPUT was print-only; re-derive the
# counts from the committed bytes)
lu_txt = open(f"{REP}/sources/harness-probe/sweep-2026-10/"
              "lu-2601-10387-full-render-r132.md",
              encoding="utf-8").read().lower()
rm_txt = open(f"{REP}/sources/harness-probe/sweep-2026-10/"
              "lu-assistant-axis-README-r132.md",
              encoding="utf-8").read().lower()
stems = ["provenance", "which harness", "session", "compaction",
         "context window"]
lu_nonzero = {t: lu_txt.count(t) for t in stems if lu_txt.count(t)}
rm_nonzero = {t: rm_txt.count(t) for t in stems if rm_txt.count(t)}
check("G7d zero-stem census ZERO (render + README, load-bearing stems)",
      not lu_nonzero and not rm_nonzero, f"{lu_nonzero} {rm_nonzero}")
check("G7e D92 recorded in the NOTES entry (the E-RED rev: the landed "
      "needle is 'D92 REGISTERED' without bracket, per r131 D89 "
      "precedent)",
      b"D92 REGISTERED" in data[pos132:pos131]
      and b"ELEVENTH" in data[pos132:pos131])
check("G7f the position-not-delta law in the NOTES entry",
      b"POSITION-NOT-DELTA" in data[pos132:pos131].upper())

# G8: the [P-B11a] design block committed (+ [P-B11] intact)
dsgn = open(f"{REP}/sources/harness-probe/HARNESS-PROBE-DESIGN.md",
            "rb").read()
check("G8a [P-B11] exactly once", dsgn.count(b"[P-B11]") == 1)
check("G8b [P-B11a] exactly once", dsgn.count(b"[P-B11a]") == 1)
check("G8c [D92 in the design block", dsgn.count(b"[D92") == 1)
check("G8d the P-B11 falsifier intact",
      b"co-movement of the OPPOSITE SIGN" in dsgn)
check("G8e the P-B11a design falsifier intact",
      b"paired face cannot be measured independently" in dsgn)
check("G8f the tail provenance line intact",
      dsgn.rstrip().endswith(b"priority 5(c)."),
      dsgn[-60:].decode("utf-8", "replace"))

# G9: watches state
cw = json.load(open(f"{REP}/sources/harness-probe/sweep-2026-10/"
                    "citation-watches-r132.json"))
check("G9 persona-bayes 404/404 (fourth week)",
      cw["persona_bayes_blogpost_api"]["status"] == 404
      and cw["persona_bayes_blogpost_html"]["status"] == 404)
check("G9 latent-compaction forks==0",
      cw["latent_compaction"]["forks_count"] == 0)
check("G9 companion tree sha byte-equal",
      cw["companion_tree_watch"]["tree_sha"] ==
      "75a74cd033db74ff10fcac83e13a75ce6efd248b")
check("G9 fetches==8", cw["fetches"] == 8, str(cw["fetches"]))

print()
if fails:
    print(f"FINAL GATE RED ({len(fails)}):")
    for f_ in fails:
        print(" -", f_)
    sys.exit(1)
print("FINAL GATE GREEN — run 132 landed complete (the registered "
      "r114/r122 order held; the bootstrap shape was G3 alone)")