"""prepend-handoff-r107.py — RUN 107: prepend the handoff to
HANDOFF.md (the newest-first form; the legacy tail byte-intact). The
body is READ from handoff-block-r107.md."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
H = os.path.normpath(os.path.join(HERE, "..", "..", "HANDOFF.md"))
BLOCK = os.path.join(HERE, "handoff-block-r107.md")

with open(H, "r", encoding="utf-8") as f:
    t = f.read()

if "research cron run 107" in t:
    raise SystemExit("IDEMPOTENCE: run-107 token already present")

with open(BLOCK, "r", encoding="utf-8") as f:
    head = f.read().rstrip("\n") + "\n\n"

new_t = head + t
assert new_t.endswith(t[-500:]), "tail damaged"
with open(H, "w", encoding="utf-8") as f:
    f.write(new_t)
print("prepended; new len:", len(new_t), "| delta:", len(new_t) - len(t))