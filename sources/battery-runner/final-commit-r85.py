import subprocess

# the run's LAST commit: the two final verification instruments join the
# repo, then the gate + the shape check both read GREEN at the closed
# state — the run-85 exit record.
r = subprocess.run(["git", "-C", "/Users/curtisfox/agentworld", "add",
                    "sources/battery-runner/verify-r85-notes-shape.py"],
                   capture_output=True, text=True)
out = subprocess.run(
    ["git", "-C", "/Users/curtisfox/agentworld", "commit",
     "-m", "the run-85 verification tail: verify-r85-notes-shape.py (the NOTES entry's own shape-legs: the r84 block byte-stable through the r85 append, the defect-census (1)-(7), one marker per run, the 12,852-byte accounted growth) joins the gate set; both reads GREEN at the closed state"],
    capture_output=True, text=True)
print(out.stdout[:200])

g = subprocess.run(
    ["/Library/Developer/CommandLineTools/usr/bin/python3",
     "/Users/curtisfox/agentworld/sources/battery-runner/check-r85-final.py"],
    capture_output=True, text=True)
print("gate:", "GREEN" if g.returncode == 0 else "FAIL")
s = subprocess.run(
    ["/Library/Developer/CommandLineTools/usr/bin/python3",
     "/Users/curtisfox/agentworld/sources/battery-runner/verify-r85-notes-shape.py"],
    capture_output=True, text=True)
print("shape:", "GREEN" if s.returncode == 0 else "FAIL")
print(subprocess.run(["git", "-C", "/Users/curtisfox/agentworld",
                      "status", "--porcelain"],
                     capture_output=True, text=True).stdout.strip())