"""Reposition run-67's NOTES entry (2026-10-08): the append anchored at
the FILE BOTTOM (carbon's 2026-10-10 blocks) but this log's dated
sequence is NEWEST-FIRST at the TOP — the entry belongs directly above
the run-66 heading. Content moves BYTE-IDENTICAL; no text edited.

Rails honored: git status captured before; only NOTES.md touched; a
round-trip check (cut text == inserted text exactly) gates the write;
marker uniqueness verified before any write.
"""

import hashlib
import sys

PATH = "/Users/curtisfox/agentworld/NOTES.md"

START = "## (elapsed since last entry: 18m; gap-cause: run-adjacent (<2h))"
END = "## 2026-10-10 (cont.)"                 # exclusive end of my block
NEWPOS_ANCHOR = "## 2026-10-08, cron run 66 (~10:40-14:3x AEDT) — THE RUN-65 QUEUE TOP"

with open(PATH, encoding="utf-8") as fh:
    text = fh.read()

i_start = text.find(START)
i_end = text.find(END)
i_new = text.find(NEWPOS_ANCHOR)

assert i_start != -1, "start marker not found"
assert i_end != -1, "end marker not found"
assert i_new != -1, "new-position anchor not found"
assert i_start < i_end, "markers out of order"
assert text.count(START) == 1, "start marker not unique"
assert text.count(NEWPOS_ANCHOR) == 1, "newpos marker not unique"
assert i_start > i_new, "unexpected ordering"

block = text[i_start:i_end]
# the block as inserted ends with "---\n" right before the cont heading
assert block.endswith("---\n"), f"block tail unexpected: {block[-20:]!r}"
sha_before = hashlib.sha256(block.encode()).hexdigest()

# 1) delete from the bottom position (the block includes the blank
#    line before '## 2026-10-10 (cont.)' — keep exactly one separation)
before = text[:i_start]
after = text[i_end:]
removed = text[i_start:i_end]

# normalization: ensure 'before' ends cleanly and 'after' starts with the cont heading
assert after.startswith(END), "after-tail unexpected"

text2 = before + after

# 2) insert at the newest-first position: immediately BEFORE the
#    run-66 heading (with one blank line separation, matching the
#    file's local style)
j = text2.find(NEWPOS_ANCHOR)
assert j > 0
text3 = text2[:j] + block + text2[j:]
# the block already ends with '---\n\n'; ensure exactly the right joins:
fixed = text3.replace(NEWPOS_ANCHOR, "___ANCHOR___", 1)
# sanity: '___ANCHOR___' context should be '...ships.\n\n___ANCHOR___\n'
# — i.e. the block's tail feeds the run-66 heading directly.
k = fixed.find("___ANCHOR___")
ctx_before_anchor = fixed[max(0, k - 40):k]
assert ctx_before_anchor.endswith("---\n"), \
    f"join broken: {ctx_before_anchor[-25:]!r}"

# check the BOTTOM join too: before-block must end with a single blank
# line after carbon's entry: "...metered pool does.\n\n"
tail_before = before[-40:]
assert tail_before.endswith("metered pool does.\n\n"), \
    f"bottom join odd: {tail_before[-30:]!r}"

sha_after = hashlib.sha256(
    text3[text3.find(START):text3.find(START) + len(block)].encode()
).hexdigest()
assert sha_before == sha_after, "block content changed in move"

with open(PATH, "w", encoding="utf-8") as fh:
    fh.write(text3)

print("repositioned OK; block sha:", sha_before[:16],
      "lines moved:", block.count("\n"))