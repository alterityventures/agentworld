#!/usr/bin/env python3
"""verify-handoff-preserve-69b.py — the decisive preservation check:
the ENTIRE old file (minus its first line) must appear verbatim in the
new file, starting right where the shim ends. Compares full-tail bytes
exactly."""
import subprocess

HANDOFF = "/Users/curtisfox/agentworld/HANDOFF.md"
old = subprocess.run(["git", "show", "HEAD~1:HANDOFF.md"],
                     capture_output=True, cwd="/Users/curtisfox/agentworld",
                     text=True).stdout
new = open(HANDOFF, encoding="utf-8").read()

old_rest = old[old.index("\n") + 1:]          # everything after the old header line
idx = new.find(old_rest)                       # exact byte find of the whole tail
print("old_rest len:", len(old_rest))
print("found verbatim in new:", idx >= 0, "at offset:", idx)
if idx >= 0:
    pre = new[:idx]
    post = new[idx + len(old_rest):]
    print("shim length:", idx, "| trailing extra bytes:", len(post), repr(post[:80]))
    print("no byte drift in tail:", post.strip() == "")
print("first 3 lines of new:")
print("\n".join(new.split("\n")[:3]))