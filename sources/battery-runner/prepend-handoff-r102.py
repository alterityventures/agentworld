"""prepend-handoff-r102.py — RUN 102: prepend the handoff block to
HANDOFF.md (the r101 form: the block goes at the TOP; the legacy
tail byte-frozen + verified; the double-heading form of the
prior prepend carried [the file's own convention: the topmost
'# HANDOFF — agentworld research thread' line rides every new
block])."""
import hashlib
import os

REPO = os.path.expanduser("~/agentworld")
H = os.path.join(REPO, "HANDOFF.md")
BLOCK = os.path.join(REPO, "sources/battery-runner",
                     "handoff-block-r102.md")

block = open(BLOCK).read().rstrip("\n") + "\n"
with open(H, encoding="utf-8") as f:
    old = f.read()

# the legacy tail's identity: everything currently in the file
old_sha = hashlib.sha256(old.encode()).hexdigest()
tail_marker = "# HANDOFF — agentworld research thread"

if "research cron run 102" in old[:2000]:
    raise SystemExit("IDEMPOTENCE STOP: run-102 already prepended")

new = block + "\n" + old
with open(H, "w", encoding="utf-8") as f:
    f.write(new)

with open(H, encoding="utf-8") as f:
    after = f.read()
ok_prefix = after.startswith(block)
tail = after[len(block) + 1:]
ok_tail = hashlib.sha256(tail.encode()).hexdigest() == old_sha
print("handoff prepend:", len(block), "bytes")
print("prefix-ok:", ok_prefix, "| legacy-tail-ok:", ok_tail)
if not (ok_prefix and ok_tail):
    raise SystemExit("HANDOFF COMPOSITION FAILED")