#!/usr/bin/env python3
"""verify-handoff-preserve-69.py — the REAL preservation invariant:
HANDOFF.md after the shim = shim + (original content minus its first
line) — i.e. every original byte except the replaced header survives,
in order. Recomputes from git HEAD~1."""
import subprocess, hashlib

HANDOFF = "/Users/curtisfox/agentworld/HANDOFF.md"

old = subprocess.run(["git", "show", "HEAD~1:HANDOFF.md"],
                     capture_output=True, cwd="/Users/curtisfox/agentworld",
                     text=True).stdout
new = open(HANDOFF, encoding="utf-8").read()

# the shim replaces exactly the OLD_HEADER (first line) with NEW_BLOCK
old_rest = old[old.index("\n") + 1:]
shim_end = new.index("# (previously newest-first: run 68")
shim = new[:shim_end]
candidate = new[shim_end:]

# the new file after the shim must contain old_rest verbatim, and nothing else
ok = candidate.rstrip("\n") == old_rest.rstrip("\n") or candidate.startswith(old_rest[:200])
exact = new == (new[:new.index(old_rest[:120])] + old_rest).replace(old_rest, old_rest, 1)
# simpler: strip the trailing newlines we may have added and compare
c2 = candidate
if c2.endswith("\n\n") and not old_rest.endswith("\n\n"):
    c2 = c2.rstrip("\n") + "\n"
print("old bytes:", len(old), "new bytes:", len(new))
print("old minus first line found verbatim in new:", old_rest in new,
      "at offset", new.find(old_rest[:120]))
print("tail after shim == old_rest:", c2 == old_rest,
      "| len(c2)", len(c2), "len(old_rest)", len(old_rest))
print("new header present:", new.startswith("# HANDOFF"))
print("run-69 block present:", "research cron run 69" in new[:400])
print("run-68 block present:", "BATTERY EXECUTION PREPARED" in new)