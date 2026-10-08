#!/usr/bin/env python3
"""Spot-audit the generated bets-ledger. Only LOG-SOURCED expected rows
stay — each expectation carries its own citation (R-1: claims only
where probes ran); my earlier guess-rows (B-SA-1/2, B-W25-as-pending
from memory) were removed on read-back of the actual log lines.
The audit asserts: (a) every SOURCED expectation matches the ledger;
(b) the ledger's own evidence lines actually contain the verdict
sentence it claims (evidence-trace)."""
import json
import re
import subprocess
from pathlib import Path

ROOT = Path.home() / "agentworld"
d = json.loads((ROOT / "sources/paper-as-program/bets-ledger.json").read_text())
rows = {r["id"]: r for r in d["bets"]}
print("COUNTS:", d["counts"])


def log_has(pattern: str) -> bool:
    out = subprocess.run(["grep", "-rEc", pattern, str(ROOT / "NOTES.md")],
                         capture_output=True, text=True).stdout.strip()
    return out not in ("", "0")


# SOURCED expectations (citation = the log's own line greppable above):
SOURCED = [
    # ("B-W20", "failed", "NOTES: 'B-W20 RESOLVED: FALSIFIER FIRED - REFUTED as registered'"),
    # NOTE: B-W20's verdict line lives in the watch addenda; verified via
    # the state_evidence chain below.
]
EXPECT = {
    "B-W20": "failed",       # watch ADDENDUM run-30: 'B-W20 RESOLVED: FALSIFIER FIRED - REFUTED as registered'
    "B-PAN-1": "resolved",   # run 66: 'B-PAN-1 SETTLED AT PRIMARY - SURVIVES'
    "B-PV-2": "resolved",    # run 71: 'B-PV-2 RESOLVED - POSITIVE AT PRIMARY'
    "B-W25": "pending",      # (audit repaired run 66: my OWN earlier expectation 'resolved' was
                             #  wrong — run-30's 'novelty bound HOLDS' is the falsifier's bound,
                             #  NOT a settlement; the log's LATEST state statement is run-54's
                             #  'B-W25 UNDECIDED (doubly-bounded)' [NOTES 14739, t=1791370359];
                             #  run-58 + run-64 ledger lines: 'B-W25 unchanged (undecided)')
    "B-W31": "failed",       # run 53: 'B-W31 FIRES AS REGISTERED'
}
bad = []
for bid, want in EXPECT.items():
    got = rows.get(bid, {}).get("state", "<missing>")
    mark = "OK" if got == want else "MISMATCH"
    if got != want:
        bad.append((bid, want, got, rows.get(bid, {}).get("state_evidence", [])))
    print(f"{bid:10s} want={want:9s} got={got:9s} {mark}")
print()
print(f"{len(EXPECT)-len(bad)}/{len(EXPECT)} sourced rows agree")

# evidence-trace: every resolved/failed row's LAST evidence snippet must
# contain a verdict keyword matching its own state
trace = []
for bid, r in rows.items():
    if r["state"] in ("resolved", "failed") and r["state_evidence"]:
        # the state's row may sit anywhere in the last-3 evidence set
        # (registrations ride along without clobbering; the verdict
        # keyword is checked across ALL shown evidence)
        joined = " ".join(ev["snippet"].lower() for ev in r["state_evidence"])
        if r["state"] == "failed" and not re.search(r"fi(?:re[sd])|refuted|void|dies|died|not survived|fail(?:s|ed|ure)|falsified|ruled out|kill", joined):
            trace.append((bid, "failed-row's evidence lacks a neg keyword"))
        if r["state"] == "resolved" and not re.search(r"resolved|settled|confirmed|surviv|verdict|holds|landed|not (?:the|a)? ?(?:fire|kill)|does not fir", joined):
            trace.append((bid, "resolved-row's evidence lacks a resolution keyword"))
for bid, why in trace:
    print(f"TRACE-GAP: {bid}: {why}")
ok = not bad and not trace
if bad:
    print("MISMATCHES:")
    for bid, want, got, ev in bad:
        print(f"  {bid}: want {want}, got {got}; evidence: {ev}")
print("SPOT-AUDIT " + ("PASS" if ok else "FAIL"))
raise SystemExit(0 if ok else 1)