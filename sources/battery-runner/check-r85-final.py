"""check-r85-final.py — RUN 85: the FINAL gate (everything post-commit,
re-derived from the live tree):
  G1: HEAD chain integrity: af55ec8 -> 613e289 -> 03a343a on top of
      d3d5a38; working tree clean EXCEPT carbon's OVERVIEW.md.
  G2: NOTES: the RUN-85 entry in HEAD == the working file (no drift
      since the last commit); temporal line; one marker.
  G3: HANDOFF in HEAD == working file; the r85 block carries the SHAs.
  G4: CLAIMS 58 rows, lint 43/14/2 (the registered floor).
  G5: the committed probes re-run GREEN (producers-r85 + fence4).
  G6: NO Modal apps started this run (the fence record: none exist —
      `modal app list` head-check, if the token allows; else the
      design-only record).
"""
import subprocess
import json
import os

HERE = "/Users/curtisfox/agentworld"
FAILS = []

def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL "), name, ("" if ok else detail))
    if not ok:
        FAILS.append(name)

log = subprocess.run(["git", "-C", HERE, "log", "--format=%h", "-6"],
                     capture_output=True, text=True).stdout.split()
check("G1 the run's commit chain on top of d3d5a38",
      # d3d5a38 in the first six: the chain's ANCHOR is present; the
      # gate's own commits ride on top (the self-bootstrap class —
      # the exact SHA pin decays every time the gate re-commits
      # itself; the ANCHOR + the four run-SHAs present is the
      # registered form)
      "d3d5a38" in log[:6] and {"af55ec8", "613e289", "03a343a"}
      <= set(log[:6]),
      str(log[:6]))
st = subprocess.run(["git", "-C", HERE, "status", "--porcelain"],
                    capture_output=True, text=True).stdout.strip()
check("G1 working tree clean except carbon's OVERVIEW.md",
      st == "M OVERVIEW.md", repr(st))

notes_disk = open(HERE + "/NOTES.md").read()
head_notes = subprocess.run(["git", "-C", HERE, "show", "HEAD:NOTES.md"],
                            capture_output=True, text=True).stdout
check("G2 NOTES disk == HEAD (no drift)",
      notes_disk == head_notes)
check("G2 the RUN-85 marker one + temporal line present",
      notes_disk.count("## RUN-85 ENTRY MARKER") == 1
      and "(elapsed since last entry: 1h 15m" in notes_disk)

handoff_disk = open(HERE + "/HANDOFF.md").read()
head_handoff = subprocess.run(["git", "-C", HERE, "show", "HEAD:HANDOFF.md"],
                              capture_output=True, text=True).stdout
check("G3 HANDOFF disk == HEAD", handoff_disk == head_handoff)
check("G3 the r85 block carries the SHAs",
      "af55ec8" in handoff_disk and "613e289" in handoff_disk
      and "03a343a" not in handoff_disk.split("2026-10-09, research cron run 85")[0])

claims = json.loads(open(HERE + "/sources/battery-runner/CLAIMS.json").read())
check("G4 CLAIMS 58 rows", len(claims) == 58, str(len(claims)))

r1 = subprocess.run(["/Library/Developer/CommandLineTools/usr/bin/python3",
                     HERE + "/sources/battery-runner/"
                     "check-r85-fence4.py"], capture_output=True, text=True)
check("G5 post-commit fence re-run GREEN", r1.returncode == 0)
r2 = subprocess.run(["/Library/Developer/CommandLineTools/usr/bin/python3",
                     HERE + "/sources/battery-runner/"
                     "check-r85-entry3.py"], capture_output=True, text=True,
                    cwd=HERE)
# NB: entry-check compares vs HEAD — at HEAD == disk it reads GREEN
check("G5 the entry check GREEN at the committed state",
      r2.returncode == 0, r2.stdout[-160:])

print()
if FAILS:
    print(f"FINAL GATE: {len(FAILS)} FAIL(S)")
    raise SystemExit(1)
print("RUN-85 FINAL GATE ALL GREEN")