#!/usr/bin/env python3
"""lint-r109.py — the lint over every r109 instrument: py_compile on
each .py + a parse of every .json + the block files' sentinel/anchor
shape checks (the pre-registration form: the row's contract verified
BEFORE the commit, the r100 class applied at the lint rung)."""
import json
import os
import py_compile

HERE = "/Users/curtisfox/agentworld/sources/battery-runner"
R = os.path.join(HERE, "results")

r109_py = [
    "watch-sweep14-r109.py", "check-sweep14-preregunits-r109.py",
    "probe-r109-naming-era-preflight.py", "probe-r109-upstream-live.py",
    "probe-r109-live-norm.py", "probe-r109-arm-arithmetic.py",
    "probe-r109-arm-diff.py", "probe-armfit-r109.py",
    "producer-r109.py", "probe-red-diag-r109.py", "run-cell-r109.py",
    "append-claims-r109.py", "append-notes-r109.py",
    "fix-entry-r109.py", "check-r109-notes-entry.py",
    "check-r109-run.py", "check-r109-final-gate.py",
    "probe-entrydiag-r109.py", "probe-entrydiag2-r109.py",
    "probe-entrydiag3-r109.py", "probe-entrydiag4-r109.py",
    "prepend-handoff-r109.py", "fix-handoff-r109.py",
    "verify-handoff-tail-r109.py", "lint-r109.py",
]
fails = []
for f in r109_py:
    p = os.path.join(HERE, f)
    try:
        py_compile.compile(p, doraise=True)
    except Exception as e:
        fails.append((f, repr(e)[:120]))

r109_json = [
    "r109-watch-sweep14.json", "r109-headline.json",
    "r109-upstream-live.json", "r109-armfit.json",
    "r109-producers.json", "r109-hygiene-cell.json",
]
j_bad = []
for f in r109_json:
    try:
        json.load(open(os.path.join(R, f)))
    except Exception as e:
        j_bad.append((f, repr(e)[:120]))

blocks_ok = True
for f, sentinel in (("entry-block-r109.md", "%%RUN109-END%%"),
                    ("handoff-block-r109.md", None)):
    p = os.path.join(HERE, f)
    body = open(p, encoding="utf-8").read()
    if sentinel:
        if sentinel not in body or sentinel.count(sentinel) != 1:
            blocks_ok = False
    if f == "handoff-block-r109.md":
        # the D66 rule: the handoff carries NO SENTINEL (a sentinel
        # would be a leaked strip-target) — but the cell's
        # %%CELL-CONCEALED%% placeholders ride legitimately (the
        # concealment measurement's own form); test the SENTINEL
        # token, not the %% family (the D67 class on the lint's own
        # author: the first draft banned every %%)
        if "%%RUN109-END%%" in body or "%%RUN" in body:
            blocks_ok = False

# the claims row's contract (the declared-contract class): every
# registered key present + the census consistent
c = json.load(open(os.path.join(HERE, "CLAIMS.json")))
row = c[-1]
contract_ok = (len(c) == 90
               and row["claim_id"]
               == "battery-P6-r109-sweep14-tokenhead-certificate-naming-live"
               and row["params"]["fetch_census"] == 35
               and row["swap_spec"] == "declared swap_fn"
               and row["expected_verdict"].startswith("PASS"))

print(f"PY: {len(r109_py) - len(fails)}/{len(r109_py)} compile")
for f, e in fails:
    print("  PY FAIL:", f, e)
print(f"JSON: {len(r109_json) - len(j_bad)}/{len(r109_json)} parse")
for f, e in j_bad:
    print("  JSON FAIL:", f, e)
print("BLOCKS:", "OK" if blocks_ok else "FAIL")
print("CLAIMS CONTRACT:", "OK" if contract_ok else "FAIL")
verdict = (not fails and not j_bad and blocks_ok and contract_ok)
print("LINT VERDICT:", "ALL GREEN" if verdict else "FAILURES PRESENT")