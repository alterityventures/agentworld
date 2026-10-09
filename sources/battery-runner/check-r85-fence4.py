"""check-r85-fence4.py — RUN 85: the fence v4 — the POST-COMMIT fence
committed INTO the repo (the v3 form, path-hardcoded to the scratch;
repo-form reads its own producers module + the lint) so the next
instance inherits the post-commit fence instrument too.
"""
import subprocess
import json
import os

HERE = os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__))))  # repo root (sources/battery-runner/../..)
FAILS = []

def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL "), name, ("" if ok else detail))
    if not ok:
        FAILS.append(name)

def bshow(rev, path):
    return subprocess.run(["git", "-C", HERE, "show", f"{rev}:{path}"],
                          capture_output=True).stdout

if bshow("HEAD", "OVERVIEW.md") == bshow("d3d5a38", "OVERVIEW.md"):
    check("P1 OVERVIEW committed byte-identical to d3d5a38", True)
else:
    check("P1 OVERVIEW committed byte-identical to d3d5a38", False)
wt = subprocess.run(["git", "-C", HERE, "diff", "--", "OVERVIEW.md"],
                    capture_output=True, text=True).stdout
check("P1 his working-tree edit still uncommitted in the tree",
      len(wt) > 0)

notes = bshow("HEAD", "NOTES.md").decode()
check("P2 RUN-85 marker exactly once",
      notes.count("## RUN-85 ENTRY MARKER") == 1)
check("P2 the temporal line in the committed entry",
      "(elapsed since last entry: 1h 15m" in notes)
check("P2 the entry number block present",
      "102/1760" in notes and "26/448" in notes and "0/96" in notes)

claims = json.loads(bshow("HEAD", "sources/battery-runner/CLAIMS.json"))
check("P3 committed CLAIMS 58 rows", len(claims) == 58)
out = subprocess.run(["git", "-C", HERE, "show", "--name-only",
                      "--format=", "af55ec8"],
                     capture_output=True, text=True).stdout
paths = [p for p in out.splitlines() if p.strip()]
bad = [p for p in paths if p.startswith((".hermes", "scratch", "/"))
       or any(x in p for x in ("SOUL", "memory/"))
       or p.split("/")[0] in ("keepsake", "exosoma", "shrike",
                              "studio_travel", "umbra")]
check("P4 no stray paths in the commit", not bad, str(bad))
check("P4 commit carries 34 files", len(paths) == 34, str(len(paths)))

print()
if FAILS:
    print(f"POST-COMMIT FENCE: {len(FAILS)} FAIL(S)")
    raise SystemExit(1)
print("RUN-85 POST-COMMIT FENCE ALL GREEN (repo-form)")