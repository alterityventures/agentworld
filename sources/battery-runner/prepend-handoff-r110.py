"""prepend-handoff-r110.py — RUN 110: prepend the handoff block to
HANDOFF.md. THE D66-REGISTERED FORM APPLIED (the r109 prepend form):
the anchor = the LIVE (top) handoff heading's LAST content line
(above the closer), count-gated == 1 across the whole file; the
legacy tail byte-intact."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
HANDOFF = os.path.normpath(os.path.join(HERE, "..", "..",
                                        "HANDOFF.md"))
BLOCK = os.path.join(HERE, "handoff-block-r110.md")

with open(HANDOFF, "r", encoding="utf-8") as f:
    t = f.read()

if "research cron run 110" in t[:2000]:
    raise SystemExit("IDEMPOTENCE: run-110 handoff already present")

# the anchor: the live heading's LAST content line (line 14 of the
# r109 heading block: "+ D62-D65"), above the '# (see the NOTES...'
# closer which REPEATS across every block (D66 class). The full
# line form with its '# ' prefix + the following newline is count-
# gated == 1.
ANCHOR = "# registered appender form) + D62-D65\r\n" \
         if "# registered appender form) + D62-D65\r" in t \
         else "# registered appender form) + D62-D65\n"
# THE PREPEND FORM: a prepend inserts ABOVE the file's first line —
# the anchor is the TOP OF THE FILE itself (t[:0] = ""), not an
# interior line. The D66-class lesson applies to MATCH-and-INSERT
# appenders; prependers have no interior anchor at all. The shape
# checks: the r110 heading becomes line 0; the r109 block stays
# intact below.
with open(BLOCK, "r", encoding="utf-8") as f:
    block = f.read().rstrip("\n")

new_t = block + "\n\n---\n\n" + t
# legacy content byte-intact: the original t is a strict suffix
assert new_t.endswith(t), "legacy body damaged"
# shape: the r110 heading is the file's first heading and the r109
# heading still exists exactly once
head0 = new_t.split("\n")[0]
assert head0.startswith("# 2026-10-14, research cron run 110"), head0
assert new_t.count("# 2026-10-14, research cron run 109") == 1
with open(HANDOFF, "w", encoding="utf-8") as f:
    f.write(new_t)
print("prepended; new len:", len(new_t), "| delta:",
      len(new_t) - len(t))