"""check-r109-final-gate.py — RUN 109: the final gate (the
self-bootstrap form): compiles every r109 + lineage instrument,
re-reads the entry-check + run-check + pre-fire verdicts, byte-
verifies the NOTES anchor state + the HANDOFF's D66-repaired
heading structure + the D66/D67 leg presence, carries the
cross-surface census leg (the hivemind cell's own gate leg), and
prices the defect ledger."""
import json
import os
import py_compile
import re
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(HERE, "results")
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))

legs = []


def leg(name, cond):
    legs.append((name, bool(cond)))


INSTRUMENTS = [
    "watch-sweep14-r109.py", "check-sweep14-preregunits-r109.py",
    "probe-r109-naming-era-preflight.py", "probe-r109-upstream-live.py",
    "probe-r109-live-norm.py", "probe-r109-arm-arithmetic.py",
    "probe-r109-arm-diff.py", "probe-armfit-r109.py",
    "producer-r109.py", "search-law-r100.py",
    "residue-grammar-r97.py", "probe-red-diag-r109.py",
    "run-cell-r109.py", "append-claims-r109.py",
    "append-notes-r109.py", "fix-entry-r109.py",
    "check-r109-notes-entry.py", "check-r109-run.py",
    "probe-entrydiag-r109.py", "probe-entrydiag2-r109.py",
    "probe-entrydiag3-r109.py", "probe-entrydiag4-r109.py",
    "handoff-block-r109.md", "entry-block-r109.md",
    "prepend-handoff-r109.py", "fix-handoff-r109.py",
    "verify-handoff-tail-r109.py",
]
ok = True
for f in INSTRUMENTS:
    p = os.path.join(HERE, f)
    if not os.path.exists(p):
        ok = False
        continue
    if f.endswith(".py"):
        try:
            py_compile.compile(p, doraise=True)
        except Exception:
            ok = False
leg(f"all {len(INSTRUMENTS)} instruments present + compile", ok)

rc = subprocess.run(["python3", os.path.join(HERE, "check-r109-run.py")],
                    capture_output=True, text=True)
leg("run-check 27/27", "LEGS 27 | GREEN 27 | RED 0" in rc.stdout)
ec = subprocess.run(["python3", os.path.join(HERE,
                                             "check-r109-notes-entry.py")],
                    capture_output=True, text=True)
leg("entry-check 32/32", "LEGS 32 | GREEN 32 | RED 0" in ec.stdout)
pg = subprocess.run(
    ["python3", os.path.join(HERE,
                             "check-sweep14-preregunits-r109.py")],
    capture_output=True, text=True)
leg("pre-fire gate byte-equal form",
    "GREEN (byte-equal census + naming-era forms)" in pg.stdout)

# the records + the claims tail byte-state
sw = json.load(open(os.path.join(R, "r109-watch-sweep14.json")))
af = json.load(open(os.path.join(R, "r109-armfit.json")))
pr = json.load(open(os.path.join(R, "r109-producers.json")))
ul = json.load(open(os.path.join(R, "r109-upstream-live.json")))
hc = json.load(open(os.path.join(R, "r109-hygiene-cell.json")))
c = json.load(open(os.path.join(HERE, "CLAIMS.json"), encoding="utf-8"))
leg("6 r109 records + claims parse", True)
leg("claims 90 + census 35 + tail is the r109 row",
    len(c) == 90
    and c[-1]["params"]["fetch_census"] == 35
    and c[-1]["claim_id"]
    == "battery-P6-r109-sweep14-tokenhead-certificate-naming-live"
    and sw["fetch_census"]["total"] == 33
    and ul["fetch_census"]["upstream_live"] == 2)
leg("tokenhead certificate band closed (sweep + producer + armfit)",
    sw["tokenhead_band_closed"] is True
    and pr["tokenhead_band"]["all_equal_both_chains"] is True
    and af["certificate_chain"]["tokenhead_band_closed"] is True)
leg("arm A partition unchanged (11/21, zero unexplained)",
    af["arms"]["A"]["exact_count"] == 11
    and af["arm_A_partition"]["partition_covers_all"] is True
    and af["arm_A_partition"]["unexplained_misses"] == [])
leg("naming-era live NO-CHANGE + the upstream watch born",
    ul["naming_era_live_verdict"].startswith("NO-CHANGE")
    and pr["naming_era_leg"]["live_fetches"] == 2
    and "UPSTREAM WATCH" in pr["D62_disclosure"]["repair"])
leg("hole rider fourth derivation",
    pr["hole_rider"]["reproduced"] is True
    and pr["hole_rider"]["derivation_n"] == 4)
leg("org 5136 0/0 (15th)", sw["org"]["unique"] == 5136
    and sw["org"]["n_new"] == 0 and sw["org"]["n_gone"] == 0)

# the D66/D67 state (the entry + the handoff's own repair legs)
notes = open(os.path.join(ROOT, "NOTES.md"), encoding="utf-8").read()
leg("NOTES D66 amendment present once",
    notes.count("**D66 [added pre-commit, in-place]") == 1)
leg("NOTES no leaked sentinel",
    "\n%%RUN109-END%%\n" not in notes)
handoff = open(os.path.join(ROOT, "HANDOFF.md"),
               encoding="utf-8").read()
leg("HANDOFF r109 block on top (heading-structured)",
    handoff.split("\n")[0].startswith(
        "# 2026-10-14, research cron run 109"))
leg("HANDOFF r108 heading intact below",
    len(re.findall(r"(?m)^# 2026-10-14, research cron run 108",
                   handoff)) == 1)
leg("HANDOFF D66 + the registered appender form named",
    "D66 THE SUBSTRING-ANCHOR" in handoff
    and "anchor at the live heading's LAST line" in handoff
    or "anchor the insertion at the" in handoff)

# the cross-surface census leg (the hivemind cell's own gate leg):
# the run's every fact-surface readable HERE (the concealment
# falsifier's structural face)
leg("cross-surface census: the cell's 58m value readable in the "
    "records + the claims (not only the entry)",
    "58m" in json.dumps(hc)
    and "58m" in json.dumps(c[-1])
    and "%%CELL-CONCEALED%%" in notes)

fails = [n for n, ok in legs if not ok]
print(f"LEGS {len(legs)} | GREEN {len(legs) - len(fails)} | "
      f"RED {len(fails)}")
for n in fails:
    print("  RED:", n)
print("VERDICT:", "ALL GREEN" if not fails else "FAILURES PRESENT")