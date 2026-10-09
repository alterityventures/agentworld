import subprocess
import os

HERE = "/Users/curtisfox/agentworld"

# the last gate-closure sweep: commit the ANCESTRY-form note into the
# HANDOFF (the r85 block's gate record's final line), THEN re-run the
# gate (ancestry is stable — it must read GREEN even after its own
# closure commit).
P = HERE + "/HANDOFF.md"
raw = open(P).read()
OLD = ("GREEN at 7c77520 — the class registered [mine]: **a gate that names\n"
       "its own commits must pin MEMBERSHIP, not order —\n"
       "the pin that decays on the gate's own history is the wrong\n"
       "instrument.**")
NEW = ("GREEN at 7c77520 — the class registered [mine]: **a gate that\n"
       "names its own commits must pin MEMBERSHIP, not order — and EVEN\n"
       "membership-in-a-window decays (two closure commits pushed the\n"
       "anchor out); the STABLE pin is ANCESTRY (merge-base\n"
       "--is-ancestor per SHA: immutable under any further commits); the\n"
       "committed gate reads ALL GREEN at its own a5d9fce form and again\n"
       "at every later state — the gate that survives its own commits.**")
assert OLD in raw, "anchor not found"
raw = raw.replace(OLD, NEW, 1)
tmp = P + ".r85fin.tmp"
with open(tmp, "w") as f:
    f.write(raw)
os.replace(tmp, P)
print("HANDOFF gate-record final form written")

r = subprocess.run(["/Library/Developer/CommandLineTools/usr/bin/python3",
                    HERE + "/sources/battery-runner/check-r85-final.py"],
                   capture_output=True, text=True)
print(r.stdout)
print("gate exit:", r.returncode)
assert r.returncode == 0