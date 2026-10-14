"""append-notes-r111.py — RUN 111, rev-1: the ONE anchored insertion
into NOTES.md using THE R110 APPENDER'S OWN FORM (the registered
mechanism, the D69 rule): needle = the LIVE r110 heading's first-line
start (unique, count-gated == 1), find it, back up to the line start,
insert ABOVE it with the '---' separator. The block's sentinel line
stripped line-wise. Idempotence-gated on the run-111 token; tail
byte-frozen; ordering-verified (the r111 heading lands ABOVE the
r110 heading); APPEND-ONLY."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
NOTES = os.path.normpath(os.path.join(HERE, "..", "..", "NOTES.md"))
BLOCK = os.path.join(HERE, "entry-block-r111.md")

with open(NOTES, "r", encoding="utf-8") as f:
    t = f.read()

if "research cron run 111" in t:
    raise SystemExit("IDEMPOTENCE: run-111 token already present")

NEEDLE = "# 2026-10-14, research cron run 110 (~17:2x-17:4x AEDT)"
n = t.count(NEEDLE)
assert n == 1, f"needle count {n} (want 1)"

with open(BLOCK, "r", encoding="utf-8") as f:
    block = f.read()
assert "%%RUN111-END%%" in block
assert block.count("%%RUN111-END%%") == 1
line_strip = [ln for ln in block.split("\n")
              if ln.strip() != "%%RUN111-END%%"]
insertion = "\n".join(line_strip).rstrip("\n")
assert "%%RUN111-END%%" not in insertion
assert insertion.startswith("# run-111 entry block")
# the block file's first line is a build marker, not entry content —
# the entry proper starts at its own '# 2026-10-14' heading
first_head = insertion.find("# 2026-10-14")
assert first_head > 0
entry = insertion[first_head:]

pre_marker = t.find(NEEDLE)
line_start = t.rfind("\n", 0, pre_marker) + 1
new_t = (t[:line_start] + entry + "\n\n---\n\n" + t[line_start:])
assert new_t.endswith(t[-500:]), "tail damaged"
assert new_t.count("research cron run 111") == 1
assert (new_t.find("research cron run 111")
        < new_t.find("research cron run 110")), "ordering wrong"
with open(NOTES, "w", encoding="utf-8") as f:
    f.write(new_t)
print("appended; new len:", len(new_t), "| delta:",
      len(new_t) - len(t))
print("ordering OK: r111 heading above r110 heading")