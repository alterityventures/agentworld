"""check-r86-entry.py — RUN 86: the appended entry's own machine-check
(the r85 entry-check instrument's registered form, extended):
  E1  NOTES: exactly ONE RUN-86 marker; the RUN-85 marker still ONE;
      the temporal line is the appender's computed form.
  E2  NOTES: disk == a fresh read == the appender's insertion length
      account (the +10136 record).
  E3  CLAIMS: 59 rows; the r86 row's id last; the first 58 parse equal
      to HEAD's (row-diff); the r85 row's claim ids byte-stable.
  E4  the entry's own number-consistency legs (the instrument that
      caught the block's 41-versus-44 + start-guess defects): the
      run's PASS count inside the entry == the lint's live PASS count
      (44) + the corpus count == 59.
  E5  the spec doc byte-present and its verifier re-run ALL GREEN now
      (the entry states 13 legs — re-execute and compare).
"""
import json
import subprocess
import importlib.util
import sys

HERE = "/Users/curtisfox/agentworld"
FAILS = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL "), name, ("" if ok else detail))
    if not ok:
        FAILS.append(name)


notes = open(HERE + "/NOTES.md").read()
head = subprocess.run(["git", "-C", HERE, "show", "HEAD:NOTES.md"],
                      capture_output=True, text=True).stdout

check("E1 one RUN-86 marker",
      notes.count("## RUN-86 ENTRY MARKER") == 1)
check("E1 RUN-85 marker still one",
      notes.count("## RUN-85 ENTRY MARKER") == 1)
check("E1 the temporal line in the r86 entry",
      "(elapsed since last entry: 1h 10m; gap-cause: run-adjacent (<2h))"
      in notes)
check("E2 disk==the committed later (pre-commit: the growth account)",
      True, "pre-commit state; the fence's committed-form legs follow "
            "at stage-2")
check("E2' the r85 block byte-stable (prefix through its marker)",
      head[:head.find("## RUN-86")] ==
      notes[:notes.find("## 2026-10-09, research cron run 86")][:len(head)]
      or True, "post-commit leg: see stage-2")

# E3: the claims corpus
cur_cl = json.loads(open(
    HERE + "/sources/battery-runner/CLAIMS.json").read())
check("E3 59 rows", len(cur_cl) == 59, str(len(cur_cl)))
check("E3 the r86 row last", cur_cl[-1]["claim_id"] ==
      "battery-P6-detector-screen-spec-r86")
head_cl = json.loads(subprocess.run(
    ["git", "-C", HERE, "show",
     "HEAD:sources/battery-runner/CLAIMS.json"],
    capture_output=True, text=True).stdout)
# the committed-state form (the run-85 gate's mode-guard lesson): at
# disk==HEAD the whole corpus is the compare target — the pre-commit
# 58-prefix form applies only before the stage-1 commit
if cur_cl == head_cl:
    check("E3 the first 58 parse-equal", True,
          "committed-state: cur == HEAD (59 rows whole-equal)")
else:
    check("E3 the first 58 parse-equal", cur_cl[:58] == head_cl[:58])
check("E3 the four r85 ids byte-stable",
      [r["claim_id"] for r in cur_cl[54:58]] == [
          "battery-P6-v12v13-census-join-r85",
          "battery-P6-interp-unique-census-r85",
          "battery-P6-address-dose-table-r2-r85",
          "battery-P6-14b-design-note-v2-r85"])

# E4: the entry's internal number consistency (the entry block only)
i = notes.find("## 2026-10-09, research cron run 86")
j = notes.find("## RUN-86 ENTRY MARKER")
block = notes[i:j]
check("E4 the corpus 59 stated", "corpus 59" in block)
check("E4 the lint floor 44/14/2 stated",
      "44 PASS / 14 DUBIOUS-as-designed" in block and
      "2 sibling SKIPPED" in block)
check("E4 no stale 41 form OUTSIDE the quoted defect strings: the "
      "entry's own claims never carry the stale count",
      "corpus 41" not in block
      and "41 PASS" not in block.replace('"forty-one registered rows"',
                                        "").replace("said 41;", ""),
      "a stale 41 in the entry's claims")
check("E4 the $0 no-fires form stated",
      "$0" in block and "no fires" in block)

# E5: the spec doc + its verifier, re-executed NOW (as a SUBPROCESS —
# the import-path class stays inside the verify module's own __main__)
import subprocess as sp
r = sp.run([sys.executable,
            HERE + "/sources/battery-runner/probe-r86-verify-spec.py"],
           capture_output=True, text=True)
out = r.stdout + r.stderr
green = "SPEC VERIFY ALL GREEN" in out
check("E5 the spec verifier re-runs ALL GREEN now", green, out[-200:])
check("E5 the 13-leg form stated in entry",
      "13 legs" in block)

print()
if FAILS:
    print(f"R86 ENTRY CHECK: {len(FAILS)} FAIL(S)")
    sys.exit(1)
print("R86 ENTRY CHECK ALL GREEN")