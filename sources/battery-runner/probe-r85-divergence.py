"""probe-r85-divergence.py — RUN 85: head bytes 1,336,616 vs cur
1,346,733: diff = 10,117 = my append size EXACTLY. But prefix-holds =
FALSE — the divergence is INSIDE the first bytes, not the append. The
append tool wrote via temp+os.replace — did it corrupt the prefix?
Or: TEXT vs BYTES mismatch — git show (text=True) decodes UTF-8;
open().read() also text. If some byte sequence decodes differently
(unicode normalization?) no — same bytes. The real suspect: the r85
entry INSERTED at the RUN-84 marker — which sits at line 2746 of
2,760... the FILE is 21,831 lines; the marker is MID-FILE; the entry
inserted there is a MID-FILE insertion, not an append! The prefix
test SHOULD fail (the tail after the marker changed). The run-84
append tool inserted after MARK84 (MID-FILE) — 'APPEND-ONLY' in this
log's semantics = insert-after-anchor (the anchored-append form,
run-66's registered instrument), NOT file-tail append. So my v1/v2
check's 'pure insertion at HEAD-prefix' form is the WRONG instrument
for the anchored-insert semantics. The CORRECT check: the pre-anchor
bytes identical + the inserted block exact + the post-anchor bytes
identical. Rebuild the check around anchor-split.
"""
import subprocess

HERE = "/Users/curtisfox/agentworld"
head = subprocess.run(["git", "-C", HERE, "show", "HEAD:NOTES.md"],
                      capture_output=True, text=True).stdout
cur = open(HERE + "/NOTES.md").read()

MARK84 = ("## RUN-84 ENTRY MARKER (do not re-append; the append tool "
          "gates on\n## this string)")

def split_at(s, marker):
    i = s.find(marker)
    assert i >= 0
    j = i + len(marker)
    return s[:j], s[j:]

pre_h, post_h = split_at(head, MARK84)
pre_c, post_c = split_at(cur, MARK84)
print("pre-anchor identical:", pre_h == pre_c)
print("post-anchor growth:", len(post_c) - len(post_h), "bytes")
print("post_h starts:", repr(post_h[:60]))
print("post_c starts:", repr(post_c[:60]))
# is post_c == inserted + post_h?
ins = post_c[:len(post_c) - len(post_h)]
print("suffix preserved:", post_c.endswith(post_h))
print("inserted block opens with temporal line:",
      ins.lstrip("\n").startswith("(elapsed since last entry:"))
print("ins first line:", repr(ins.split("\n")[0] if ins else ""))
print("ins len:", len(ins.encode()))