"""check-notes-entry-r103.py — the entry check (the r102 form):
committed-state needles for the run-103 block — heading present
exactly once, the temporal line verbatim, the key numbers present as
written, the fence line present, the temporal-composition rule (the
line computed at append time rides verbatim), and the prior-entry
integrity (the r102 heading + marker count unchanged)."""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.normpath(os.path.join(HERE, "..", "..", "NOTES.md"))
with open(P, "r", encoding="utf-8") as f:
    t = f.read()

legs = []


def leg(name, cond):
    legs.append((name, bool(cond)))


# (1) exactly one run-103 heading
leg("one run-103 heading",
    t.count("research cron run 103") == 1)
# (2) the temporal line verbatim (computed at append time)
leg("temporal line verbatim",
    "## (elapsed since last entry: 59m; gap-cause: run-adjacent (<2h))"
    in t)
# (3) heading precedes the run-102 heading (newest-first)
i103 = t.find("research cron run 103")
i102 = t.find("research cron run 102 (~03:2x")
leg("newest-first order (103 above 102)", 0 < i103 < i102)
# (4) the r102 block intact below (spot needles — byte-truthed: the
# claims row-id lives in CLAIMS.json, NOT the NOTES entry; the NOTES
# spot needles are the heading + the entry's own census line)
leg("r102 block intact",
    "SWEEP-9 (the THIRD maintenance read" in t
    and "45 recorded" in t
    and "battery-P6-r102-sweep9-second-face-operator"
    in open(os.path.join(HERE, "CLAIMS.json"),
            encoding="utf-8").read())
# (5) the entry's key numbers present (needles byte-truthed vs the
# landed form — the D-repair: five rev-1 needles were wrap/blind
# guesses, the r100-D5 class on the check's own author)
for needle in (
        "5,136 holds\nEXACTLY",
        "read('Qwen3') 2613 ⊊ read('qwen_3')",
        "536 = 406+106+12+12 EXACT",
        "42 RECONSTRUCTED",
        "30 CARRY HOLES",
        "[1,21,32,54,81,84,98,99]",
        "0.5 → 0.7",
        "improved_54 among them",
        "D42–D46",
        "17/17 legs GREEN\nFIRST-READ",
        "b4694e69 → 0e3fafa8"):
    leg(f"needle {needle[:32]!r}...", needle in t)
# (6) the fence block (needles byte-truthed post-D47: the fence line
#     reads "31 recorded as reconciled")
leg("fence present",
    "$0 model-API spend (no fires, no Modal, no local" in t
    and "31 recorded as reconciled" in t)
# (7) corpus claim present
leg("corpus 84 -> 85", "Corpus 84 → 85" in t)
# (8) the exact next steps carry sweep-11 legs
leg("sweep-11 next steps registered",
    "SWEEP-11" in t and "camel-gate" in t.lower())
# (9) marker discipline: no duplicate append (the gate token count)
leg("idempotence (gate token once)",
    t.count("# 2026-10-14, research cron run 103 (~05:4x-07:0x AEDT)"
            " — THE WATCH'S") == 1)

fails = [n for n, ok in legs if not ok]
print(f"{len(legs) - len(fails)}/{len(legs)} legs GREEN")
for n, ok in legs:
    print(("  PASS  " if ok else "  FAIL  ") + n)
sys.exit(1 if fails else 0)