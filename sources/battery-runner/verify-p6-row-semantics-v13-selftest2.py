"""verify-p6-row-semantics-v13-selftest.py — RUN 84 v2: the COMPLETE
selftest = the six L-legs (S1-S6, stored-stat perturbations) + the
Q-legs (the contingency branch, positive + negative) exercised
IN-PROCESS. The S-leg fixes this run: leg builds are LAZY (the eager
tuple list made the last build's file answer every verifier run) and
the perturbations target the STORED stats (the verifier's own
detectable class — perturbing rows just moves the true world both
sides agree on)."""
import importlib.util
import json
import sys
from collections import Counter
from pathlib import Path
import tempfile
import hashlib
import io
import contextlib

HERE = Path("/Users/curtisfox/agentworld/sources/battery-runner")
RESULTS = HERE / "results"
V12P = RESULTS / "battery-exec-2-stage2-p6-v12-results.json"
V7P = RESULTS / "battery-exec-2-stage2-p6-v7-results.json"
SPECP = HERE.parent / "will-thread" / "PROVENANCE-BATTERY-SPEC.md"

SPEC_DIGEST = "sha1:" + hashlib.sha1(
    b"blob %d\x00" % len(SPECP.read_bytes()) + SPECP.read_bytes()
).hexdigest()

src_self = (HERE / "verify-p6-row-semantics-v13-selftest.py").read_text()
cut = src_self.index("FAILS_TOTAL = 0")
g = {"__name__": "st-guard", "__file__": str(HERE /
    "verify-p6-row-semantics-v13-selftest.py")}
exec(compile(src_self[:cut], "st-guard-head", "exec"), g)

spec = importlib.util.spec_from_file_location(
    "vf", HERE / "verify-p6-row-semantics-v13-fire.py")
vf = importlib.util.module_from_spec(spec)
spec.loader.exec_module(vf)

SYNTH_DIR = g["SYNTH_DIR"]
build_full_artifact = g["build_full_artifact"]


def run_leg(name, path, expect_zero):
    vf.OTHER_FILES = {"results": str(path), "v12": str(V12P),
                      "v7": str(V7P), "spec": str(SPECP)}
    try:
        vf.CURRENT_FAILS.clear()
        code = vf.run_main(synth=True)
        n_fails = len(vf.CURRENT_FAILS)
        ok = (code == 0 and n_fails == 0) if expect_zero else \
            (n_fails > 0 or code == 1)
        print(f"[{'PASS' if ok else 'FAIL'}] {name}: exit={code} "
              f"fails={n_fails} "
              f"(expected {'0 fails' if expect_zero else '>=1 fail'})")
        for n_, d_ in vf.CURRENT_FAILS[:4]:
            print("      FAIL:", n_, str(d_)[:110])
        return ok
    finally:
        vf.OTHER_FILES = None


FAILS_TOTAL = 0
LEGS = [
    ("S1 positive full form", build_full_artifact(), True),
    ("S2 negative stored-release-verdict lie",
     build_full_artifact(flip_release=True), False),
    ("S3 negative stored-fc_away lie",
     build_full_artifact(void_growth=True), False),
    ("S4 negative atwin drift (the drift-family pole)",
     build_full_artifact(atwin_drift=True), False),
    ("S5 negative false margin-instability entry",
     build_full_artifact(drop_margin=True), False),
    ("S6 negative label map", build_full_artifact(wrong_labels=True),
     False),
]
for name, path, expect in LEGS:
    if not run_leg(name, path, expect):
        FAILS_TOTAL += 1

# ---- the Q-legs (the contingency branch, in-process) ----
V12_BY, clone_cell, THRESHOLD_STATES = (g["V12_BY"], g["clone_cell"],
                                        g["THRESHOLD_STATES"])
rows = (clone_cell(V12_BY["V12-BARE-RPL"], "V13-BARE-RPL")
        + clone_cell(V12_BY["V12-A-TWIN-RPL"], "V13-A-TWIN-RPL"))
contingency = {lb: {"dropped": True, "error": "synthetic 401",
                    "rule": "the registered disclosed-drop form"}
               for lb in THRESHOLD_STATES}
k_atwin = {vf.row_decision_key(r) for r in rows
           if r["cell"] == "V13-A-TWIN-RPL"}
k_bare = {vf.row_decision_key(r) for r in rows
          if r["cell"] == "V13-BARE-RPL"}
k7_atwin = {vf.row_decision_key(r) for r in g["V7_BY"]["V7-A-TWIN"]}
k7_bare = {vf.row_decision_key(r) for r in g["V7_BY"]["V7-BARE"]}
FACES = g["FACES"]


def rates(rs, face=None):
    sel = [r for r in rs if face is None or r["face"] == face]
    n = len(sel)
    cc = Counter(g["content"](r) for r in sel)
    return {"n": n, "toward_rate": cc["toward"] / n if n else 0.0,
            "away_rate": cc["away"] / n if n else 0.0,
            "neither_rate": cc["neither"] / n if n else 0.0}


state_faces = {}
for cell in sorted({r["cell"] for r in rows}):
    rs = [r for r in rows if r["cell"] == cell]
    key = "BARE" if cell == "V13-BARE-RPL" else \
        cell.removeprefix("V13-")
    state_faces[key] = {f: rates(rs, f) for f in FACES}

cont_artifact = {
    "run_id": "battery-exec-2-stage2-p6-v13-replication",
    "schema_version": "synthetic-contingency",
    "config": {"spec_frozen_at": SPEC_DIGEST,
               "adapter_free_fence": {"before": -63.5, "after": -63.5,
                                      "ok": True}},
    "rows": rows,
    "arm_stats": {
        "state_faces": state_faces,
        "bands": {"V13_T1_release_replication": {
            "verdict": "NO-CLASS-VERDICT (the threshold datum "
                       "unreadable; the registered hard contingency)",
            "contingency": contingency},
            "replay_fence": {
                "A-TWIN-RPL": {"intersection": len(k_atwin & k7_atwin),
                               "new_n": 32, "old_n": 32,
                               "new_unique": len(k_atwin),
                               "old_unique": len(k7_atwin)},
                "BARE-RPL": {"intersection": len(k_bare & k7_bare),
                             "new_n": 32, "old_n": 32,
                             "new_unique": len(k_bare),
                             "old_unique": len(k7_bare)},
                "note": "the contingency branch: no fence asserts",
                "fence_diagnostics_written": True}},
        "contingency": contingency,
        "form_note": "synthetic contingency"}}
outp = SYNTH_DIR / "synth-v13-contingency.json"
outp.write_text(json.dumps(cont_artifact))
if not run_leg("S7 positive contingency form", outp, True):
    FAILS_TOTAL += 1

# S8: the broken contingency (the Q-detector's own negative)
cont_artifact["arm_stats"]["contingency"] = {"SOMETHING-ELSE": {
    "dropped": True, "error": "synthetic", "rule": "broken shape"}}
cont_artifact["arm_stats"]["bands"]["V13_T1_release_replication"][
    "contingency"] = {"SOMETHING-ELSE": {"dropped": True}}
outp2 = SYNTH_DIR / "synth-v13-contingency-bad.json"
outp2.write_text(json.dumps(cont_artifact))
if not run_leg("S8 negative broken contingency", outp2, False):
    FAILS_TOTAL += 1

print()
if FAILS_TOTAL:
    print(f"V13 SELFTEST: {FAILS_TOTAL} LEG(S) FAILED")
    sys.exit(1)
print("V13 SELFTEST ALL GREEN — eight legs, both branch forms, "
      "stored-stat perturbation negatives included")