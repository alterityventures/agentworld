#!/usr/bin/env python3
"""R88 STAGE 3 - full committed state_evidence chains for named rows
(straight from the committed bets-ledger.json; read-only diagnostic)."""
import json
import sys
from pathlib import Path

ROOT = Path.home() / "agentworld"
d = json.loads((ROOT / "sources/paper-as-program/bets-ledger.json").read_text())
rows = {r["id"]: r for r in d["bets"]}

NAMES = sys.argv[1:] or [
    "B-SA-1", "B-SA-4", "B-W12", "B-W14", "B-W21", "B-W23", "B-W6",
    "B-LG-1", "B-TH-1", "B-UAV-2", "B-PA-1", "B-W11", "B-W3a", "B-GT-1",
    "B-W22", "B-IZ-3", "B-W31", "B-SY-2", "B-PAN-2", "B-IA-2", "B-SA-3",
]
for bid in NAMES:
    r = rows.get(bid)
    if not r:
        print("=== %s: NOT IN LEDGER" % bid)
        continue
    print("===== %s [%s] def_file=%s" % (bid, r["state"], r["definition_file"]))
    print("  claim: %s" % (r.get("claim_line") or "(none)")[:240])
    print("  falsif: %s" % (r.get("falsifier_line") or "(none)")[:200])
    for ev in (r.get("state_evidence") or []):
        print("  - %s | %s:%s" % (ev["kind"], ev["file"], ev["line"]))
        print("      %s" % (ev["snippet"][:300].replace("\n", " ")))
    for n in (r.get("notes") or []):
        print("  note: %s" % n)
    print()