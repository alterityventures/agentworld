"""prepend-handoff-r105.py — prepend the r105 handoff block to
HANDOFF.md (the newest-first form; the legacy tail byte-verified)."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
HANDOFF = os.path.normpath(os.path.join(HERE, "..", "..", "HANDOFF.md"))
BLOCK = os.path.expanduser("~/.hermes/cache/scratch/handoff-block-r105.md")

with open(HANDOFF, "r", encoding="utf-8") as f:
    t = f.read()
if "research cron run 105" in t:
    raise SystemExit("IDEMPOTENCE: the run-105 handoff already present")

with open(BLOCK, "r", encoding="utf-8") as f:
    block = f.read().rstrip("\n")

new_t = block + "\n\n---\n\n" + t
assert new_t.endswith(t[-400:]), "tail damaged"
with open(HANDOFF, "w", encoding="utf-8") as f:
    f.write(new_t)
print("prepended; new len:", len(new_t), "| delta:", len(new_t) - len(t))