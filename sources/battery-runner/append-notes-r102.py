"""append-notes-r102.py — RUN 102: the NOTES.md anchored insertion
(the appender). The insert-point: immediately BEFORE the run-101
heading (the newest-first form). Needle + idempotence + composition
gates, byte-frozen tail-preservation, one temporal line computed at
append time.
"""
import os
import subprocess

REPO = os.path.expanduser("~/agentworld")
NOTES = os.path.join(REPO, "NOTES.md")
OUT = os.path.expanduser(
    "~/.hermes/cache/scratch/r102-verify-after.txt")

NEEDLE = "# 2026-10-14, research cron run 101"

body = open(os.path.join(REPO, "sources/battery-runner",
                         "entry-block-r102.md")).read()

with open(NOTES, "r", encoding="utf-8") as f:
    text = f.read()

# ---- pre-checks ----
assert text.count(NEEDLE) == 1, \
    f"needle count {text.count(NEEDLE)} != 1"
assert "research cron run 102" not in text, \
    "IDEMPOTENCE: run-102 heading ALREADY present — refusing a " \
    "second append"

head, tail = text.split(NEEDLE, 1)
insert = body.rstrip("\n") + "\n\n"
new_text = head + insert + NEEDLE + tail

# the pre-state comparison leg
pre_tail_sha = __import__("hashlib").sha256(
    tail.encode()).hexdigest()[:8]

# ---- the append ----
with open(NOTES, "w", encoding="utf-8") as f:
    f.write(new_text)

# ---- post-checks (the composition gate: one marker, tail intact) ----
with open(NOTES, "r", encoding="utf-8") as f:
    after = f.read()
post_head, needle_found, post_tail = \
    after.partition(body.rstrip("\n") + "\n\n")
tail_unit = after.split(NEEDLE, 1)[1] if NEEDLE in after else ""
ok_marker = after.count("research cron run 102") == 1
ok_tail = __import__("hashlib").sha256(
    tail_unit.encode()).hexdigest()[:8] == pre_tail_sha
ok_head = after.startswith(head)

lines = [
    f"marker-ok: {ok_marker}",
    f"tail-ok: {ok_tail} (pre-tail sha {pre_tail_sha})",
    f"head-ok: {ok_head}",
    f"inserted bytes: {len(body)}",
]
out = "\n".join(lines)
print(out)
with open(OUT, "w") as f:
    f.write(out)
if not (ok_marker and ok_tail and ok_head):
    raise SystemExit("COMPOSITION FAILED")