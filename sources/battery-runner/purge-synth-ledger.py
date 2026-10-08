#!/usr/bin/env python3
"""purge-synth-ledger.py — RUN-69: remove the synthetic test key the OLD
verify_step2 ledger leg leaked into the live adapter ledger; keep the
real exec2-faithful entry. Prints before/after."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from battery_runner.adapter_ledger import ledger_path, load_adapter_ledger

path = ledger_path()
data = load_adapter_ledger()
print("BEFORE:", list(data))
purged = [k for k in data if "synth" in k.lower() or "test-key" in k.lower()]
for k in purged:
    data.pop(k)
if purged:
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(json.dumps(data, indent=2, ensure_ascii=False))
print("PURGED:", purged)
print("AFTER:", list(load_adapter_ledger()))