"""repair-marker-r98.py — RUN 98: the r97 marker ABSENCE, named and
repaired BEFORE the r98 append (the marker-injection instance's class
kin, the run-97/98 pair's own find).

THE FIND [the discipline's instance 28, pre-incident]: the r97
appender's OWN assert (after.count('## RUN-97 ENTRY MARKER') == 1)
PASSED at append time — reading the assert's own line in the block? No:
the r97 block's fence line carries 'the RUN-97 token' (lowercase 'run-
97 token'), NOT the marker string; the assert's needle lives only in
the APPENDER's own source (herescratch/). The check-notes-entry-r97
check (the 7/7 GREEN) had NO leg asserting the r97 marker's presence —
its leg-2 asserted the RUN-96 marker — so the chain's GREEN rides on
asserts that share MY OWN blind spot. The landed r97 entry thus left
the marker chain HEADLESS for run-97 (the r96 marker = the live
anchor; no RUN-97 marker exists anywhere in NOTES.md).

THE REPAIR [the instance-24 form, corrected]: insert the r97 marker
TWO-LINE form directly below the r97 entry's own tail (above the
RUN-96 marker — the block rides ABOVE its marker per the run-97
form), byte-anchored; then the r98 appender gates on the LIVE RUN-97
marker as designed.

Insertion point: the line '# DUBIOUS disclosed in-row); commit
messages via -F files from OUTSIDE the repo; the python3 -c/heredoc
class avoided...all readers are files).' — the r97 FENCE's own tail —
followed by the blank line + the RUN-96 marker. The marker inserts
between them.
"""
import os

P = "/Users/curtisfox/agentworld/NOTES.md"
MARK97 = ("## RUN-97 ENTRY MARKER (do not re-append; the append tool "
          "gates on\n## this string)\n")
raw = open(P, encoding="utf-8").read()
if "## RUN-97 ENTRY MARKER" in raw:
    raise SystemExit("IDEMPOTENCE STOP: the r97 marker already present")

FENCE_TAIL = ("# OUTSIDE the repo; the python3 -c/heredoc class avoided "
              "(the cron\n# guard honored LIVE — all readers are files).\n")
assert raw.count(FENCE_TAIL) == 1, (
    "the r97 fence-tail anchor count %d" % raw.count(FENCE_TAIL))
i = raw.index(FENCE_TAIL) + len(FENCE_TAIL)
# expect the blank line then the RUN-96 marker
seg = raw[i:i + 80]
assert seg.startswith("\n## RUN-96 ENTRY MARKER"), \
    "the insertion point is not the blank-blank-R96 boundary: %r" % seg[:40]

new = raw[:i] + "\n" + MARK97 + raw[i:]
tmp = P + ".r98.tmp"
with open(tmp, "w", encoding="utf-8") as f:
    f.write(new)
os.replace(tmp, P)
after = open(P, encoding="utf-8").read()
assert after.count("## RUN-97 ENTRY MARKER") == 1
assert after.count("## RUN-96 ENTRY MARKER") == 1
assert len(after) == len(raw) + len(MARK97) + 1
print("r97 marker repaired in: NOTES +%d bytes (the headless chain closed)"
      % (len(after) - len(raw)))