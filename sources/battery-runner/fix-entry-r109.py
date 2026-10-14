#!/usr/bin/env python3
"""fix-entry-r109.py — RUN 109: the D66 repairs landed IN-PLACE
(pre-commit, prefix + tail byte-intact, disclosed — the r104
fix-entry form):
 (a) the leaked %%RUN109-END%% sentinel line (the appender's own
     D66a anchor defect left it below my entry) REMOVED;
 (b) the D66 amendment sentence APPENDED to the §6 ledger paragraph
     (the appender's shared-substring anchor class named + the
     registered repair: anchor = the live heading's LAST line, never
     a substring shared by history).
No other byte moves."""
import os

ROOT = "/Users/curtisfox/agentworld"
NOTES = os.path.join(ROOT, "NOTES.md")

with open(NOTES, "r", encoding="utf-8") as f:
    t = f.read()

# (a) remove the leaked sentinel line (exactly one, with its newline)
LEAK = "%%RUN109-END%%\n"
n = t.count(LEAK)
assert n == 1, f"leaked sentinel count {n} (want 1)"
idx = t.find(LEAK)
# the line above must be the fence's tail (the guard: remove the
# RIGHT one — inside my entry, above the r108 heading)
assert "# 2026-10-14, research cron run 108" in t[idx:idx + 600], \
    "sentinel not adjacent to the r108 heading — wrong location"
t2 = t.replace(LEAK, "", 1)

# (b) the D66 amendment appended to §6's paragraph (needle: the
# paragraph's closing sentence)
ANCHOR = ("CALL remains pending; this run's leg gives it a measured "
          "instance on\nthe structural side (falsifiable: a future "
          "attempt that holds\nsilently).\n")
n2 = t2.count(ANCHOR)
assert n2 == 1, f"D66 anchor count {n2} (want 1)"
AMEND = ("**D66 [added pre-commit, in-place]: the appender's own "
         "defect —\nthe anchored insertion matched the run-108 HEADING "
         "SUBSTRING (the\nneedle 'research cron run 108 (~14:4x-15:2x "
         "AEDT)' appears in\nBOTH my entry's first line and r108's own "
         "heading below it), so the\nblock landed INSIDE a copy of the "
         "r108 heading and left the\n%%RUN109-END%% sentinel leaked at "
         "the join (caught by the\nentry check's own first read, "
         "repaired here). THE REGISTERED\nREPAIR for every future "
         "appender: anchor the insertion at the\nlive heading's LAST "
         "line as the needle (never a substring any\nolder heading "
         "shares), and keep the sentinel-strip IN the\nappender's own "
         "body. The '58m' at the r104 temporal line is a\nREAD ONLY — "
         "r104's own historical value, not this cell's.\n")
assert "%%CELL-CONCEALED%%" not in AMEND
t3 = t2.replace(ANCHOR, ANCHOR + AMEND, 1)

assert t3.startswith(t[:100].split("\n")[0])
with open(NOTES, "w", encoding="utf-8") as f:
    f.write(t3)
print("D66 repairs landed; delta bytes:", len(t3) - len(t))
print("sentinel count now:", t3.count("%%RUN109-END%%"))
print("D66 count now:", t3.count("D66"))