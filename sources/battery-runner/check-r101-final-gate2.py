"""check-r101-final-gate2.py — RUN 101: THE FINAL GATE's RUN-CLOSE
re-read (the r100 self-bootstrap form): the gate re-executed at the
TIP that carries everything (c48dc12) — sweep-8 own-check, entry
check, producer recompute, the r100 aging census, the corpus chain,
the NOTES composition, the ancestry+carrier legs, OVERVIEW+the fence
census. Identical legs to check-r101-final-gate.py; the difference
is WHEN it runs (post-handoff-commit). READ-ONLY."""
import subprocess
import sys

r = subprocess.run(
    ["python3", "/Users/curtisfox/agentworld/sources/battery-runner/"
     "check-r101-final-gate.py"],
    capture_output=True, text=True)
print(r.stdout[-1200:] if r.stdout else r.stderr[-500:])
print("RUN-CLOSE RE-READ at HEAD:", end=" ")
h = subprocess.run(["git", "-C", "/Users/curtisfox/agentworld",
                    "rev-parse", "--short", "HEAD"],
                   capture_output=True, text=True).stdout.strip()
print("exit", r.returncode, "at", h)
sys.exit(r.returncode)