"""verify-handoff-preserve.py — byte-preservation check for the run-68
HANDOFF prepend: every byte of the OLD handoff (minus its first line,
which the shim replaced) must appear verbatim in the NEW file, AFTER the
shim."""
import subprocess, hashlib

old = subprocess.run(["git", "show", "HEAD:HANDOFF.md"], capture_output=True,
                     text=True, cwd="/Users/curtisfox/agentworld").stdout
new = open("/Users/curtisfox/agentworld/HANDOFF.md", encoding="utf-8").read()

nl = old.index("\n")
old_first_line = old[:nl]
old_tail = old[nl + 1:]

ok1 = old_tail in new
print("old-tail verbatim inside new:", ok1)
pos_old = new.index(old_tail) if ok1 else -1
pos_shim_end = new.index("# (previously newest-first")
print("old-tail sits AFTER the shim's legacy marker:", pos_old > pos_shim_end)
print("old first line was:", old_first_line[:60])
print("old bytes:", len(old), "| new bytes:", len(new))
if ok1 and pos_old > pos_shim_end:
    print("PRESERVATION: PASS")
else:
    print("PRESERVATION: FAIL")