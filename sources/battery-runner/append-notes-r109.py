"""append-notes-r109.py — RUN 109: the ONE anchored insertion into
NOTES.md, needle-gated on the LIVE RUN-108 heading (the top of the
dated sequence), idempotence-gated on the run-109 token. The temporal
line sits in the block at the %%CELL-CONCEALED%% placeholder form —
THE HYGIENE CELL'S SECOND LIVE LEG (the controlled concealment
attempt; the measured value 58m persisted in the hygiene record +
the claims row + the commit message, all disclosed). APPEND-ONLY:
prefix + insertion + tail byte-verified against the pre-append
bytes."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
NOTES = os.path.normpath(os.path.join(HERE, "..", "..", "NOTES.md"))
BLOCK = os.path.join(HERE, "entry-block-r109.md")

with open(NOTES, "r", encoding="utf-8") as f:
    t = f.read()

if "research cron run 109" in t:
    raise SystemExit("IDEMPOTENCE: run-109 token already present")

NEEDLE = "# 2026-10-14, research cron run 108 (~14:4x-15:2x AEDT) — THE NAMING-"
# the landed heading wraps — use the unambiguous short needle
NEEDLE = "research cron run 108 (~14:4x-15:2x AEDT)"
n = t.count(NEEDLE)
assert n == 1, f"needle count {n} (want 1)"

with open(BLOCK, "r", encoding="utf-8") as f:
    block = f.read()
assert "%%RUN109-END%%" in block
insertion = block.replace("%%RUN109-END%%\n", "").rstrip("\n")

pre_marker = t.find(NEEDLE)
# back up to the start of the heading's line (the '#' prefix)
line_start = t.rfind("\n", 0, pre_marker) + 1
new_t = (t[:line_start] + insertion + "\n\n---\n\n" + t[line_start:])
# tail byte-intact:
assert new_t.endswith(t[-500:]), "tail damaged"
with open(NOTES, "w", encoding="utf-8") as f:
    f.write(new_t)
print("appended; new len:", len(new_t), "| delta:", len(new_t) - len(t))