"""check-notes-entry-r107.py — RUN 107: the entry-check (the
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

# (1) exactly one run-107 heading
leg("one run-107 heading", t.count("research cron run 107") == 1)
# (2) the temporal line verbatim (the live-read form)
leg("temporal line verbatim",
    "elapsed since last entry: 25m; gap-cause: run-adjacent (<2h)"
    in t)
# (3) the r106 heading sits BELOW exactly once (the prior entry intact
# at the LIVE run-106 needle the appender anchored on)
leg("prior r106 entry intact below",
    t.count("research cron run 106 (~12:2x-13:3x AEDT) — THE WATCH'S")
    == 1
    and t.find("research cron run 107")
    < t.find("research cron run 106 (~12:2x"))
# (4) the entry's headline chains (the committed-record needles;
# rev-2: the heading's 'vs r106' wrap is the byte-true form — the
# rev-1 needle guessed the wrap [the r100-D5 class on the check's own
# author, disclosed])
leg("entry chains", "SWEEP-13" in t.upper()
    and "GLUE CENSUS" in t.upper()
    and "SET-EXACT 3/3" in t.upper()
    and "vs r106 (a certificate now) + the 21-LEG ARMFIT" in t
    and "FOURTEENTH consecutive" in t
    and "across SIX sweeps" in t)
# (5) the census numbers verbatim
leg("census + new legs verbatim",
    "115 distinct glue units" in t
    and "read('qwen06') == read('qwen4b') == read('qwen14b') == 1"
    in t)
# (6) the llama-glue absence named verbatim
leg("llama-glue absence named",
    "NO 'llama3' glue unit anywhere" in t
    and "naming GRAMMAR, not in exclusion direction" in t)
# (7) the certificate form named (the NO-FIRE + census-as-certificate)
leg("certificate form named",
    "NO-FIRE, the register stays 3/3, the census = the" in t
    and "certificate" in t)
# (8) the bets leg: the two carried + the two new
leg("bets recorded", "CARRIED at 0.7" in t
    and "NEW BET [the census-certificate form, 0.65]" in t
    and "NEW BET [the llama-glue absence, 0.6]" in t)
# (9) the fetch census leg: 33 recorded (the record-read form; rev-2:
# the byte-true wording after the D58-repair producer's fence touch)
leg("fetch census 33", "ONLY — 33 recorded" in t
    and "the census read FROM the record" in t)
# (10) the next-steps leg: sweep-14 registered at the certificate form
leg("sweep-14 registered", "THE WATCH's SWEEP-14" in t)
# (11) the claims corpus 88 + tail row + the census-from-record form
c = json.load(open(CLAIMS, encoding="utf-8"))
leg("corpus 88, tail row run-107",
    len(c) == 88
    and c[-1]["claim_id"]
    == "battery-P6-r107-sweep13-gluecensus-fourthinstance"
    and c[-1]["params"]["fetch_census"] == 33)
# (12) the defect ledger D57/D57b/D58 named
leg("defect ledger named", "D57" in t and "D57b" in t
    and "D58" in t and "trailing-comma" in t)
# (13) the armfit + drift legs named
leg("armfit + drift legs named",
    "arm A (the r100 law) 11/21 SET-EXACT" in t
    and "partition_covers_all = true" in t
    and "full-capture set-equality" in t)

fails = [n for n, ok in legs if not ok]
print(f"LEGS {len(legs)} | GREEN {len(legs) - len(fails)} | RED {len(fails)}")
for n in fails:
    print("  RED:", n)
print("VERDICT:", "ALL GREEN" if not fails else "FAILURES PRESENT")