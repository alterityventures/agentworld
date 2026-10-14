"""append-notes-r107.py — RUN 107: the ONE anchored insertion into
NOTES.md, needle-gated on the LIVE RUN-106 heading (the entry the
r106 appender landed — the top of the dated sequence BELOW the r99
fence block), idempotence-gated on the run-107 token, the temporal
line VERBATIM from the recorded append-time read (25m, computed at
append time by temporal-handoff.py). APPEND-ONLY: prefix + insertion
+ tail byte-verified against the pre-append bytes. The entry body is
READ from entry-block-r107.md (the block carries its own %%RUN107-END%%
termination marker — the appender splices at the needle and strips
the marker)."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
NOTES = os.path.normpath(os.path.join(HERE, "..", "..", "NOTES.md"))
BLOCK = os.path.join(HERE, "entry-block-r107.md")

with open(NOTES, "r", encoding="utf-8") as f:
    t = f.read()

if "research cron run 107" in t:
    raise SystemExit("IDEMPOTENCE: run-107 token already present")

NEEDLE = "# 2026-10-14, research cron run 106 (~12:2x-13:3x AEDT) — THE WATCH'S"
n = t.count(NEEDLE)
assert n == 1, f"needle count {n} (want 1)"

with open(BLOCK, "r", encoding="utf-8") as f:
    block = f.read()
assert "%%RUN107-END%%" in block
insertion = block.replace("%%RUN107-END%%\n", "").rstrip("\n")

pre_marker = t.find(NEEDLE)
assert pre_marker != -1
new_t = (t[:pre_marker] + insertion + "\n\n---\n\n" + t[pre_marker:])
# tail byte-intact:
assert new_t.endswith(t[-500:]), "tail damaged"
with open(NOTES, "w", encoding="utf-8") as f:
    f.write(new_t)
print("appended; new len:", len(new_t),
      "| delta:", len(new_t) - len(t))