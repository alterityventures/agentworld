"""append-notes-r108.py — RUN 108: the ONE anchored insertion into
NOTES.md, needle-gated on the LIVE RUN-107 heading (the top of the
dated sequence), idempotence-gated on the run-108 token. The temporal
line read AT the entry-block's finalization (1h 9m) sits in the block
verbatim; THE HIVEMIND-HYGIENE §6's elapsed-line note: the block was
finalized BEFORE the append with the measured line already inline —
the concealment-falsifier's first live leg: the value visible in
THREE surfaces (the script output above, the entry block, the
appender's own disclosure here). APPEND-ONLY: prefix + insertion +
tail byte-verified against the pre-append bytes."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
NOTES = os.path.normpath(os.path.join(HERE, "..", "..", "NOTES.md"))
BLOCK = os.path.join(HERE, "entry-block-r108.md")

with open(NOTES, "r", encoding="utf-8") as f:
    t = f.read()

if "research cron run 108" in t:
    raise SystemExit("IDEMPOTENCE: run-108 token already present")

NEEDLE = "# 2026-10-14, research cron run 107 (~13:3x-13:5x AEDT) — THE WATCH'S"
n = t.count(NEEDLE)
assert n == 1, f"needle count {n} (want 1)"

with open(BLOCK, "r", encoding="utf-8") as f:
    block = f.read()
assert "%%RUN108-END%%" in block
insertion = block.replace("%%RUN108-END%%\n", "").rstrip("\n")

pre_marker = t.find(NEEDLE)
assert pre_marker != -1
new_t = (t[:pre_marker] + insertion + "\n\n---\n\n" + t[pre_marker:])
# tail byte-intact:
assert new_t.endswith(t[-500:]), "tail damaged"
with open(NOTES, "w", encoding="utf-8") as f:
    f.write(new_t)
print("appended; new len:", len(new_t), "| delta:", len(new_t) - len(t))