"""lint-r110.py — the lint over every r110 instrument: py_compile on
each .py + a parse of every .json + the block files' sentinel shape
+ the claims row's declared contract (the r100 class applied at the
lint rung)."""
import json
import os
import py_compile

HERE = "/Users/curtisfox/agentworld/sources/battery-runner"
R = os.path.join(HERE, "results")

r110_py = [
    "watch-sweep15-r110.py", "check-r110-run.py",
    "check-r110-notes-entry.py", "append-claims-r110.py",
    "append-notes-r110.py", "prepend-handoff-r110.py",
    "lint-r110.py", "read-claims-tail-r110.py",
]
fails = []
for f in r110_py:
    p = os.path.join(HERE, f)
    try:
        py_compile.compile(p, doraise=True)
    except Exception as e:
        fails.append((f, repr(e)[:120]))

hp_py = [
    "../harness-probe/extract-uav-r110.py",
    "../harness-probe/sweep-2026-10/read-abs-34033-r110.py",
    "../harness-probe/sweep-2026-10/read-abs-09521-r110.py",
    "../harness-probe/sweep-2026-10/read-abs-pair-r110.py",
    "../harness-probe/sweep-2026-10/read-abs-interface-r110.py",
]
for f in hp_py:
    p = os.path.normpath(os.path.join(HERE, f))
    try:
        py_compile.compile(p, doraise=True)
    except Exception as e:
        fails.append((f, repr(e)[:120]))

r110_json = [
    "r110-watch-sweep15.json", "r110-headline.json",
    "r110-l1-org.json", "r110-upstream-live.json",
    "r110-certificates-captures.json",
]
j_bad = []
for f in r110_json:
    try:
        json.load(open(os.path.join(R, f)))
    except Exception as e:
        j_bad.append((f, repr(e)[:120]))

blocks_ok = True
eb = open(os.path.join(HERE, "entry-block-r110.md"),
          encoding="utf-8").read()
if eb.count("%%RUN110-END%%") != 1:
    blocks_ok = False
hb = open(os.path.join(HERE, "handoff-block-r110.md"),
          encoding="utf-8").read()
if "%%RUN" in hb or "%%RUN110-END%%" in hb:
    blocks_ok = False

c = json.load(open(os.path.join(HERE, "CLAIMS.json")))
row = c[-1]
contract_ok = (len(c) == 91
               and row["claim_id"]
               == "battery-P6-r110-sweep15-uav-reread-interface-census"
               and row["params"]["fetch_census"] == 36
               and row["swap_spec"] == "declared swap_fn"
               and row["expected_verdict"].startswith("PASS"))

print(f"PY: {len(r110_py) + len(hp_py) - len(fails)}"
      f"/{len(r110_py) + len(hp_py)} compile")
for f, e in fails:
    print("  PY FAIL:", f, e)
print(f"JSON: {len(r110_json) - len(j_bad)}/{len(r110_json)} parse")
for f, e in j_bad:
    print("  JSON FAIL:", f, e)
print("BLOCKS:", "OK" if blocks_ok else "FAIL")
print("CLAIMS CONTRACT:", "OK" if contract_ok else "FAIL")
verdict = (not fails and not j_bad and blocks_ok and contract_ok)
print("LINT VERDICT:", "ALL GREEN" if verdict else "FAILURES PRESENT")