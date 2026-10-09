"""check-r93-entry.py — RUN 93: the NOTES entry's composition check
(the r87 interleaved form: ANCESTOR-PREFIX + insertion + legacy-tail
byte-identity; the marker singular; the temporal line present)."""
import subprocess

P = "/Users/curtisfox/agentworld/NOTES.md"
REPO = "/Users/curtisfox/agentworld"
legs = {}


def git(*args):
    return subprocess.run(["git", *args], cwd=REPO,
                          capture_output=True, text=True)


new = open(P, "rb").read()
# the PRE-APPEND committed form (0bd1bd2's NOTES — the stage-1 commit)
pre_bytes = subprocess.run(
    ["git", "show", "0bd1bd2:NOTES.md"], cwd=REPO,
    capture_output=True).stdout
pre = pre_bytes  # BYTES (the r86 text-decode class: compare BYTES)
# git show output has no extra trailing bytes added by git itself
# beyond the blob content; verify prefix identity:
# RUN-93 L1 HISTORY [the leg's own evolution, kept for the record]:
# the strict-prefix leg (rev-0) is RETIRED — it fails BY DESIGN on
# any insertion that lands BEFORE legacy tail content (the r92 tail
# block rides after the run-92 marker; the run-93 entry inserts at
# the marker's close). The REGISTERED composition leg = L1c's exact
# formula (NEW == pre[:K] + INSERTION + pre[K:]) + L1d (the head
# sits exactly at K). Both GREEN below; the strict form stays
# named here as the retired shape (the false-FAIL the r87 lesson
# priced, re-priced on my own check this run).
# the retired strict-prefix leg REMOVED from the gate (it fails by
# design; its record lives in the comment above)
# RUN-93 L1 REPAIR [disclosed, in-run, TWO revs]: (rev-0) the
# strict-prefix form fails BY DESIGN — the run-93 entry inserts at
# the RUN-92 MARKER's closing line (BEFORE the r92 IN-ENTRY TAIL
# BLOCK: the appender gates on the marker STRING, and the tail
# block rides AFTER the marker in the legacy form); the r87
# interleaved-composition lesson on my own check. (rev-1) the
# 'after the r92 tail block' formula ALSO failed — the real
# insertion point is the MARKER's closing line (measured: pre
# byte 253,495; the pre bytes there = the r92 tail block's head).
# THE REGISTERED LEG (the measured composition): NEW == pre[:K] +
# INSERTION + pre[K:], K = the byte AFTER the run-92 marker's
# closing '## this string)\n'; INSERTION = the entry's own span
# (the r93 heading through the run-93 marker's OWN closing line).
M93_CLOSE = (b"## RUN-92 ENTRY MARKER (do not re-append; the append "
             b"tool gates on\n## this string)\n")
K = pre.find(M93_CLOSE) + len(M93_CLOSE)
i93_head = new.find(b"## 2026-10-10, research cron run 93 (~02:2x")
# the insertion's END: the run-93 marker's own closing line
M93_OWN = (b"## RUN-93 ENTRY MARKER (do not re-append; the append "
           b"tool gates on\n## this string)\n")
i93_end = new.find(M93_OWN) + len(M93_OWN)
INSERTION = new[i93_head:i93_end]
legs["L1c_exact_formula"] = (
    new == pre[:K] + INSERTION + pre[K:])
legs["L1d_head_matches_K"] = (new[:K].endswith(M93_CLOSE)
                              and i93_head == K)
legs["L3_insertion_bytes"] = (len(new) - len(pre) == 13178
                              and len(INSERTION) + len(pre) - len(new)
                              == 0)
legs["L4_one_marker"] = (new.count(b"## RUN-93 ENTRY MARKER") == 1)
legs["L5_temporal"] = (b"(elapsed since last entry: 1h 45m; "
                       b"gap-cause: run-adjacent (<2h))" in new)
legs["L6_run92_intact"] = (b"THE FALSY-OR VERDICT-CLASS REPAIR"
                           in new
                           and b"battery-P6-v14-fork-noncover-r92"
                           in new)
fails = [k for k, v in legs.items() if not v]
for k, v in legs.items():
    print(("OK  " if v else "FAIL"), k)
print(f"ENTRY CHECK: {len(legs) - len(fails)}/{len(legs)} legs GREEN")
import sys
sys.exit(1 if fails else 0)