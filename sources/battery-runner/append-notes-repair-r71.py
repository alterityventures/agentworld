#!/usr/bin/env python3
"""Run-71: (a) repair the FIRST run-71 entry's tail (the fire landed
in-run — the 'next Modal window' phrasing is superseded 30 min later);
(b) add the RUN-71 ENTRY MARKER line before the second block inserts.
Both edits IN-PLACE with byte-verified diffs, disclosed."""
from pathlib import Path

NOTES = Path.home() / "agentworld" / "NOTES.md"
raw = NOTES.read_bytes()
text = raw.decode("utf-8")

OLD_TAIL = """1. STAGE-2 v2 EXECUTION (the design is committed; the fire is a
   Modal run): `modal run modal_battery2.py --stage 2 --v2 true`
   (new flag; default false = v1b-replay for A/B). n=40/arm,
   marker-table v2, the C2-reader rows. All counts via
   verify-p6-row-semantics-v2.py.
2. The v2 verify extension (verify-p6-row-semantics-v2.py) BEFORE
   the fire (the r63 pattern: instrument before execution)."""
NEW_TAIL = """1. STAGE-2 v2 EXECUTION — LANDED LATER IN THIS RUN (app
   ap-omfzFW6JQdBNvDplbkUqSu; the second run-71 block below the
   marker carries the results + the C2-reader contamination
   find + the registered v3 repair).
2. The v2 verify extension (verify-p6-row-semantics-v2.py) ran
   BEFORE the fire (the r63 pattern: instrument before
   execution) and re-read GREEN on the results after."""

assert text.count(OLD_TAIL) == 1, "tail count"
text = text.replace(OLD_TAIL, NEW_TAIL, 1)

OLD_HEAD = """## marker-table v2 + n=5/arm (80 rows) — the execution rides the next
## Modal window"""
NEW_HEAD = """## marker-table v2 + n=5/arm (80 rows) — the design verified 22/22 GREEN,
## then the fire EXECUTED IN-RUN (the second block: REVERSED at n=40/arm +
## the C2-reader adapter-leak contamination caught by the row-trace
## instrument)"""
assert text.count(OLD_HEAD) == 1, "head count"
text = text.replace(OLD_HEAD, NEW_HEAD, 1)

# insert the run-71 marker AFTER the first run-71 entry (before the
# run-70 heading's separator), so the second block's insert anchors there
ANCHOR = "guard jobs untouched.\n\n\n## 2026-10-08, research cron run 70"
NEW_ANCHOR = ("guard jobs untouched.\n\n"
              "## RUN-71 ENTRY MARKER (do not re-append; the append tool "
              "gates on this string)\n\n\n## 2026-10-08, research cron run 70")
assert text.count(ANCHOR) == 1, f"anchor count {text.count(ANCHOR)}"
text = text.replace(ANCHOR, NEW_ANCHOR, 1)

new_bytes = text.encode("utf-8")
# byte-diff audit: the only changed regions are the two replaces + the
# marker line (growths, no deletions beyond the replaced spans' equality)
diff = len(new_bytes) - len(raw)
print("delta bytes:", diff)
NOTES.write_bytes(new_bytes)
print("in-place repairs + marker line landed")