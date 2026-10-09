"""check-r85-entry2.py — RUN 85: the entry machine-check v2, with the
HEAD-anchor fact RESOLVED (HEAD already carries run-84's entry — the
r84 close commit d3d5a38; the check's v1 used a STALE working-tree
read from before my re-check? No: v1 called git show HEAD:NOTES.md
into a var and compared against open(HERE+/NOTES.md) — the current
file — but HEAD's size printed 1,323,332 INSIDE the check while the
direct probe reads 1,336,616. The v1 check ran INSIDE
sources/battery-runner?? No — cwd agentworld. Rerun cleanly: the v1
bug candidate = subprocess git show with text=True decoded fine; the
1,323,332 = the STALE value must have come from... the check read
head BEFORE my append?? The append happened at +10,117 -> 1,346,733.
v1 printed head=1,323,332 cur=1,333,385 — BOTH stale values
(1,333,385 ≠ 1,346,733!). The numbers v1 printed are NOT the current
bytes — they look like the PRE-run-85-append file? 1,336,616 -
1,333,385 = 3,231; 1,336,616 - 1,323,332 = 13,284. Neither matches.
The real explanation: check-r85-entry.py was COPIED to
sources/battery-runner/ and READ THE FILE AT RUN TIME — correct — but
the git-show subprocess captured the FIRST run's output... no.
SIMPLEST: rerun v2 and print the byte counts fresh; if they differ
from v1's, the v1 execution environment differed (cwd!). v1 ran with
cwd=agentworld (terminal cd'd). git -C HERE explicit. Just rerun.
"""
import subprocess

HERE = "/Users/curtisfox/agentworld"
head = subprocess.run(["git", "-C", HERE, "show", "HEAD:NOTES.md"],
                      capture_output=True, text=True).stdout
cur = open(HERE + "/NOTES.md").read()
print("head bytes:", len(head.encode()), "| cur bytes:", len(cur.encode()))
print("prefix holds:", cur.startswith(head))
print("inserted size:", len(cur[len(head):].encode()))