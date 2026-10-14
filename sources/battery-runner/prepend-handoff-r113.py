"""prepend-handoff-r113.py — RUN 113: prepends this run's handoff
block to HANDOFF.md (the r112's own form, D68-cloned; needle-gated
on the live run-112 heading; idempotence on the run-113 token; the
D76 registered sentinel-strip at every granularity)."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
HANDOFF = os.path.normpath(os.path.join(HERE, "..", "..", "HANDOFF.md"))
BLOCK = os.path.join(HERE, "handoff-block-r113.md")

with open(HANDOFF, "r", encoding="utf-8") as f:
    t = f.read()

if "research cron run 113" in t:
    raise SystemExit("IDEMPOTENCE: run-113 token already present")

NEEDLE = "# 2026-10-14, research cron run 112 (~20:0x-21:1x AEDT)"
n = t.count(NEEDLE)
assert n == 1, f"needle count {n} (want 1)"

with open(BLOCK, "r", encoding="utf-8") as f:
    block = f.read()
assert "%%HANDOFF113-END%%" in block
assert block.count("%%HANDOFF113-END%%") == 1
# THE D76 REGISTERED FORM: the sentinel-strip at EVERY granularity
line_strip = [ln for ln in block.split("\n")
              if ln.strip() != "%%HANDOFF113-END%%"]
insertion = "\n".join(line_strip)
insertion = insertion.replace(" %%HANDOFF113-END%%", "")
insertion = insertion.replace("%%HANDOFF113-END%%", "")
insertion = insertion.rstrip("\n") + "\n\n---\n\n"
assert "%%HANDOFF113-END%%" not in insertion

pre_marker = t.find(NEEDLE)
line_start = t.rfind("\n", 0, pre_marker) + 1
new_t = (t[:line_start] + insertion + t[line_start:])
assert new_t.endswith(t[-500:]), "tail damaged"
assert new_t.count("research cron run 113") == 1
assert (new_t.find("research cron run 113")
        < new_t.find("research cron run 112")), "ordering wrong"
with open(HANDOFF, "w", encoding="utf-8") as f:
    f.write(new_t)
print("prepended; new len:", len(new_t), "| delta:",
      len(new_t) - len(t))
print("ordering OK: r113 block above r112 block")