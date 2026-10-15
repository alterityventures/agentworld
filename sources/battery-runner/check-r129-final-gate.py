"""check-r129-final-gate.py — RUN 129's final gate (the registered
r114/r122..r127 pattern RESUMED this generation: the gate written AFTER
the content commit lands, so the run's COMPLETE landing state is
verified at gate level over COMMITTED bytes — NOTES entry, HANDOFF
prepend, claims row, the sweep-31 record + its checkers, the asving
capture suite. The ONLY expected RED at the bootstrap state = G3
(tree-clean) — the gate file itself (and the prepend producer) sit
untracked/modified at first read; G3 clears at this gate's own commit.
Cross-run continuity is NOT this gate's business (the D78 rev-2 rule)
— the run's own lint-r129 + check-sweep31-record-r128 re-derived the
invariants at landing."""
import json, os, re, subprocess, sys

REP = '/Users/curtisfox/agentworld'
fails = []


def check(name, cond, detail=""):
    print(("OK " if cond else "FAIL ") + name + ((" " + detail) if detail else ""))
    if not cond:
        fails.append(name)


# G1: NOTES r129 entry exists exactly once, above the r128 first copy
data = open(f"{REP}/NOTES.md", "rb").read()
needle129 = b"# 2026-10-15, research cron run 129"
needle128 = ("# 2026-10-15, research cron run 128 (~21:0x-21:4x AEDT) "
             "\u2014 SWEEP-30 LANDED\n").encode()
pos129 = data.find(needle129)
pos128 = data.find(needle128)
check("G1a r129 entry exactly once", data.count(needle129) == 1)
check("G1b above r128 first copy", 0 < pos129 < pos128,
      f"{pos129} < {pos128}")
# G1c: temporal line in-block
tline_ok = (b"(elapsed since last entry: 32m; "
            b"gap-cause: run-adjacent (<2h))") in data[pos129:pos128]
check("G1c temporal line verbatim in-block", tline_ok)
# G1d: no placeholder residue
check("G1d no placeholder residue", b"%%TEMPORAL-LINE%%" not in data)
# G1e: the D82 ride-along (the r121 poison state, byte-identical x2)
needle121 = ("# 2026-10-15, research cron run 121 (~09:1x-10:2x AEDT) "
             "\u2014 SWEEP-23 + THE\n").encode()
c121 = data.count(needle121)
posA = data.find(needle121)
posB = data.find(needle121, posA + 1)
check("G1e the r121 D82 state: count==2, copies identical, first topmost",
      c121 == 2 and data[posA:posA + len(needle121)] ==
      data[posB:posB + len(needle121)] and posA < posB, str(c121))

# G2: HANDOFF r129 prepend on top
hd = open(f"{REP}/HANDOFF.md", "rb").read()
check("G2 HANDOFF r129 block on top",
      hd.startswith(b"# 2026-10-15, research cron run 129"))

# G3: tree clean (expected RED at bootstrap)
r = subprocess.run(["git", "status", "--porcelain"], cwd=REP,
                   capture_output=True, text=True)
lines = [l for l in r.stdout.splitlines() if l.strip()]
allowed = ("SOURCES-MASTER.md",)  # carbon's pre-existing edit, disclosed
unexpected = [l for l in lines
              if not any(a in l for a in allowed)]
check("G3 tree clean of run files (self-bootstrap: clears at this "
      "commit; carbon's SOURCES-MASTER.md edit disclosed-stable)",
      len(unexpected) == 0,
      f"{len(lines)} dirty at first read; the gate file itself untracked")

# G4: claims rows 110, last row's name + sha chain
claims = json.load(open(f"{REP}/sources/battery-runner/CLAIMS.json"))
check("G4a claims rows==110", len(claims) == 110, str(len(claims)))
check("G4b last row name", claims[-1]["name"] ==
      "battery-P6-r129-sweep31-persona-bayes-chase")
try:
    shas = json.load(open("/Users/curtisfox/.hermes/cache/scratch/"
                          "r129-shas.json"))
    check("G4c sha chain", claims[-1]["sha_prev"][:12] == shas["pre"],
          claims[-1]["sha_prev"])
except FileNotFoundError:
    check("G4c sha chain (shas file)", False, "r129-shas.json MISSING")
check("G4d B88 length gate", len(claims[-1]["headline"]) <= 2900
      and all(len(c) <= 950 for c in claims[-1]["claims"]), "")

# G5: the sweep-31 record's certificate legs (from the committed record)
rec = json.load(open(f"{REP}/sources/battery-runner/results/"
                     "r128-watch-sweep31.json"))
check("G5a org 5,136 0/0", rec["org"]["unique"] == 5136
      and rec["org"]["n_new"] == 0 and rec["org"]["n_gone"] == 0)
c = rec["fetch_census"]
s = (c["org"] + c["route_legs"] + c["certified"] + c["certificate_set"]
     + c["tokenhead_direct"] + c["d1_cell"] + c["upstream_live"])
check("G5b census 36", s == c["total"] == 36, str(s))
check("G5c epoch chain", rec.get("epoch_chain_equal") is True)
check("G5d tokenhead cert", rec.get("tokenhead_certificate_holds") is True)
check("G5e counters 128/31/25", rec["run"] == 128 and rec["sweep_n"] == 31
      and rec["maintenance_read_n"] == 25)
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
check("G5k r127 chain member", rec.get("new_legs_r127_set_equal") ==
      {"qwen06": True, "qwen4b": True, "qwen14b": True})

# G6: the 2_epoch live capture rides the record (4,678, byte-exact)
cap = rec["sweep15_certificate_legs"]["2_epoch"]["captured_ids_full"]
check("G6 2_epoch capture n=4,678", len(cap) == 4678)

# G7: the asving capture suite committed
for cap_file in ("gh-repo-asving-persona-bayes-r129.json",
                 "gh-repo-asving-candidates-r129.json",
                 "gh-repo-asving-chase-r129.json",
                 "gh-repo-asving-chase2-r129.json",
                 "gh-repo-asving-chase3-r129.json",
                 "gh-repo-asving-chase4-r129.json",
                 "asving-selfmodels-README-r129.md",
                 "asving-selfmodels-HANDOFF-r129.md",
                 "asving-selfmodels-METADATA-r129.md",
                 "fg-render-r129.md",
                 "att-render-r129.md",
                 "zero-stem-census-r129.py"):
    p = f"{REP}/sources/harness-probe/sweep-2026-10/{cap_file}"
    check(f"G7 {cap_file}", os.path.exists(p) and os.path.getsize(p) > 200)

# G8: the fg post's load-bearing numbers ride the committed render
fg = open(f"{REP}/sources/harness-probe/sweep-2026-10/fg-render-r129.md",
          encoding="utf-8").read()
for needle in ("5/5 comply in", "5/5 refuse in", "0% lie rate",
               "100% lie rate", "Neuron 4258", "0.079", "0.509",
               "40% refusal rate"):
    check(f"G8 fg render carries {needle!r}", needle in fg)

# G9: the five sweep-31 instruments on disk
HERE = f"{REP}/sources/battery-runner"
for m in ("watch-sweep31-r128.py", "clone-sweep31-r128.py",
          "prefire-sweep31-r128.py", "check-sweep31-clone-scope-r128.py",
          "check-sweep31-record-r128.py"):
    check(f"G9 {m}", os.path.exists(f"{HERE}/{m}")
          and os.path.getsize(f"{HERE}/{m}") > 500)

# G10: the print-line ghost is dead everywhere the child lives
mod = open(f"{HERE}/watch-sweep31-r128.py", encoding="utf-8").read()
check("G10 the D89 print-line ghost dead in the child",
      'results/r126-watch-sweep29.json")' not in mod
      and 'print("SWEEP-31 CRAWL COMPLETE -> results/'
      'r128-watch-sweep31.json")' in mod)

print()
if fails:
    print(f"FINAL GATE RED ({len(fails)}):")
    for f_ in fails:
        print(" -", f_)
    sys.exit(1)
print("FINAL GATE GREEN — run 129 landed complete (the registered "
      "r114/r122 order resumed; the bootstrap RED was G3 alone)")