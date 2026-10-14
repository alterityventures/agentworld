"""prepend-handoff-r108.py — RUN 108: prepend the handoff block to
HANDOFF.md (needle-gated on the LIVE RUN-107 handoff heading; the
legacy tail byte-intact below it)."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
HANDOFF = os.path.normpath(os.path.join(HERE, "..", "..", "HANDOFF.md"))
BLOCK = os.path.join(HERE, "handoff-block-r108.md")

with open(HANDOFF, "r", encoding="utf-8") as f:
    t = f.read()

if "research cron run 108" in t[:2000]:
    raise SystemExit("IDEMPOTENCE: run-108 handoff already present")

NEEDLE = ("# 2026-10-14, research cron run 107 (~13:3x-13:5x AEDT) —"
          " THE WATCH'S")
n = t.count(NEEDLE)
assert n >= 1, "run-107 handoff heading not found"

with open(BLOCK, "r", encoding="utf-8") as f:
    block = f.read().rstrip("\n")

pre = t.find(NEEDLE)
new_t = block + "\n\n---\n\n" + t[pre:]
# the legacy tail byte-intact (everything from the NEEDLE down)
assert new_t.endswith(t[pre:]), "legacy tail damaged"
with open(HANDOFF, "w", encoding="utf-8") as f:
    f.write(new_t)
print("prepended; new len:", len(new_t), "| delta:", len(new_t) - len(t))