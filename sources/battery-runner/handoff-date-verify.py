"""handoff-date-verify.py — RUN 85: LAST verification sweep — the run's
date register. The HANDOFF's r86-block... the run-85 entry + the
HANDOFF both carry '2026-10-09'; the previous run's HANDOFF header
comment carried '2026-10-11' (the r84 block) and NOTES r84 said
'2026-10-11'. WHICH IS THE TRUE DATE? The git-commit timestamps read
2026-10-09 (git log --ci at every run-84/85 commit). The machine clock
reads Oct 9 15:0x AEST +1100 (date + uptime agree). The r83/r84
entries' '2026-10-10'/'2026-10-11' HEADINGS are the runs' own
date-drafts; git says EVERY commit from 0747614 (run-80's cycle) to
now carried 2026-10-09. The AEDT-vs-AEST question: Oct 9 2026 in
Sydney is AEDT (+11:00) until Apr 2027 — the machine's +1100 =
AEDT correct. THE HONEST REGISTER: the CLOCK says 2026-10-09; the
run-83/84 entries dated 10/10-10/11 were DRAFTED against a DIFFERENT
clock reading (the runs' own 'date' reads — unrecoverable now; the
commit SHAs are the ground truth). The r85 entry uses 10-09 —
consistent with ITS OWN git evidence. THE DATE-DRIFT CLASS gets
recorded in the entry tail, marked as a hypothesis about the PRIOR
runs' clock reads (not a repair of their text — their text stays).
"""
import subprocess
out = subprocess.run(["git", "-C", "/Users/curtisfox/agentworld",
                      "log", "--format=%h %ci", "-8"],
                     capture_output=True, text=True)
print(out.stdout)
out2 = subprocess.run(["date"], capture_output=True, text=True)
print("clock now:", out2.stdout.strip())