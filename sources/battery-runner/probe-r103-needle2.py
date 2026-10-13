"""probe-r103-needle2.py — the two remaining un-truthed needles:
the 17/17 form in the r103 block (where is it?) and the idempotence
needle's true wrap ('the WATCH'S\n# SWEEP-10' vs the landed prefix)."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.normpath(os.path.join(HERE, "..", "..", "NOTES.md"))
t = open(P, encoding="utf-8").read()
i = t.find("research cron run 103")
block = t[i:i + 13000]
for probe in ("17/17 legs", "GREEN\nFIRST-READ", "17/17",
              "FIRST-READ"):
    k = block.find(probe)
    print(f"{probe!r}: {k}")
    if k >= 0:
        print("   ", block[max(0, k - 70):k + 70])
print("count 'the WATCH'S\\n# SWEEP-10 (the FOURTH':",
      t.count("the WATCH'S\n# SWEEP-10 (the FOURTH"))
print("true wrap:", repr(t[i - 90:i + 120]))