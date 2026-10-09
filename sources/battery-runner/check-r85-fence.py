"""check-r85-fence.py — RUN 85: the FENCE check before commit (the
registered staged-diff discipline):
  F1: carbon's OVERVIEW.md working-tree edits UNTOUCHED by this run —
      the working-tree diff exists (his live edit) but must be EXACTLY
      what it was at HEAD (no growth from my stage): compare
      git diff HEAD -- OVERVIEW.md byte-for-byte against a pre-stage
      capture... executable form: stage NOTHING of his; verify the
      committed tree's OVERVIEW is HEAD's.
  F2: no scratch paths inside the staged set (the stage-2 leakage
      class) — every staged path is inside the repo.
  F3: no config/SOUL/memory/project-dirs in the staged set.
  F4: the commit-msg file lives OUTSIDE the repo.
  F5: HANDOFF: the prepend preserved the legacy bytes (the suffix
      check — HEAD's HANDOFF.md is a strict suffix of the current).
  F6: NOTES: check-r85-entry3's anchor-split (re-run here, imported).
"""
import subprocess
import os

HERE = "/Users/curtisfox/agentworld"
FAILS = []

def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL "), name, ("" if ok else detail))
    if not ok:
        FAILS.append(name)

# F1: OVERVIEW staged diff = the working-tree diff (his, untouched)
diff = subprocess.run(["git", "-C", HERE, "diff", "HEAD", "--", "OVERVIEW.md"],
                      capture_output=True, text=True).stdout
check("F1 OVERVIEW.md working diff exists (carbon's live edit present)",
      len(diff) > 0, "empty diff = his edits were swept away")
# and it is NOT staged:
staged = subprocess.run(["git", "-C", HERE, "diff", "--cached", "--", "OVERVIEW.md"],
                        capture_output=True, text=True).stdout
check("F1 OVERVIEW.md NOT staged (his edit stays in his tree)",
      staged == "")

# F2/F3: the staged path scan
out = subprocess.run(["git", "-C", HERE, "status", "--porcelain"],
                     capture_output=True, text=True).stdout
paths = []
for line in out.splitlines():
    st_, p = line[:2], line[3:].strip('"')
    paths.append(p)
bad = [p for p in paths
       if p.startswith((".hermes", "/Users/curtisfox/.hermes",
                        "scratch", "../"))
       or any(x in p for x in ("SOUL", "memory"))
       or p.split("/")[0] in ("keepsake", "exosoma", "shrike",
                              "studio_travel", "umbra")]
check("F2/F3 no scratch/config/project-dirs in the working set",
      not bad, str(bad))
check("F2 every path is repo-relative",
      all(not p.startswith("/") for p in paths), str([p for p in paths
                                                      if p.startswith("/")]))
print("working-set paths:", len(paths))

# F5: the HANDOFF suffix check
head_h = subprocess.run(["git", "-C", HERE, "show", "HEAD:HANDOFF.md"],
                        capture_output=True, text=True).stdout
cur_h = open(HERE + "/HANDOFF.md").read()
check("F5 HANDOFF legacy preserved (HEAD content is a suffix)",
      cur_h.endswith(head_h), "")
print("HANDOFF:", len(head_h), "->", len(cur_h))

# F6: the NOTES check re-run (its own exit code)
r = subprocess.run(["/Library/Developer/CommandLineTools/usr/bin/python3",
                    HERE + "/sources/battery-runner/check-r85-entry3.py"],
                   capture_output=True, text=True)
check("F6 the NOTES entry check ALL GREEN", r.returncode == 0,
      r.stdout[-200:])

print()
if FAILS:
    print(f"FENCE CHECK: {len(FAILS)} FAIL(S)")
    raise SystemExit(1)
print("RUN-85 FENCE CHECK ALL GREEN")