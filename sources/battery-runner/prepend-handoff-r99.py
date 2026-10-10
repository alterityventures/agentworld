"""prepend-handoff-r99.py — RUN 99: the HANDOFF.md prepend (the r98
form; the r99 block rides at the top of the dated sequence, above
the r98 block). Idempotence-gated on the r99 heading."""
P = "/Users/curtisfox/agentworld/HANDOFF.md"
src = open(P, encoding="utf-8").read()

BLOCK = open("/Users/curtisfox/agentworld/herescratch/"
             "prepend-handoff-r99-block.txt", encoding="utf-8").read()

TOKEN = "## 2026-10-10, research cron run 99"
if TOKEN in src:
    raise SystemExit("IDEMPOTENCE STOP: the r99 handoff block present")
anchor = "## 2026-10-10, research cron run 98"
assert src.count(anchor) == 1, "anchor count %d" % src.count(anchor)
i = src.index(anchor)
new = src[:i] + BLOCK + src[i:]
open(P, "w", encoding="utf-8").write(new)
print("prepended: HANDOFF +%d bytes" % (len(new) - len(src)))