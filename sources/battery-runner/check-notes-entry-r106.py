"""check-notes-entry-r106.py — RUN 106: the entry-check (the
committed-record needle form) over the NOTES entry just landed."""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
NOTES = os.path.normpath(os.path.join(HERE, "..", "..", "NOTES.md"))
CLAIMS = os.path.join(HERE, "CLAIMS.json")

legs = []


def leg(name, cond):
    legs.append((name, bool(cond)))


t = open(NOTES, encoding="utf-8").read()

# (1) exactly one run-106 heading
leg("one run-106 heading", t.count("research cron run 106") == 1)
# (2) the temporal line verbatim (the live-read form)
leg("temporal line verbatim",
    "elapsed since last entry: 1h 17m; gap-cause: run-adjacent (<2h)"
    in t)
# (3) the r105 heading sits BELOW exactly once (the prior entry intact)
leg("prior r105 entry intact below",
    t.count("research cron run 105 (~11:0x-12:2x AEDT)") == 1
    and t.find("research cron run 106")
    < t.find("research cron run 105 (~11:0x"))
# (4) the entry's headline chains (the committed-record needles;
# rev-2: the wrap-true forms — rev-1 needles guessed the wrap [the
# r100-D5 class on the check's own author, disclosed])
leg("entry chains", "PHI PAIR" in t.upper()
    and "TOKEN-HEAD DIRECT" in t.upper()
    and "18-LEG TWO-ARM FIT" in t.upper()
    and "SECOND INDEPENDENT" in t.upper()
    and "THIRTEENTH consecutive\nread" in t
    and "across FIVE sweeps" in t)
# (5) the phi pair numbers verbatim
leg("phi pair numbers verbatim",
    "read('Phi3') 0 vs read('phi_3') 6" in t)
# (6) the token-head legs verbatim
leg("tokenhead direct verbatim",
    "read('unusedllama') == read('unusedqwen') ==" in t
    and "1 / 1 / 1" in t)
# (7) the r105-falsifications named (rev-3: the byte-true wrap —
# the entry wraps after 'phi' not after 'falsified'; TWO rev-1/rev-2
# wrap-guesses on this leg alone [the r100-D5 class live, disclosed])
leg("both r105 falsifications named",
    "falsified AS the phi\nmechanism on its first family-transfer" in t
    and "revised\nAT ITS OWN NAMED LEG" in t)
# (8) the bets leg: 0.65 carried + new 0.7 two-face bet
leg("bets recorded", "CARRIED at 0.65" in t
    and "NEW BET [the two-face register, 0.7]" in t)
# (9) the fetch census leg: 32 recorded (the D54-reconciled form)
leg("fetch census 32 (reconciled)", "ONLY — 32 recorded" in t
    and "first-draft 33 named" in t)
# (10) the next-steps leg: sweep-13 registered
leg("sweep-13 registered", "THE WATCH's SWEEP-13" in t)
# (11) the claims corpus 87 + tail row + the D54 in-row disclosure
c = json.load(open(CLAIMS, encoding="utf-8"))
leg("corpus 87, tail row run-106",
    len(c) == 87
    and c[-1]["claim_id"]
    == "battery-P6-r106-sweep12-armfit-phi-tokenhead"
    and c[-1]["params"]["fetch_census"] == 32
    and "D54-reconciled" in c[-1]["provenance"])
# (12) the defect ledger D54-D56 named
leg("defect ledger D54-D56", "D54" in t and "D55" in t and "D56" in t
    and "falsy-or class" in t)
# (13) the partition verdict named in the entry
leg("partition verdict named",
    "partition_covers_all = true" in t
    and "unexplained_misses = []" in t)

fails = [n for n, ok in legs if not ok]
print(f"LEGS {len(legs)} | GREEN {len(legs) - len(fails)} | RED {len(fails)}")
for n in fails:
    print("  RED:", n)
print("VERDICT:", "ALL GREEN" if not fails else "FAILURES PRESENT")