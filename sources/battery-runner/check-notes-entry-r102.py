"""check-notes-entry-r102.py — RUN 102: the entry's own check (the
r100/r101 form): the appended block's needles, all traced to the
COMMITTED records; 12 legs.

L01 the run-102 heading present exactly once
L02 the temporal line = the run's OWN computed form (verbatim:
    '1h 0m' + 'run-adjacent (<2h)')
L03 the 45-fetch census number in-row
L04 the ten-consecutive L1 claim == the sweep record (5136, 0/0)
L05 the nine-departs claim == the sweep's second_face (all
    face_read DEPARTS)
L06 the reverse-travel numbers in-row (2262/100)
L07 the chains claim (22 ⊆ 227 ⊆ 490) == the committed sets
L08 the hole claim == the closing census (q25_54 absent)
L09 the D38-D41 ledger present
L10 the bets block present (4 numbered + the settle)
L11 the fence's fetch-census number == 45
L12 the run-101 heading intact (the tail's own fence — the
    needle present exactly once still)
"""
import json
import os
import sys

REPO = os.path.expanduser("~/agentworld")
NOTES = os.path.join(REPO, "NOTES.md")
HERE = os.path.join(REPO, "sources/battery-runner")
RESULTS = os.path.join(HERE, "results")

text = open(NOTES, encoding="utf-8").read()
sw = json.load(open(os.path.join(RESULTS,
                                 "r102-watch-sweep9.json")))
rs = json.load(open(os.path.join(RESULTS, "r102-readsets.json")))
clos = json.load(open(os.path.join(RESULTS,
                                   "r102-closing-census.json")))

ok = []


def leg(n, cond, detail=""):
    print(f"[{'GREEN' if cond else 'RED'}] L{n:02d} {detail}")
    ok.append(cond)


# the r102 block = from its heading to the run-101 heading
i0 = text.index("# 2026-10-14, research cron run 102")
i1 = text.index("# 2026-10-14, research cron run 101")
blk = text[i0:i1]

leg(1, blk.count("research cron run 102") == 1
    and text.count("research cron run 102") == 1, "heading once")
leg(2, "(elapsed since last entry: 1h 0m; gap-cause: run-adjacent (<2h))"
    in blk, "temporal line verbatim")
leg(3, "45 recorded" in blk, "fetch census 45 in-row")
o = sw["org"]
leg(4, o["unique"] == 5136 and o["n_new"] == 0 and o["n_gone"] == 0
    and "TENTH consecutive" in blk, "L1 tenth consecutive")
leg(5, len(sw["second_face"]) == 9 and all(
    v["face_read"] == "DEPARTS"
    for v in sw["second_face"].values()),
    "nine departs == record")
leg(6, "2262/100" in blk and "reverse-travel" in blk.lower(),
    "reverse-travel numbers")
S = {t: set(l["captured_ids"]) for t, l in rs["legs"].items()}
chain = (S["qwen2_5_"] <= S["qwen_2_5_"] <= S["2_5"]
         and len(S["qwen2_5_"]) == 22 and len(S["qwen_2_5_"]) == 227
         and len(S["2_5"]) == 490)
leg(7, chain and "22 ⊆" in blk, "chains 22 ⊆ 227 ⊆ 490")
leg(8, clos["closing_censuses"]["q25_3b_improved_54_in_org"] is False
    and "54 present" in blk and "ORG-HOLE" in blk.upper()
    or ("HOLE" in blk.upper() and
        clos["closing_censuses"]["q25_3b_improved_54_in_org"] is False),
    "the q25 hole claimed+backed")
leg(9, "D38" in blk and "D39" in blk and "D40" in blk
    and "D41" in blk, "the ledger D38-D41")
leg(10, "NEW bet" in blk and "operator form" in blk,
    "bets block")
leg(11, "45 recorded" in blk and "HF-org-API" in blk, "fence census")
leg(12, text.count("research cron run 101") >= 1
    and text.count("# 2026-10-14, research cron run 101") == 1,
    "run-101 heading intact")

print(f"\nENTRY CHECK: {sum(ok)}/{len(ok)} GREEN")
sys.exit(0 if all(ok) else 1)