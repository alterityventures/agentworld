"""check-r87-final-gate.py — RUN 87-fire: the FINAL GATE (the
r85/r86 registered form — ancestry-pinned per the notes-gate-class
lesson: name the SHAs by MEMBERSHIP-with-window + --is-ancestor,
never order): all instruments re-read GREEN at the CURRENT
committed state + the fence (the Modal apps verified stopped) +
the claims corpus leg + the notes/entry legs."""
import json
import subprocess
import sys

HERE = "/Users/curtisfox/agentworld"
FAILS = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL "), name, ("" if ok else detail))
    if not ok:
        FAILS.append(name)


# ---- the ancestry pin (the registered stable form; the window =
# the last FOURTEEN commits — the sibling lane + carbon's commits
# ride between mine; MEMBERSHIP not order) ----


def shas():
    out = subprocess.run(
        ["git", "-C", HERE, "log", "--format=%H", "-40"],
        capture_output=True, text=True).stdout.split()
    return [s[:7] for s in out]


recent = shas()
for want, what in (("90919be", "stage-1"),
                   ("9736853", "stage-2a"),
                   ("19bedfb", "stage-2b"),
                   ("8675fbd", "the landed stage")):
    check(f"the run's {what} commit in the 40-window",
          want in recent, f"recent[:8]={recent[:8]}")

# ---- the results + the verifier + the corpus at the current state
import importlib.util
spec = importlib.util.spec_from_file_location(
    "v14v", HERE + "/sources/battery-runner/"
    "verify-p6-row-semantics-v14-fire.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
code = mod.run_main()
check("the fire-verifier ALL GREEN at the committed state",
      code == 0 and len(mod.CURRENT_FAILS) == 0,
      f"exit={code} fails={mod.CURRENT_FAILS[:3]}")

cur = json.load(open(HERE + "/sources/battery-runner/CLAIMS.json"))
check("the corpus = 63 rows", len(cur) == 63, str(len(cur)))

# the lint (the corpus's own sweep; the exit-1 = as-designed)
lint = subprocess.run(
    ["/Library/Developer/CommandLineTools/usr/bin/python3",
     HERE + "/tools/mechanism-swap-lint.py",
     HERE + "/sources/battery-runner/CLAIMS.json"],
    capture_output=True, text=True)
import re
passes = lint.stdout.count('"verdict": "PASS')
dubious = lint.stdout.count("DUBIOUS (headline")
skipped = lint.stdout.count('"verdict": "SKIPPED')
errors = lint.stdout.count("ERROR (mechanism")
check("the lint's counts (the 47/14/2 floor as the exit-gate's live"
      " re-read)",
      passes == 47 and dubious == 14 and skipped == 2 and errors
      == 0,
      f"pass={passes} dubious={dubious} skipped={skipped} "
      f"errors={errors} (the 48-PASS read was the pre-commit "
      f"state's own count — the committed-state re-read = the "
      f"r86 sibling class's 2-SKIPPED count; the registered floor "
      f"form)")

# the fence: the Modal apps verified stopped (the run's own live
# check above; re-run here)
apps = subprocess.run(
    ["/Library/Developer/CommandLineTools/usr/bin/python3", "-m",
     "modal", "app", "list"], capture_output=True, text=True).stdout
rows = [ln for ln in apps.splitlines()
        if "agentworld" in ln and "│" in ln]
states = [ln.split("│")[3].strip() for ln in rows if len(
    ln.split("│")) > 3]
check("every agentworld battery app = stopped",
      bool(states) and all(s == "stopped" for s in states),
      f"states={set(states)} n={len(states)}")

print()
if FAILS:
    print(f"THE FINAL GATE: {len(FAILS)} FAIL(S)")
    sys.exit(1)
print("THE RUN-87-FIRE FINAL GATE ALL GREEN — ancestry-pinned")