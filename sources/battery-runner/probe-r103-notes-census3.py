"""probe-r103-notes-census3.py — find the r103 entry's own census
sentences (the first §6 already synced; the intro 'No fires' line +
the fence line — their true forms) so the sync can finish."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.normpath(os.path.join(HERE, "..", "..", "NOTES.md"))
t = open(P, encoding="utf-8").read()
i103 = t.find("research cron run 103")
i102 = t.find("research cron run 102 (~03:2x")
block = t[i103:i102]
for probe in ("No fires", "25 recorded", "census: 6 L1", "23 sweep"):
    k = block.find(probe)
    print(f"== {probe!r}: {k}")
    if k >= 0:
        print(repr(block[max(0, k - 120):k + 240]))
        print()