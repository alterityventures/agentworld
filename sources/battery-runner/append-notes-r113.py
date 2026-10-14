"""append-notes-r113.py — RUN 113, rev-1: the ONE anchored insertion
into NOTES.md using THE REGISTERED APPENDER'S OWN FORM (the r109/r112
mechanism; the D66/D76 lessons pre-applied: anchor at the LIVE
run-112 heading's first line — a line NO historical entry shares —
idempotence-gated on the run-113 token; the block's sentinel stripped
line-wise AND substring-wise). Ordering-verified (the r113 heading
lands ABOVE the r112 heading); tail byte-frozen; APPEND-ONLY."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
NOTES = os.path.normpath(os.path.join(HERE, "..", "..", "NOTES.md"))
BLOCK = os.path.join(HERE, "entry-block-r113.md")

with open(NOTES, "r", encoding="utf-8") as f:
    t = f.read()

if "research cron run 113" in t:
    raise SystemExit("IDEMPOTENCE: run-113 token already present")

# THE REGISTERED ANCHOR FORM: the LIVE run-112 heading's first line —
# unique across the whole log by construction (the log carries exactly
# one run-112 heading; historical copies cannot exist because the
# r112 appender verified count==1 at ITS landing).
NEEDLE = "# 2026-10-14, research cron run 112 (~20:0x-21:1x AEDT)"
n = t.count(NEEDLE)
assert n == 1, f"needle count {n} (want 1)"

with open(BLOCK, "r", encoding="utf-8") as f:
    block = f.read()
assert "%%RUN113-END%%" in block
assert block.count("%%RUN113-END%%") == 1
# the sentinel-strip at EVERY granularity (the D76 registered form)
line_strip = [ln for ln in block.split("\n")
              if ln.strip() != "%%RUN113-END%%"]
insertion = "\n".join(line_strip)
insertion = insertion.replace(" %%RUN113-END%%", "")
insertion = insertion.replace("%%RUN113-END%%", "")
insertion = insertion.rstrip("\n")
assert "%%RUN113-END%%" not in insertion
assert insertion.startswith("# run-113 entry block")
# the block file's first lines are build markers, not entry content —
# the entry proper starts at its own '# 2026-10-14' heading
first_head = insertion.find("# 2026-10-14")
assert first_head > 0
entry = insertion[first_head:]

pre_marker = t.find(NEEDLE)
line_start = t.rfind("\n", 0, pre_marker) + 1
new_t = (t[:line_start] + entry + "\n\n---\n\n" + t[line_start:])
assert new_t.endswith(t[-500:]), "tail damaged"
assert new_t.count("research cron run 113") == 1
assert new_t.count("research cron run 112") == 1, (
    "the r112 count==1 gate (historical checks are permanent "
    "instruments) — the entry must not carry the full r112 token")
assert (new_t.find("research cron run 113")
        < new_t.find("research cron run 112")), "ordering wrong"
with open(NOTES, "w", encoding="utf-8") as f:
    f.write(new_t)
print("appended; new len:", len(new_t), "| delta:",
      len(new_t) - len(t))
print("ordering OK: r113 heading above r112 heading")