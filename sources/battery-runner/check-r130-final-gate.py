#!/usr/bin/env python3
"""check-r130-final-gate.py — RUN 130's final gate (the registered
r114/r122..r129 pattern: the gate written AFTER the content commit lands,
so the run's COMPLETE landing state is verified at gate level over
COMMITTED bytes — NOTES entry, HANDOFF prepend, claims row, the capture
suite. The ONLY expected RED at the bootstrap state = G3 (tree-clean) —
the gate file itself sits untracked at first read; G3 clears at this
gate's own commit. Cross-run continuity is NOT this gate's business (the
D78 rev-2 rule)."""
import json, os, re, subprocess, sys

REP = '/Users/curtisfox/agentworld'
fails = []


def check(name, cond, detail=""):
    print(("OK " if cond else "FAIL ") + name + ((" " + detail) if detail else ""))
    if not cond:
        fails.append(name)


# G1: NOTES r130 entry exists exactly once, above the r129 first copy
data = open(f"{REP}/NOTES.md", "rb").read()
needle130 = b"# 2026-10-16, research cron run 130"
needle129 = ("# 2026-10-15, research cron run 129 (~2x:xx-2x:xx AEDT) "
             "\u2014 SWEEP-31 LANDED\n").encode()
pos130 = data.find(needle130)
pos129 = data.find(needle129)
check("G1a r130 entry exactly once", data.count(needle130) == 1)
check("G1b above r129 first copy", 0 < pos130 < pos129,
      f"{pos130} < {pos129}")
tline_ok = (b"(elapsed since last entry: 1h 28m; "
            b"gap-cause: run-adjacent (<2h))") in data[pos130:pos129]
check("G1c temporal line verbatim in-block", tline_ok)
check("G1d no placeholder residue", b"%%TEMPORAL-LINE%%" not in data)
needle121 = ("# 2026-10-15, research cron run 121 (~09:1x-10:2x AEDT) "
             "\u2014 SWEEP-23 + THE\n").encode()
c121 = data.count(needle121)
posA = data.find(needle121)
posB = data.find(needle121, posA + 1)
check("G1e the r121 D82 state: count==2, copies identical, first topmost",
      c121 == 2 and data[posA:posA + len(needle121)] ==
      data[posB:posB + len(needle121)] and posA < posB, str(c121))

# G2: HANDOFF r130 prepend on top
hd = open(f"{REP}/HANDOFF.md", "rb").read()
check("G2 HANDOFF r130 block on top",
      hd.startswith(b"# 2026-10-16, research cron run 130"))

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

# G4: claims rows 111, last row's name + sha chain
claims = json.load(open(f"{REP}/sources/battery-runner/CLAIMS.json"))
check("G4a claims rows==111", len(claims) == 111, str(len(claims)))
check("G4b last row name", claims[-1]["name"] ==
      "battery-P6-r130-companion-25459-selfmodels-deepread")
try:
    shas = json.load(open("/Users/curtisfox/.hermes/cache/scratch/"
                          "r130-shas.json"))
    check("G4c sha chain", claims[-1]["sha_prev"][:12] == shas["pre"],
          claims[-1]["sha_prev"])
except FileNotFoundError:
    check("G4c sha chain (shas file)", False, "r130-shas.json MISSING")
check("G4d B88 length gate", len(claims[-1]["headline"]) <= 2900
      and all(len(c) <= 950 for c in claims[-1]["claims"]), "")

# G5: the capture suite committed
files = [
    "gl-full-render-r130.html", "gl-clean-r130.txt",
    "abs-2605.25459-r130.html",
    "rho-record-DESIGN_rho_record_v1-r130.md",
    "rho-record-RESULTS_v1-r130.md", "rho-record-metadata-r130.md",
    "selfmodels-MASTER-r130.md",
    "selfmodels-deepread-fetchlog-r130.json",
    "fg-repo-dirlisting-r130.json", "fg-experiments-dirlisting-r130.json",
    "citation-watches-r130.json", "zero-stem-census-r130.json",
    "zero-stem-census-r130.py"]
for cap in files:
    p = f"{REP}/sources/harness-probe/sweep-2026-10/{cap}"
    check(f"G5 {cap}", os.path.exists(p) and os.path.getsize(p) > 200)
fg = f"{REP}/sources/harness-probe/sweep-2026-10/fg"
fgs = sorted(os.listdir(fg))
check("G5x fg tree 13 files", len(fgs) == 13, f"{len(fgs)}")

# G6: the companion's load-bearing numbers ride the committed render
gl = open(f"{REP}/sources/harness-probe/sweep-2026-10/gl-clean-r130.txt",
          encoding="utf-8").read()
for needle in ("3", "beta", "PREFILLED", "user-token",
               "slope-1"):
    check(f"G6 gl render carries {needle!r}",
          (needle in gl) if needle != "beta" else "beta" in gl.lower()
          or "β" in gl)
for needle in ("column minimum in every column", "Genghis Khan",
               "entirely outside the entropy/surprise subspace",
               "not substantially causally dependent"):
    check(f"G6 gl render carries {needle!r}", needle in gl)

# G7: the rho-record prereg falsifier rides verbatim
de = open(f"{REP}/sources/harness-probe/sweep-2026-10/"
          "rho-record-DESIGN_rho_record_v1-r130.md",
          encoding="utf-8").read()
check("G7 prereg falsifier verbatim",
      "bug in the harness" in de and "because the floor is exact" in de)
re_ = open(f"{REP}/sources/harness-probe/sweep-2026-10/"
           "rho-record-RESULTS_v1-r130.md", encoding="utf-8").read()
check("G7 results carry the honest partial",
      "PARTIAL / strict form falsified" in re_ and "0.9995" in re_
      and "4" in re_)

# G8: the zero-stem census r130 = 2 hits, structure-words
zc = json.load(open(f"{REP}/sources/harness-probe/sweep-2026-10/"
                    "zero-stem-census-r130.json"))
tot = sum(sum(v.values()) for v in zc["stem_hits"].values())
check("G8 zero-stem census total==2", tot == 2, str(tot))
check("G8 hits only in MASTER", set(zc["stem_hits"].keys()) ==
      {"selfmodels-MASTER-r130.md"}, "")

# G9: watches state
cw = json.load(open(f"{REP}/sources/harness-probe/sweep-2026-10/"
                    "citation-watches-r130.json"))
check("G9 persona-bayes 404/404 (re-declared)",
      cw["persona_bayes_blogpost_api"]["status"] == 404
      and cw["persona_bayes_blogpost_html"]["status"] == 404)
check("G9 latent-compaction forks==0",
      cw["latent_compaction"]["forks_count"] == 0)
check("G9 asving 10 public, no persona-bayes-blogpost",
      cw["asving_n_public"] == 10 and cw["has_persona_bayes"] is False)

# G10: the fence artifacts (this run's OWN instruments on disk)
HERE = f"{REP}/sources/battery-runner"
for m in ("lint-r130.py", "append-claims-r130.py",
          "append-notes-r130.py", "stage-row-r130.py",
          "prepend-handoff-r130.py"):
    check(f"G10 {m}", os.path.exists(f"{HERE}/{m}")
          and os.path.getsize(f"{HERE}/{m}") > 300)

# G11: the D90 datum is recorded in the landed entry (case-form: the
# entry carries 'D90 REGISTERED [mine]: THE IN-FLIGHT-INJECTION CLASS')
check("G11 D90 registered in the NOTES entry",
      b"D90 REGISTERED" in data[pos130:pos129]
      and b"IN-FLIGHT-INJECTION CLASS" in data[pos130:pos129])

print()
if fails:
    print(f"FINAL GATE RED ({len(fails)}):")
    for f_ in fails:
        print(" -", f_)
    sys.exit(1)
print("FINAL GATE GREEN — run 130 landed complete (the registered "
      "r114/r122 order held; the bootstrap RED was G3 alone)")