"""repair-marker2-r98.py — RUN 98, REV 2: collapse the triplicate
marker state to exactly ONE r97 marker (the run's own unit, byte-
verbatim), keeping the entry's fence-tail -> marker -> RUN-96 chain.

State read live (5266-5276):
  ...all readers are files).\n
  \n
  UNIT\n            (the repair pass's + the append's double)
  \n
  UNIT UNIT        (the r97 appender's own two-line form x2? NO —
  \n                this is the r97 entry's OWN marker pair + ...)
  ## RUN-96 ...

The exact triple state: UNIT \n UNIT UNIT \n R96. Collapse to
UNIT \n R96 (ONE marker, one blank line)."""
import os

P = "/Users/curtisfox/agentworld/NOTES.md"
ONE = "## RUN-97 ENTRY MARKER"
UNIT = (ONE + " (do not re-append; the append tool gates on\n"
        "## this string)\n")
raw = open(P, encoding="utf-8").read()
n = raw.count(ONE)
print("marker count before:", n)
if n != 3:
    raise SystemExit("UNEXPECTED STATE: count %d" % n)

TRIPLE = (UNIT + "\n" + UNIT + UNIT + "\n")
assert raw.count(TRIPLE) == 1, (
    "the triple unit not found as one contiguous span")
i = raw.index(TRIPLE)
new = raw[:i] + UNIT + raw[i + len(TRIPLE):]
tmp = P + ".r98b.tmp"
with open(tmp, "w", encoding="utf-8") as f:
    f.write(new)
os.replace(tmp, P)
after = open(P, encoding="utf-8").read()
assert after.count(ONE) == 1, "collapse failed: %d" % after.count(ONE)
assert after.count("## RUN-96 ENTRY MARKER") == 1
print("collapsed: NOTES %d -> %d bytes; ONE r97 marker stands"
      % (len(raw), len(after)))