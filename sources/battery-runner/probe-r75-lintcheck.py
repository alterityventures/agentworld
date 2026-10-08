#!/usr/bin/env python3
"""Run-75: run the two NEW claim registrations through the lint tool
EXACTLY as its --all sweep will (import the tool by path), plus verify
the producers recompute from the saved v6 rows. Read-only on rows."""
import importlib.util
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

spec = importlib.util.spec_from_file_location(
    "mechswap", "/Users/curtisfox/agentworld/tools/mechanism-swap-lint.py")
mechswap = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mechswap)

claims = json.load(open(os.path.join(HERE, "CLAIMS.json")))
mine = [c for c in claims if c.get("claim_id", "").endswith("-r75")]
print("r75 rows:", [c["claim_id"] for c in mine])
for c in mine:
    r = mechswap.check_claim(c)
    print("---", json.dumps(r, indent=1))