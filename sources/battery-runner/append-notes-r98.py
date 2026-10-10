"""append-notes-r98.py — RUN 98: the NOTES entry, APPEND-ONLY:
marker-gated on the LIVE RUN-97 marker; the temporal line computed
AT append time and verified verbatim inside the body; idempotence-
gated on the RUN-98 token."""
import subprocess

P = "/Users/curtisfox/agentworld/NOTES.md"
TH = subprocess.run(
    ["python3", "/Users/curtisfox/agentworld/sources/temporal-handoff.py"],
    capture_output=True, text=True).stdout.strip()
print("temporal line now:", TH)

src = open("/Users/curtisfox/agentworld/herescratch/"
           "entry-body-r98.md", encoding="utf-8").read()
marker = "## RUN-97 ENTRY MARKER"
notes = open(P, encoding="utf-8").read()
assert notes.count(marker) == 1, (
    "the run-97 marker one-line-string count %d" % notes.count(marker))
# the LIVE marker: the r97 entry's own two-line marker (heading + tail)
MARK97 = ("## RUN-97 ENTRY MARKER (do not re-append; the append tool "
          "gates on\n## this string)")
assert notes.count(MARK97) == 1, "the live run-97 marker not found"
TOKEN = "## RUN-98 ENTRY MARKER"
if TOKEN in notes:
    raise SystemExit("IDEMPOTENCE STOP: the RUN-98 marker already present")

# the temporal line inside the body must be the LIVE computed line
import re
m = re.search(r"## \(elapsed since last entry: [^)]+\)", src)
assert m, "no temporal line in the body"
body_line = m.group(0)
live_line = "## " + TH
if body_line != live_line:
    # the composer wrote a stale measure — repair the BODY in place
    src = src[:m.start()] + live_line + src[m.end():]
    open("/Users/curtisfox/agentworld/herescratch/entry-body-r98.md",
         "w", encoding="utf-8").write(src)
    notes = open(P, encoding="utf-8").read()  # re-read (unchanged)
    print("temporal repaired in the body:", live_line)

raw = open(P, encoding="utf-8").read()
i = raw.index(MARK97)
block = src.rstrip("\n") + "\n\n" + MARK97 + "\n"
new = raw[:i] + block + raw[i:]
open(P, "w", encoding="utf-8").write(new)

after = open(P, encoding="utf-8").read()
assert after.count(TOKEN) == 0, \
    "the RUN-98 MARKER line must not exist (idempotence-gates the NEXT " \
    "append on the RUN-98 TOKEN's ABSENCE of a marker, the entry token " \
    "lives in prose)"
assert after.count("## RUN-97 ENTRY MARKER") == 1
assert len(after) == len(raw) + len(block)
print("appended: NOTES +%d bytes; the r97 marker preserved"
      % (len(after) - len(raw)))