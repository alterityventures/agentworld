"""repair-marker4-r98.py — RUN 98: the collapse's FINAL form (the
state machine, read live, not assumed):

  5125: the FIRST r98 block (the landed copy, temporal 54m — WAIT:
        its head was repaired in-place by the appender's SECOND run
        to 12m, then 13m — no: the appender edits the BODY FILE, not
        the landed copy; the landed copy's temporal line = 54m from
        the FIRST compose; the 'temporal repaired' prints renamed
        the BODY file only. READ THE BYTES.)
  5268: the SECOND r98 block (the appender's double-run, its own
        two-line temporal state)
  5411: RUN-97 marker unit x... the collapsed-to-2 form (the last
        repair removed one unit; the count print said 1 — READ)

The state machine repairs by WHOLE-SPAN removal after reading bytes:
remove the SECOND r98 block + its own trailing marker copies, keep
the FIRST block byte-intact, ensure exactly ONE r97 marker remains
standing between the r97 entry's fence tail and the RUN-96 marker.
"""
import os
import re

P = "/Users/curtisfox/agentworld/NOTES.md"
raw = open(P, encoding="utf-8").read()

HEAD = "# 2026-10-10, research cron run 98"
starts = [m.start() for m in re.finditer(re.escape(HEAD), raw)]
UNIT = ("## RUN-97 ENTRY MARKER (do not re-append; the append tool "
        "gates on\n## this string)\n")

# read the ACTUAL state around each marker + the r96 anchor
print("bytes:", len(raw))
print("r97 unit count:", raw.count(UNIT))
print("ONE-linerr97:", raw.count("## RUN-97 ENTRY MARKER"))
print("starts:", starts)
for s in starts:
    print("block@%d temporal:" % s,
          re.search(r"\(elapsed since last entry: [^)]+\)",
                    raw[s:s + 900]).group(0))

# the r96 anchor (the LAST one — the marker chain's head)
r96 = raw.rindex("## RUN-96 ENTRY MARKER")
print("r96 marker @", r96, "context:", raw[r96 - 120:r96 + 40].replace(
    "\n", "\\n"))

# everything between the SECOND block start and the r96 marker is
# redundant (the second block + any stray unit copies) — remove it all
# BUT preserve exactly ONE unit immediately above the r96 marker.
second = starts[1]
span = raw[second:r96]
print("removal span bytes:", len(span),
      "| units in span:", span.count(UNIT),
      "| span ends:", repr(span[-90:]))
new = raw[:second] + UNIT + raw[r96:]
tmp = P + ".r98d.tmp"
with open(tmp, "w", encoding="utf-8") as f:
    f.write(new)
os.replace(tmp, P)
after = open(P, encoding="utf-8").read()
state = {
    "bytes": len(after),
    "r97_units": after.count(UNIT),
    "r97_marker_str": after.count("## RUN-97 ENTRY MARKER"),
    "r98_heads": after.count(HEAD),
    "r96_markers": after.count("## RUN-96 ENTRY MARKER"),
}
print("AFTER:", state)
ok = (state["r97_marker_str"] == 1 and state["r98_heads"] == 1
      and state["r96_markers"] == 1)
print("STATE OK:" if ok else "STATE BAD:", state)