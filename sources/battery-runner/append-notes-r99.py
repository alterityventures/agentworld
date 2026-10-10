"""append-notes-r99.py — RUN 99: the NOTES entry, APPEND-ONLY:
gated on the LIVE RUN-98 landing block (the r98 landed state carries
NO marker unit of its own — the instance-28 repair's registered
form: the prior entry's token lives in its heading, the marker chain
ends at the RUN-97 unit). The temporal line computed AT append time
and verified verbatim inside the body; idempotence-gated on the
run-99 heading's count."""
import subprocess

P = "/Users/curtisfox/agentworld/NOTES.md"
TH = subprocess.run(
    ["python3", "/Users/curtisfox/agentworld/sources/temporal-handoff.py"],
    capture_output=True, text=True).stdout.strip()
print("temporal line now:", TH)

src = open("/Users/curtisfox/agentworld/herescratch/"
           "entry-body-r99.md", encoding="utf-8").read()
notes = open(P, encoding="utf-8").read()

# idempotence: the run-99 heading must not exist yet
HEAD99 = "# 2026-10-10, research cron run 99"
if notes.count(HEAD99) != 0:
    raise SystemExit("IDEMPOTENCE STOP: the run-99 heading already present")

# the LANDING GATE: the run-98 block + its fence tail + the RUN-97
# marker unit — the exactly-one form each (the instance-28 class's
# own legs, carried in MY OWN appender this time)
UNIT97 = ("## RUN-97 ENTRY MARKER (do not re-append; the append tool "
          "gates on\n## this string)")
assert notes.count(UNIT97) == 1, (
    "the run-97 marker unit count %d (want 1)" % notes.count(UNIT97))
assert notes.count("## RUN-96 ENTRY MARKER") == 1, (
    "the run-96 marker count %d (want 1)" % notes.count(
        "## RUN-96 ENTRY MARKER"))
TAIL98 = "repo; the python3 -c/heredoc class avoided (the cron guard honored\nLIVE — all readers are files).\n\n## RUN-97 ENTRY MARKER"
assert notes.count(TAIL98) == 1, (
    "the r98 fence-tail -> r97-unit landing form count %d (want 1)"
    % notes.count(TAIL98))

# the temporal line inside the body must be the LIVE computed line
import re
m = re.search(r"## \(elapsed since last entry: [^)]+\)", src)
assert m, "no temporal line in the body"
body_line = m.group(0)
live_line = "## " + TH
if body_line != live_line:
    # the composer wrote a stale measure — repair the BODY in place
    src = src[:m.start()] + live_line + src[m.end():]
    open("/Users/curtisfox/agentworld/herescratch/entry-body-r99.md",
         "w", encoding="utf-8").write(src)
    notes = open(P, encoding="utf-8").read()  # re-read (unchanged)
    print("temporal repaired in the body:", live_line)

raw = open(P, encoding="utf-8").read()
i = raw.index(UNIT97)
block = src.rstrip("\n") + "\n\n"
new = raw[:i] + block + raw[i:]
open(P, "w", encoding="utf-8").write(new)
print("APPEND EXECUTED: NOTES +%d bytes" % (len(new) - len(raw)))

after = open(P, encoding="utf-8").read()
assert after.count(HEAD99) == 1, "the run-99 heading count after append"
assert after.count("research cron run 98") == 1, (
    "the r98 heading count (want 1: the entry; the handoff carries "
    "only the dated-heading form, not this string)")
assert after.count(UNIT97) == 1 and \
    after.count("## RUN-96 ENTRY MARKER") == 1
assert len(after) == len(raw) + len(block)
# the marker chain: the r99 block must sit between the r98 fence tail
# and the RUN-97 unit
assert after.count("all readers are files).\n\n# 2026-10-10, research "
                   "cron run 99") == 1
assert after.count(TAIL98) == 1
print("appended: NOTES +%d bytes; the r98/r97/r96 chain preserved"
      % (len(after) - len(raw)))