"""prepend-handoff-r101.py — RUN 101: prepend the handoff block to
HANDOFF.md (the r100 form). Idempotence-gated; verifies the legacy
prefix byte-intact after the prepend."""
import os

P = "/Users/curtisfox/agentworld/HANDOFF.md"
BLOCK = ("/Users/curtisfox/agentworld/sources/battery-runner/"
         "handoff-block-r101.md")

src = open(P, encoding="utf-8").read()
if "research cron run 101 (~01:3x-03:2x AEDT)" in src:
    raise SystemExit("IDEMPOTENCE STOP: the r101 handoff already present")
head_marker = "## 2026-10-10, research cron run 100"
if head_marker not in src:
    raise SystemExit("UNEXPECTED: the r100 handoff heading not found")
i_head = src.index(head_marker)

block = open(BLOCK, encoding="utf-8").read()
if not block.endswith("\n"):
    block += "\n"

# the legacy file keeps its own first-line prefix before the r100
# heading? — read the r100 form: the r99 handoff is newest-first;
# the r100 prepend rode ABOVE the r99 heading. Find what sits above
# the r100 heading in the current file (the header block if any).
i_marker = src.index(head_marker)
new = block + "\n" + src if i_marker == 0 else \
    src[:i_marker] + block + "\n" + src[i_marker:]

with open(P, "w", encoding="utf-8") as f:
    f.write(new)

chk = open(P, encoding="utf-8").read()
# the legacy tail below the r100 heading byte-intact
i_marker_new = chk.index(head_marker)
assert i_marker_new == (0 if i_marker == 0 else
                        len(block) + 1 + src[:i_marker].rfind("\n") + 1
                        or len(block) + 1), "marker position moved oddly"
legacy = src[i_marker:]
i_new = chk.index(legacy)
assert i_new > 0, "legacy tail lost"
before = src
after = chk
tail_before = before[i_marker:]
assert tail_before in after, "LEGACY BYTES ALTERED"
print("HANDOFF prepended: +", len(block) + 1, "bytes; legacy tail"
      " byte-intact below the block")