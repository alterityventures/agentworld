#!/usr/bin/env python3
"""Run #7 readback: logged cost-of-closure curves (loop-vs-chain totals)."""
import json

d = json.load(open("/Users/curtisfox/agentworld/sources/"
                   "tic-ledger-loop-eps-results.json"))
for sec in d["sections"]["cost_of_closure"]:
    print(sec["rates"], "chain_total", round(sec["chain_total"], 5))
    for s in sec["scans"]:
        print("   g/g*=%6.3f total %10.5f ratio %8.4f"
              % (s["rel_g"], s["total"], s["ratio"]))
    if "critical_exponent" in sec:
        print("   critical_exponent:", round(sec["critical_exponent"], 4))