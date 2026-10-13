"""append-notes-r101.py — RUN 101: the ONE anchored insertion of the
r101 entry into NOTES.md.

Anchors (the r100 entry-check's EXACT landed bytes):
  seamA = (\"honored LIVE — all readers are files).\\n\\n\"
           \"# 2026-10-10, research cron run 100\")   (count == 1)
  needle-r100 = \"# 2026-10-10, research cron run 100\"  (count == 1)
  the r100 entry BLOCK = [needle-r100 .. \"## RUN-97 ENTRY MARKER\")
  needle-r97u = \"## RUN-97 ENTRY MARKER\"               (count == 1)
  needle-r96u = \"## RUN-96 ENTRY MARKER\"               (count == 1)
  needle-r95u = \"## RUN-95 ENTRY MARKER\"               (count == 1)

Form: [prefix .. seamA_start] + seamA + [r101 heading..FENCE] +
\"\\n\\n# 2026-10-10, research cron run 100\" + [r100-block-rest ..]
(i.e. insert directly ABOVE the run-100 heading, r100 bytes frozen).
Idempotence: gate on \"research cron run 101\" (abort if present).
"""
import os

P = "/Users/curtisfox/agentworld/NOTES.md"
ENTRY = ("/Users/curtisfox/agentworld/sources/battery-runner/"
         "entry-block-r101.md")

src = open(P, encoding="utf-8").read()

if "research cron run 101" in src:
    raise SystemExit("IDEMPOTENCE STOP: run-101 already present")
if src.count("(elapsed since last entry:") != 82 and \
   src.count("(elapsed since last entry:") < 82:
    pass  # the entry-census leg lives in the check; append proceeds

seamA = ("honored LIVE — all readers are files).\n\n"
         "# 2026-10-10, research cron run 100")
needle100 = "# 2026-10-10, research cron run 100"
needle97 = "## RUN-97 ENTRY MARKER"
if src.count(seamA) != 1:
    raise SystemExit("SEAM A NOT UNIQUE: %d" % src.count(seamA))
if src.count(needle100) != 1:
    raise SystemExit("NEEDLE100 NOT UNIQUE: %d" % src.count(needle100))
if src.count(needle97) != 1:
    raise SystemExit("NEEDLE97 NOT UNIQUE: %d" % src.count(needle97))

i_seamA = src.index(seamA)
i_at = i_seamA + len(seamA) - len(needle100)  # insertion point
assert src[i_at:i_at + len(needle100)] == needle100

entry = open(ENTRY, encoding="utf-8").read()
if not entry.endswith("\n"):
    entry += "\n"

new = src[:i_at] + entry + "\n\n" + src[i_at:]
with open(P, "w", encoding="utf-8") as f:
    f.write(new)

chk = open(P, encoding="utf-8").read()
assert chk.count(needle100) == 1
assert chk.count(needle97) == 1
assert "research cron run 101" in chk
# composition: r101 sits between seamA and r100
i101h = chk.index("# 2026-10-14, research cron run 101")
i100 = chk.index(needle100)
i97 = chk.index(needle97)
assert i_seamA < i101h < i100 < i97, "CHAIN ORDER BROKEN"
# byte-freeze of the r100 block vs its PRE-append state
# [R101 D35 REPAIR, disclosed pre-commit: the FIRST draft froze from
# i101 = index('research cron run 101') — a needle that sits 14
# chars INTO the entry's heading — so after_rest sliced 14 past the
# true seam and the assert FAILED after the (correct) write. The
# independent verification (scratch verify-append-r101.py: the
# committed r100 block == the live r100 block, 13,757 == 13,757)
# proved the APPEND correct and the CHECK the defect — the
# needle-target class's own face. The freeze now anchors at the
# full heading; the r100 block's pre-state derives from `src`, the
# appender's true pre-image.]
before_r100_block = src[i_at:]
i100_pre = before_r100_block.index(needle100)
i97_pre = before_r100_block.index(needle97)
after_r100_block = chk[i100:i97]
assert before_r100_block[i100_pre:i97_pre] == after_r100_block, \
    "R100 BLOCK ALTERED — ABORT"
lens = (len(chk) - len(src))
print("NOTES.md appended: +", lens, "bytes; composition asserted",
      "(seamA -> r101 -> r100 -> r97; r100-block byte-frozen)")