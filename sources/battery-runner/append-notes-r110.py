"""append-notes-r110.py — RUN 110, rev-2: the ONE anchored insertion
into NOTES.md using THE R109 APPENDER'S OWN FORM (the proven
mechanism): needle = the LIVE r109 heading's first-line start
(unique, count-gated == 1), find it, back up to the line start,
insert ABOVE it with the '---' separator. The block's sentinel line
stripped line-wise. Idempotence-gated on the run-110 token; tail
byte-frozen; APPEND-ONLY.

REV-1's DEFECT (disclosed, D69): the rev-1 appender anchored INSIDE
the r109 block (after the heading's closer line) — the insertion
landed between the r109 entry's closer and its body, which is NOT
the dated sequence's form; caught by the appender's own 'entry sits
ABOVE r109 heading' shape check BEFORE the commit, the file restored
byte-exact from HEAD (sha a1dbcf96 re-verified), and the appender
rewritten to the r109 form (insert the new entry's WHOLE block — its
own heading + body + fence — directly above the previous entry's
HEADING LINE; the block carries the '---' separator; the previous
heading stays the entry boundary)."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
NOTES = os.path.normpath(os.path.join(HERE, "..", "..", "NOTES.md"))
BLOCK = os.path.join(HERE, "entry-block-r110.md")

with open(NOTES, "r", encoding="utf-8") as f:
    t = f.read()

if "research cron run 110" in t:
    raise SystemExit("IDEMPOTENCE: run-110 token already present")

NEEDLE = "# 2026-10-14, research cron run 109 (~15:1x-16:1x AEDT)"
n = t.count(NEEDLE)
assert n == 1, f"needle count {n} (want 1)"

with open(BLOCK, "r", encoding="utf-8") as f:
    block = f.read()
assert "%%RUN110-END%%" in block
assert block.count("%%RUN110-END%%") == 1
line_strip = [ln for ln in block.split("\n")
              if ln.strip() != "%%RUN110-END%%"]
insertion = "\n".join(line_strip).rstrip("\n")
assert "%%RUN110-END%%" not in insertion
assert insertion.startswith("# run-110 entry block")
# the block file's first line is a build marker, not entry content —
# the entry proper starts at its own '# 2026-10-14' heading
first_head = insertion.find("# 2026-10-14")
assert first_head > 0
entry = insertion[first_head:]

pre_marker = t.find(NEEDLE)
line_start = t.rfind("\n", 0, pre_marker) + 1
new_t = (t[:line_start] + entry + "\n\n---\n\n" + t[line_start:])
assert new_t.endswith(t[-500:]), "tail damaged"
assert new_t.count("research cron run 110") == 1
assert (new_t.find("research cron run 110")
        < new_t.find(NEEDLE)), "ordering wrong"
with open(NOTES, "w", encoding="utf-8") as f:
    f.write(new_t)
print("appended; new len:", len(new_t), "| delta:",
      len(new_t) - len(t))
print("ordering OK: r110 heading above r109 heading")