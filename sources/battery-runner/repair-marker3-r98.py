"""repair-marker3-r98.py — RUN 98: THE DOUBLE-BLOCK COLLAPSE (the
partial-append class's own repair, third round — the discipline's
instance 28 continues, each round NAMED):

State now (read live): TWO copies of the full r98 entry block exist —
the first insert (line ~5125, the run's landed copy WITH its temporal
line 54m) and the second insert (line ~5268, the appender's own
double-run copy with temporal 12m/13m repairs) — each trailing its
own RUN-97 marker copy (3 total with the earlier repair's). ONE
block stays; the byte-form chosen: THE EARLIER COPY (the 5125 form,
fence-true, FIRST-landed = the honest carrier), the later duplicate
REMOVED whole.

This repair reads BOTH blocks, diffs them, removes the SECOND in
full (its own marker copy rides with it), leaving exactly:
  ...all readers are files).  [the r97 fence tail]
  <blank>
  ## RUN-97 ENTRY MARKER (two-line)
  ## RUN-96 ENTRY MARKER (two-line)
  ... [the r96 block]
afterwards, with the r98 entry at its landed position ABOVE the r97
entry — and NO r98 marker (the token's absence idempotence-gates).
"""
import os
import re

P = "/Users/curtisfox/agentworld/NOTES.md"
HEAD = "# 2026-10-10, research cron run 98"
raw = open(P, encoding="utf-8").read()
starts = [m.start() for m in re.finditer(re.escape(HEAD), raw)]
print("r98 block copies:", len(starts))
if len(starts) != 2:
    raise SystemExit("UNEXPECTED STATE: %d copies" % len(starts))

# the marker unit and its count
UNIT = ("## RUN-97 ENTRY MARKER (do not re-append; the append tool "
        "gates on\n## this string)\n")
ONE = UNIT.split(" (")[0]
first, second = starts[0], starts[1]
# the SECOND block ends where its own unit run ends: find the last
# marker unit before the RUN-96 marker AFTER the second start
r96_at_after = raw.index("## RUN-96 ENTRY MARKER", second)
# walk back: the second block's tail = the last UNIT's end before r96
seg = raw[second:r96_at_after]
print("second block span:", len(seg), "units in span:",
      seg.count(ONE))
# build: keep everything BEFORE the second block + the FIRST block's
# own trailing marker region (which lives in the removed span too)
# -> the first block's own marker is the one INSIDE [first, second)?
first_end = raw.index(UNIT, first) + len(UNIT)
first_block = raw[first:second]
print("first block span:", len(first_block),
      "units:", first_block.count(ONE), "marker-at-tail:",
      first_block.rstrip().endswith("## this string)"))
if first_block.count(ONE) != 0:
    raise SystemExit("the first block carries its own marker — remove "
                     "the SECOND block's span only (its units: %d)"
                     % seg.count(ONE))
# remove the second block entirely: raw[:second_keep_point] + raw[r96:]
# where second_keep_point = the byte just past the first block's end
# (which EQUALS second — the first block ends where the second begins)
new = raw[:first_end] + "\n" + raw[r96_at_after:]
tmp = P + ".r98c.tmp"
with open(tmp, "w", encoding="utf-8") as f:
    f.write(new)
os.replace(tmp, P)
after = open(P, encoding="utf-8").read()
marks = after.count(ONE)
blocks = after.count(HEAD)
print("after: r97 markers=%d, r98 blocks=%d, bytes %d -> %d"
      % (marks, blocks, len(raw), len(after)))
if marks != 1 or blocks != 1:
    raise SystemExit("THE COLLAPSE FAILED — inspect live")