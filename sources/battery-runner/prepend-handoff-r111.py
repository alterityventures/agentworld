"""prepend-handoff-r111.py — RUN 111: prepends this run's handoff
block to HANDOFF.md (the r110's own form; needle-gated on the live
run-110 heading; idempotence on the run-111 token)."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
HANDOFF = os.path.normpath(os.path.join(HERE, "..", "..", "HANDOFF.md"))
BLOCK = os.path.join(HERE, "handoff-block-r111.md")

with open(HANDOFF, "r", encoding="utf-8") as f:
    t = f.read()

if "research cron run 111" in t:
    raise SystemExit("IDEMPOTENCE: run-111 token already present")

NEEDLE = "# 2026-10-14, research cron run 110 (~17:2x-17:4x AEDT)"
n = t.count(NEEDLE)
assert n == 1, f"needle count {n} (want 1)"

with open(BLOCK, "r", encoding="utf-8") as f:
    block = f.read()
assert "%%HANDOFF111-END%%" in block
assert block.count("%%HANDOFF111-END%%") == 1
line_strip = [ln for ln in block.split("\n")
              if ln.strip() != "%%HANDOFF111-END%%"]
insertion = "\n".join(line_strip).rstrip("\n") + "\n\n---\n\n"

pre_marker = t.find(NEEDLE)
line_start = t.rfind("\n", 0, pre_marker) + 1
new_t = (t[:line_start] + insertion + t[line_start:])
assert new_t.endswith(t[-500:]), "tail damaged"
assert new_t.count("research cron run 111") == 1
with open(HANDOFF, "w", encoding="utf-8") as f:
    f.write(new_t)
print("prepended; new len:", len(new_t), "| delta:",
      len(new_t) - len(t))