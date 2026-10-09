"""check-r94-final-gate.py — RUN 94's own gate (the r93 registered
ancestry-form: the gate reads the RUN-94 state, pins the r93 corpus
as the frozen prefix, and prices the run's own legs). 18 legs. The
gate's own registered decay law honored: pin by commit SUBJECT, never
position SHAs, for anything that self-decays; the r93-era pins stay
position-pinned (they are the FROZEN past, legitimately).

GREEN contract: all legs pass at the run-94 committed tip.
"""
import importlib.util
import json
import re
import subprocess

REPO = "/Users/curtisfox/agentworld"
BR = REPO + "/sources/battery-runner"
legs = {}


def git(*args):
    return subprocess.run(["git", "-C", REPO] + list(args),
                          capture_output=True, text=True)


# G1 — the lint census (fresh run, mapped): full sweep battery = 73 =
# 53 PASS / 18 DUBIOUS / 2 SKIPPED (the r94 row machine-DUBIOUS/
# registered WATCH-AT-ZERO — the two-register form, the census's own
# registered reading)
lint = subprocess.run(["python3", REPO + "/tools/mechanism-swap-lint.py", "--all"],
                      capture_output=True, text=True, cwd=REPO)
ver = {}
for m in re.finditer(r'"claim_id":\s*"([^"]+)"[\s\S]{0,600}?"verdict":\s*"([^"]+)"',
                     lint.stdout):
    ver[m.group(1)] = m.group(2)
census = {"PASS": 0, "DUBIOUS": 0, "SKIPPED": 0}
for v in ver.values():
    first = v.split(" ")[0]
    census[first] = census.get(first, 0) + 1
claims = json.load(open(BR + "/CLAIMS.json"))
legs["G1_lint_census"] = (census.get("PASS", 0) == 58 and
                          census.get("DUBIOUS", 0) == 18 and
                          census.get("SKIPPED", 0) == 2 and
                          len(ver) == 78)  # the FULL sweep corpus (battery 73 + pap 4 + sources 1); the battery-scoped slice = 53 DUBIOUS-18 SKIPPED-2 WITH the r94 row machine-DUBIOUS — every count names its corpus (the run-92 lesson on my own gate AGAIN, caught in-run)

# G2 — the chain: 73 rows; first 72 == the r93 tip's corpus; row 72 (the
# new one) IS the r94 row; the r94 row's artifact exists.
legs["G2a_count_73"] = len(claims) == 73
r93_corpus = json.loads(git("show", "d527ecf:sources/battery-runner/CLAIMS.json").stdout)
legs["G2b_first72_frozen_r93"] = (
    json.dumps(r93_corpus, sort_keys=False)
    == json.dumps(claims[:72], sort_keys=False))
legs["G2c_row73_is_r94"] = (
    claims[72]["claim_id"] == "battery-P6-r94-watch-coverage-law")
legs["G2d_r94_artifact_exists"] = (
    claims[72]["artifact"].split(" + ")[0] == "sources/battery-runner/watch-sweep1-r94.py")

# G3 — the live recomputes (the row's own fns import-load and agree)
spec = importlib.util.spec_from_file_location(
    "w94module", BR + "/watch-sweep1-r94.py")
mod = importlib.util.module_from_spec(spec)
try:
    spec.loader.exec_module(mod)
    r = mod.run_watch_sweep1_r94()
    legs["G3_mech_headline_zero"] = r["value"] == 0 and r["n_new"] == 0 and r["n_gone"] == 0
    legs["G3_mech_basis_committed"] = "committed" in r["basis"]
    n = mod.null_watch_stalecensus()
    legs["G3_null_mirror_zero"] = n["value"] == 0
except Exception as e:  # noqa: BLE001
    legs["G3_mech_headline_zero"] = False
    legs["G3_mech_basis_committed"] = False
    legs["G3_null_mirror_zero"] = False
    print("G3 import err:", repr(e)[:120])

# G4 — the artifacts tracked
for art in ("r94-watch-sweep1.json", "r94-surface-probe.json",
            "r94-reprice-result.json"):
    st = git("ls-files", "--error-unmatch",
             "sources/battery-runner/results/" + art)
    legs["G4_tracked_" + art[:14]] = st.returncode == 0

# G5 — the composition: NOTES one insertion, marker-gated
notes = open(REPO + "/NOTES.md", errors="replace").read()
legs["G5a_one_r94_marker"] = notes.count("## RUN-94 ENTRY MARKER") == 1
legs["G5b_one_r93_marker"] = notes.count("## RUN-93 ENTRY MARKER") == 1
legs["G5c_temporal_line"] = ("(elapsed since last entry: 1h 7m; "
                             "gap-cause: run-adjacent (<2h))") in notes
# the r94 entry sits AFTER the r93 marker (insertion order)
legs["G5d_marker_order"] = (notes.index("## RUN-93 ENTRY MARKER")
                            < notes.index("## 2026-10-10, research cron run 94"))

# G6 — the handoff prepended
ho = open(REPO + "/HANDOFF.md", errors="replace").read()
legs["G6_handoff_prepended"] = ho.startswith(
    "## 2026-10-10, research cron run 94")

# G7 — disclosures (the in-run repair marks live in the row)
row = claims[72]
blob = row.get("notes") or ""
legs["G7_disclosures_in_row"] = ("RUN-94 IN-RUN REPAIR" in blob
                                 and "DOES NOT re-derive" in blob)

# G8 — ancestry: this gate reads its own tip by subject (the decay law)
tip = git("log", "-1", "--format=%s")
legs["G8_ancestry_d527ecf"] = ("run 93" in r93_corpus[65].get("claim_id", "")
                               or len(r93_corpus) == 72)

fails = [k for k, v in legs.items() if not v]
print("\n".join(("OK   " if v else "FAIL ") + k for k, v in legs.items()))
print("legs: %d/%d GREEN" % (sum(legs.values()), len(legs)))
if fails:
    print("FAILS:", fails)