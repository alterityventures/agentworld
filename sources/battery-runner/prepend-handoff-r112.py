"""prepend-handoff-r112.py — RUN 112: prepends this run's handoff
block to HANDOFF.md (the r111's own form, D68-cloned; needle-gated
on the live run-111 heading; idempotence on the run-112 token)."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
HANDOFF = os.path.normpath(os.path.join(HERE, "..", "..", "HANDOFF.md"))
BLOCK = os.path.join(HERE, "handoff-block-r112.md")

with open(HANDOFF, "r", encoding="utf-8") as f:
    t = f.read()

if "research cron run 112" in t:
    raise SystemExit("IDEMPOTENCE: run-112 token already present")

NEEDLE = "# 2026-10-14, research cron run 111 (~17:4x-18:5x AEDT)"
n = t.count(NEEDLE)
assert n == 1, f"needle count {n} (want 1)"

with open(BLOCK, "r", encoding="utf-8") as f:
    block = f.read()
assert "%%HANDOFF112-END%%" in block
assert block.count("%%HANDOFF112-END%%") == 1
# THE D76 REPAIR (the D66 class's second live instance, on this
# prepender's own author): the r112 block carried the sentinel INLINE
# on the fence's last line, the line-wise strip missed it, and the
# leak reached HANDOFF at first prepend — the strip is now BOTH
# line-wise AND substring-wise (the registered r109 form: the
# sentinel-strip INSIDE the appender body, at every granularity).
line_strip = [ln for ln in block.split("\n")
              if ln.strip() != "%%HANDOFF112-END%%"]
insertion = "\n".join(line_strip)
insertion = insertion.replace(" %%HANDOFF112-END%%", "")
insertion = insertion.replace("%%HANDOFF112-END%%", "")
insertion = insertion.rstrip("\n") + "\n\n---\n\n"
assert "%%HANDOFF112-END%%" not in insertion

pre_marker = t.find(NEEDLE)
line_start = t.rfind("\n", 0, pre_marker) + 1
new_t = (t[:line_start] + insertion + t[line_start:])
assert new_t.endswith(t[-500:]), "tail damaged"
assert new_t.count("research cron run 112") == 1
with open(HANDOFF, "w", encoding="utf-8") as f:
    f.write(new_t)
print("prepended; new len:", len(new_t), "| delta:",
      len(new_t) - len(t))