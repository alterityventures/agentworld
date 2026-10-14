"""append-notes-r115.py — RUN 115: insert the run-115 NOTES entry
ABOVE the live run-114 heading line (the registered r109 form:
anchor at the NEXT entry's heading line, in-file, no python3 -c).
Idempotence-gated on the run-115 token; integrity checks."""
import hashlib

P = "/Users/curtisfox/agentworld/NOTES.md"
BLOCK = ("/Users/curtisfox/agentworld/sources/battery-runner/"
         "entry-block-r115.md")
NEEDLE = "# 2026-10-15, research cron run 114"

txt = open(P, encoding="utf-8").read()
assert "research cron run 115" not in txt, "idempotence: r115 present"
n = txt.count(NEEDLE)
assert n == 1, f"anchor count {n} != 1"

block = open(BLOCK, encoding="utf-8").read().rstrip("\n") + "\n\n"
pre, post = txt.split(NEEDLE, 1)
assert post, "empty tail"
new = pre + block + NEEDLE + post

# integrity: prefix and tail preserved exactly
assert new.startswith(pre + block)
assert new.endswith(post)
assert new.count("research cron run 115") == 1

with open(P, "w", encoding="utf-8") as f:
    f.write(new)
out = open(P, encoding="utf-8").read()
assert out == new
h = hashlib.sha256(out.encode()).hexdigest()[:8]
lines = out.count("\n") + 1
print("inserted above run-114 heading; NOTES sha8:", h, "lines:", lines)