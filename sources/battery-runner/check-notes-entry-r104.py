"""check-notes-entry-r104.py — the run-104 entry check (the r103 form):
needle legs over the LIVE NOTES.md + the claims corpus legs + the
append-chain integrity."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
NOTES = os.path.normpath(os.path.join(HERE, "..", "..", "NOTES.md"))
CLAIMS = os.path.join(HERE, "CLAIMS.json")

legs = []


def leg(name, cond):
    legs.append((name, bool(cond)))


t = open(NOTES, encoding="utf-8").read()

# (1) exactly one run-104 heading
leg("one run-104 heading", t.count("research cron run 104") == 1)
# (2) the temporal line verbatim (the live-read form)
leg("temporal line verbatim",
    "elapsed since last entry: 58m; gap-cause: run-adjacent (<2h)" in t)
# (3) the r103 heading sits BELOW exactly once (the prior entry intact)
leg("prior r103 entry intact below",
    t.count("research cron run 103 (~05:4x-07:0x AEDT)") == 1
    and t.find("research cron run 104")
    < t.find("research cron run 103 (~05:4x"))
# (4) the entry's headline chains (the committed-record needles)
leg("entry chains", "TOKEN-HEAD" in t and "94 recur in >=3 rows" in t
    and "17/17 org-state matches" in t
    and "TWELFTH consecutive" in t and "FOUR sweeps" in t)
# (5) the camel-llama pair's numbers verbatim
leg("llama pair numbers verbatim",
    "read('Llama3') 2261 vs read('llama_3') 2262" in t)
# (6) the unused ids named
leg("unused ids named",
    "unused_llama_3_3_70b_heuristic_77_2_epoch" in t
    and "unused_qwen_3_14b_heuristic_77_2_epoch" in t)
# (7) the bets leg: 0.6 -> 0.7 + the new 0.6 bet
leg("bets recorded", "0.6 → 0.7" in t
    and "NEW BET [the unused-prefix token-head law, 0.6]" in t)
# (8) the fetch census leg: 53 recorded (the D53-reconciled form)
leg("fetch census 53 (reconciled)", "ONLY — 53 recorded" in t)
# (9) the next-steps leg: sweep-12 registered
leg("sweep-12 registered", "THE WATCH's SWEEP-12" in t)
# (10) the claims corpus 86 + tail row
c = json.load(open(CLAIMS, encoding="utf-8"))
leg("corpus 86, tail row run-104",
    len(c) == 86
    and c[-1]["claim_id"]
    == "battery-P6-r104-sweep11-camel-llama-hole-consensus")
# (11) the typo repair landed (the disclosed D-repair)
leg("typo repaired (WRON -> WRONG)",
    "the WRONG arm" in t and "the WRON arm" not in t)
# (12) the honesty-rail pre-run disclosure present
leg("honesty-rail disclosure present",
    "claims-row-r103.json" in t and "0a0363ef" in t
    and "side-channel non-event" in t)

fails = [n for n, ok in legs if not ok]
print(f"{len(legs) - len(fails)}/{len(legs)} legs GREEN")
for n, ok in legs:
    print(("  PASS  " if ok else "  FAIL  ") + n)
sys.exit(1 if fails else 0)