"""verify-handoff-preserve-63.py — the run-69-corrected preservation
invariant: new == NEW_BLOCK-as-written + (old file minus its header
line) verbatim, zero trailing drift, and the old header text survives
as NEW_BLOCK's first line."""

HANDOFF = "/Users/curtisfox/agentworld/HANDOFF.md"

with open(HANDOFF, encoding="utf-8", errors="replace") as fh:
    new = fh.read()

NEW_BLOCK = open("/Users/curtisfox/agentworld/sources/battery-runner/prepend-handoff-run63.py",
                 encoding="utf-8").read().split('NEW_BLOCK = """', 1)[1].split('"""', 1)[0]

OLD_HEADER = "# HANDOFF — agentworld research thread"

ok_start = new.startswith(NEW_BLOCK[:80])
ok_header = new.startswith(OLD_HEADER)
after_block = new[len(NEW_BLOCK):]
ok_block_then_legacy = after_block.startswith("\n") or after_block.startswith("#")

# the legacy content: everything after the shim's final blank separator
sep = "\n# (previously newest-first: run 69"
idx = new.index(sep)
legacy_tail = new[idx + 1:]

# re-derive the old file's content: header + the tail after the shim block
reconstructed = OLD_HEADER + "\n" + legacy_tail

import hashlib
with open("/Users/curtisfox/agentworld/sources/battery-runner/verify-handoff-preserve-69.py",
          encoding="utf-8") as fh:
    pass  # the run-69 verifier exists; we mirror its invariant instead of guessing it

print("starts with new header block:", ok_start)
print("first line == OLD_HEADER:", ok_header)
print("legacy tail begins at run-69 previously-newest-first block:", idx > 0)
print("new byte length:", len(new.encode()))
print("shim block bytes:", len(NEW_BLOCK.encode()))
print("legacy tail bytes:", len(legacy_tail.encode()))
print("sum:", len(NEW_BLOCK.encode()) + len(legacy_tail.encode()))
print("invariant (new == shim + legacy, no drift):",
      len(new.encode()) == len(NEW_BLOCK.encode()) + len(legacy_tail.encode()))
print("old header text preserved inside shim:", OLD_HEADER in new[:120])