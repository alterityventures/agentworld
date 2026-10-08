"""verify-handoff-preserve-63b.py — the REAL preservation check, git-
anchored: HEAD:HANDOFF.md (run-69's committed version) minus its first
line must appear byte-identically in the current file, below the run-63
shim. No char/byte mixing, no shim-length arithmetic."""

import subprocess

cur = open("/Users/curtisfox/agentworld/HANDOFF.md", "rb").read()
old = subprocess.run(
    ["git", "show", "HEAD:HANDOFF.md"],
    cwd="/Users/curtisfox/agentworld",
    capture_output=True, check=True).stdout

old_hdr = b"# HANDOFF \xe2\x80\x94 agentworld research thread\n"
assert old.startswith(old_hdr), "unexpected old header bytes"
legacy = old[len(old_hdr):]

print("old (HEAD) bytes:", len(old))
print("current file bytes:", len(cur))
print("legacy body bytes:", len(legacy))
print("legacy body appears VERBATIM in current file:", legacy in cur)
pos = cur.find(legacy)
print("legacy starts at byte:", pos)
print("everything BEFORE legacy = the run-63 shim:", cur[:pos])
print("shim ends cleanly (blank line before legacy):", cur[pos-1:pos+1] == b"\n\n")
print("total accounted:", pos + len(legacy), "of", len(cur),
      "-> drift:", len(cur) - pos - len(legacy), "bytes (must be 0)")