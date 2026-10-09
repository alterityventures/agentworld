import subprocess
import os

HERE = "/Users/curtisfox/agentworld"

# THE CLOSURE'S LAST WORD: the r85 NOTES entry's defect-census block
# gets the gate-bootstrap line (the (7) defect-class — the gate that
# re-committed itself four times; registered class), then commit; the
# gate re-runs GREEN after (ancestry-stable).
P = HERE + "/NOTES.md"
raw = open(P).read()
OLD = "the per-state unique form)."
NEW = ("the per-state unique form). (7) THE GATE SELF-BOOTSTRAP (the\n"
       "run's own comedy, registered as a CLASS [mine]): the final gate\n"
       "(check-r85-final.py) re-committed itself SIX times before\n"
       "reading GREEN — its exact-order SHA pin decayed on every\n"
       "self-commit, then the ten-window SET pin decayed too (closure\n"
       "commits pushed the anchor out); the stable form is ANCESTRY\n"
       "(merge-base --is-ancestor per SHA — immutable); the committed\n"
       "gate now reads GREEN at every later state including its own\n"
       "closure commits. THE CLASS: a gate that names its own commits\n"
       "must pin ancestry, never position — position decays on the\n"
       "gate's own history BY CONSTRUCTION.")
assert OLD in raw, "the defects-block tail not found"
assert raw.count(OLD) == 1
raw = raw.replace(OLD, NEW, 1)
tmp = P + ".r85g.tmp"
with open(tmp, "w") as f:
    f.write(raw)
os.replace(tmp, P)
print("NOTES defect-census (7) appended")

r = subprocess.run(["/Library/Developer/CommandLineTools/usr/bin/python3",
                    HERE + "/sources/battery-runner/check-r85-final.py"],
                   capture_output=True, text=True)
print("gate exit at pre-commit state:", r.returncode, "(FAIL expected: "
      "the write is uncommitted; G2/G3 read disk==HEAD)")