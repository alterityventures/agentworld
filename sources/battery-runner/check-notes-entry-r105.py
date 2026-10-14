"""check-notes-entry-r105.py — RUN 105: the entry's own machine-check
(the r104 form): needles read the APPENDED bytes + the composition legs."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
NOTES = os.path.normpath(os.path.join(HERE, "..", "..", "NOTES.md"))

t = open(NOTES, encoding="utf-8").read()
legs = []


def leg(name, cond):
    legs.append((name, bool(cond)))


# (1) exactly ONE run-105 heading; temporal line verbatim
leg("one run-105 heading",
    t.count("research cron run 105 (~11:0x") == 1)
leg("temporal line verbatim (4h 8m)",
    "(elapsed since last entry: 4h 8m; gap-cause: machine on through gap, "
    "no sleep events logged — cause unrecorded (carbon's word needed))"
    in t)
# (2) the prior r104 entry intact BELOW (exactly once, and after mine)
i105 = t.find("research cron run 105 (~11:0x")
i104 = t.find("research cron run 104 (~07:2x")
leg("prior r104 entry intact below",
    t.count("research cron run 104 (~07:2x") == 1 and 0 <= i105 < i104)
# (3) entry chains: the reconcile + the two probes named
leg("entry chains (reconcile + probes)",
    "check-r105-tail.py 11/11 GREEN" in t
    and "probe-tokenhead-r105.py" in t and "probe-hole21-r105.py" in t)
# (4) the headline numbers verbatim
leg("headline numbers verbatim",
    "law.predict('Llama3') on the r93-cursor bytes = 2,262" in t
    and "9 singletons + 21 multi-block" in t
    and "ZERO head-blocked, ZERO tail-blocked" in t)
# (5) the D53 chain disclosed in-entry
leg("D53 chain (cbb8f32c named)",
    "cbb8f32c" in t and "cdc56f7e" in t and "D53" in t)
# (6) bets recorded
leg("bets recorded", "the token-head law, 0.6" in t
    and "r103 bet-5 (the hole-consensus, 0.7)" in t)
# (7) fence: ZERO fetches this run
leg("fence zero-fetch", "public fetches: ZERO this run" in t)
# (8) no stray placeholder tokens
leg("no stray placeholders",
    "%TEMPORAL%" not in t and "%%RUN105-END%%" not in t)
# (9) the chapter line-number check (the 25th paper-ready sentence)
leg("25th paper-ready line present", "TWENTY-FIFTH paper-ready" in t)

fails = [n for n, ok in legs if not ok]
print(f"{len(legs) - len(fails)}/{len(legs)} legs GREEN")
for n, ok in legs:
    print(("  PASS  " if ok else "  FAIL  ") + n)
sys.exit(1 if fails else 0)