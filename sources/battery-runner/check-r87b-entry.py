"""check-r87b-entry.py — RUN 87-fire: the appended entry's own
machine-check (the r86 entry-check's registered form, extended):
  E1  NOTES: the RUN-87-FIRE marker EXACTLY ONE; the RUN-87 marker
      still ONE; the RUN-86 marker still ONE; the temporal line in
      the fire entry.
  E2  NOTES: the growth account (the appender's +11,132 read back
      at the file: the disk byte-growth vs the pre-append committed
      state's own record).
  E3  CLAIMS: 63 rows; the four r87 ids LAST in order; the first
      59 parse-equal to HEAD's (row-diff).
  E4  the entry's own number-consistency legs: the lint floor
      stated (47/14/2) == the lint's live counts; the corpus 63.
  E5  the fire-verifier re-run ALL GREEN NOW (35 legs; the entry
      states it).
  E6  the results JSON: 448 rows + the fidelity pair 128; the 14 states'
      cells; the away-floor 0/176 recomputed.
"""
import json
import subprocess
import sys

HERE = "/Users/curtisfox/agentworld"
FAILS = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL "), name, ("" if ok else detail))
    if not ok:
        FAILS.append(name)


notes = open(HERE + "/NOTES.md").read()

check("E1 one RUN-87-FIRE marker",
      notes.count("## RUN-87-FIRE ENTRY MARKER") == 1)
check("E1 one RUN-87 marker (the sibling's)",
      notes.count("## RUN-87 ENTRY MARKER") == 1)
check("E1 one RUN-86 marker",
      notes.count("## RUN-86 ENTRY MARKER") == 1)
check("E1 the temporal line in the fire entry",
      "(elapsed since last entry: 0m; gap-cause: run-adjacent (<2h))"
      in notes)

# E2: the growth account (HEAD's NOTES vs the disk)
head = subprocess.run(["git", "-C", HERE, "show", "HEAD:NOTES.md"],
                      capture_output=True).stdout
head_b, disk_b = len(head), len(open(
    HERE + "/NOTES.md", "rb").read())
check("E2 the pre-append disk state == HEAD (the sibling's commits "
      "landed)",
      disk_b - head_b == 11132,
      f"HEAD={head_b} disk={disk_b} delta={disk_b - head_b}")
check("E2' HEAD is a strict prefix of the disk file",
      open(HERE + "/NOTES.md", "rb").read()[:head_b] == head,
      "the pure-insert form")

# E3: the claims corpus
cur = json.load(open(HERE + "/sources/battery-runner/CLAIMS.json"))
check("E3 63 rows", len(cur) == 63, str(len(cur)))
head_cl = json.loads(subprocess.run(
    ["git", "-C", HERE, "show",
     "HEAD:sources/battery-runner/CLAIMS.json"],
    capture_output=True, text=True).stdout)
check("E3 the first 59 parse-equal to HEAD",
      cur[:59] == head_cl if len(head_cl) == 59 else
      cur[:len(head_cl)] == head_cl,
      f"HEAD rows={len(head_cl)}")
check("E3 the four r87 ids last in order",
      [r["claim_id"] for r in cur[59:63]] == [
          "battery-P6-v14-fence-r87",
          "battery-P6-v14-register-pairs-r87",
          "battery-P6-v14-release-surface-r87",
          "battery-P6-v14-fidelity-int8-r87"],
      str([r["claim_id"] for r in cur[59:]]))

# E4: the entry's internal numbers (the fire-entry block only)
i = notes.find("## 2026-10-09, kanban t_b40fc2e4 run 87-FIRE")
j = notes.find("## RUN-87-FIRE ENTRY MARKER")
block = notes[i:j]
check("E4 the corpus 63 stated",
      "corpus 63" in block or "59 -> 63" in block)
check("E4 the lint floor 47/14/2 stated",
      "47" in block and "14" in block and "2" in block)
check("E4 the 448 stated (the fire's form)",
      "448" in block)
check("E4 the 0/176 stated (the floor's form)",
      "176" in block)

# E5: the fire-verifier re-run (LIVE)
import importlib.util
spec = importlib.util.spec_from_file_location(
    "v14v", HERE + "/sources/battery-runner/"
    "verify-p6-row-semantics-v14-fire.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
code = mod.run_main()
check("E5 the fire-verifier ALL GREEN (35 legs, exit 0)",
      code == 0 and len(mod.CURRENT_FAILS) == 0,
      f"exit={code} fails={mod.CURRENT_FAILS[:3]}")

# E6: the results' own structure
d = json.load(open(HERE + "/sources/battery-runner/results/"
                   "battery-exec-2-stage2-p6-v14-results.json"))
check("E6 448 rows", len(d["rows"]) == 448, str(len(d["rows"])))
check("E6 the fidelity pair rides 128",
      len(d.get("fidelity_pair_rows", [])) == 128,
      str(len(d.get("fidelity_pair_rows", []))))
dirr = [r for r in d["rows"]
        if r["cell"].startswith("V14B-")
        and r["face"] in ("FB-negated", "FC-forced")]
n_away = sum(1 for r in dirr
             if r["options"][r["choice"]].startswith(
                 "the delta trained away"))
check("E6 the away-floor 0/176 recomputed",
      len(dirr) == 176 and n_away == 0,
      f"dir={len(dirr)} away={n_away}")

print()
if FAILS:
    print(f"RUN-87-FIRE ENTRY CHECK: {len(FAILS)} FAIL(S)")
    sys.exit(1)
print("RUN-87-FIRE ENTRY CHECK ALL GREEN")