"""prepend-handoff-r109.py — RUN 109: prepend the handoff block to
HANDOFF.md. THE D66-REGISTERED FORM APPLIED (this appender carries
its own repair): the anchor = the LIVE (top) handoff heading's LAST
line — a needle no older block shares — and the block carries NO
sentinel (nothing to strip)."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
HANDOFF = os.path.normpath(os.path.join(HERE, "..", "..", "HANDOFF.md"))
BLOCK = os.path.join(HERE, "handoff-block-r109.md")

with open(HANDOFF, "r", encoding="utf-8") as f:
    t = f.read()

if "research cron run 109" in t[:2000]:
    raise SystemExit("IDEMPOTENCE: run-109 handoff already present")

# the D66 form: the anchor = the live heading's LAST date-bearing
# line (the D67-form lesson: a closer line shared by convention
# ('# (see the NOTES entry of the same name; everything below is
# legacy)' repeats across EVERY handoff block — 8 occurrences counted
# live at the first read) is NOT an anchor; the heading's own final
# content line before the closer IS unique). Anchor = the line
# immediately above the closer in the live (top) heading block.
head_end = t.find("\n\n")
assert head_end != -1
live_heading_block = t[:head_end]
lines = live_heading_block.split("\n")
anchor = lines[-2]  # the live heading's last content line (above the closer)
assert "# 2026-10-14, research cron run 108" in t[:head_end]
n = t.count("\n" + anchor + "\n")
assert n == 1, f"anchor count {n} (want 1): {anchor!r}"

with open(BLOCK, "r", encoding="utf-8") as f:
    block = f.read().rstrip("\n")

marker = "\n" + anchor + "\n"
new_t = t.replace(marker, "\n" + block + "\n\n---\n\n" + anchor + "\n", 1)
# the legacy tail byte-intact (everything from the anchor down)
assert new_t.endswith(t[head_end + 1:]), "legacy tail damaged"
with open(HANDOFF, "w", encoding="utf-8") as f:
    f.write(new_t)
print("prepended; new len:", len(new_t), "| delta:", len(new_t) - len(t))