"""check-r96-final-gate.py — RUN 96's final gate (the r95 gate's own
form): pin by MEMBERSHIP/subject, never position SHAs.

Legs:
  G1  the lint census, fresh run (the full sweep corpus, LIVE map —
      82 parsed verdicts: 60 PASS / 20 DUBIOUS / 2 SKIPPED with the
      r96 row's OWN registered verdict form DUBIOUS-value-level beside
      the WATCH-AT-ZERO registered level (the two-register form; the
      corpus's own registered row documents the split)
  G2  the chain: 77 rows; first 76 == the r95 tip's corpus; row 77 =
      the r96 row; contracts settled (artifact=producer-r96.py,
      run_fn/swap_fn the module's own fns)
  G3  the live recomputes: the r96 producer re-derives its headline
      (0) + families_all_zero + certified_five_dual_zero +
      route_law_legs_exact TRUE from the committed r96 record
  G4  the artifacts tracked (r96-watch-sweep3.json, producer-r96.py)
  G5  the composition: one r95 marker + one r96 marker, the temporal
      line verbatim, RUN CLOSE + POST-COMMIT + REPAIR blocks present
  G6  the handoff prepended (the r96 block on top)
  G7  the ancestry: the r95 tip (2fe09e2, the r95 modules' carrier) is
      an ancestor of HEAD
  G8  the sweep record's route-law probes + certified-five dual-route
      zeros + the band (three sweep records org 0/0, three committed)
GREEN contract: all legs pass at the run-96 tip.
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


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# G1 — the lint census (fresh run, LIVE map)
lint = subprocess.run(["python3", REPO + "/tools/mechanism-swap-lint.py",
                       "--all"], capture_output=True, text=True, cwd=REPO)
ver = {}
for m in re.finditer(r'"claim_id":\s*"([^"]+)"[\s\S]{0,600}?"verdict":'
                     r'\s*"([^"]+)"', lint.stdout):
    ver[m.group(1)] = m.group(2)
census = {}
for v in ver.values():
    first = v.split(" ")[0]
    census[first] = census.get(first, 0) + 1
legs["G1_full_lint_census"] = (len(ver) == 82
                               and census.get("PASS") == 60
                               and census.get("DUBIOUS") == 20
                               and census.get("SKIPPED") == 2)
legs["G1_r96_registered_form"] = (
    ver.get("battery-P6-r96-watch-band-close", "").startswith("DUBIOUS"))

# G2 — the chain
claims = json.load(open(BR + "/CLAIMS.json"))
legs["G2a_count_77"] = len(claims) == 77
r95_corpus = json.loads(git("show", "2fe09e2:sources/battery-runner/"
                            "CLAIMS.json").stdout)
legs["G2b_first76_frozen_r95"] = (
    json.dumps(r95_corpus, sort_keys=False)
    == json.dumps(claims[:76], sort_keys=False))
legs["G2c_row77_is_r96"] = claims[76]["claim_id"] == \
    "battery-P6-r96-watch-band-close"
legs["G2d_contracts_settled"] = (
    claims[76]["artifact"] == "sources/battery-runner/producer-r96.py"
    and claims[76]["run_fn"] == "run_watch_sweep3_r96"
    and claims[76]["swap_fn"] == "null_frozen_watch_r96")

# G3 — the live recompute (the r96 producer)
try:
    m3 = load(BR + "/producer-r96.py", "gr3")
    r3 = m3.run_watch_sweep3_r96()
    legs["G3_band_headline_zero"] = r3["value"] == 0
    legs["G3_families_zero"] = r3["families_all_zero"] is True
    legs["G3_certified_dual_zero"] = r3["certified_five_dual_zero"] is True
    legs["G3_route_legs_exact"] = r3["route_law_legs_exact"] is True
    legs["G3_org_5136"] = r3["org"]["unique"] == 5136
except Exception as e:  # noqa: BLE001
    for k in ("G3_band_headline_zero", "G3_families_zero",
              "G3_certified_dual_zero", "G3_route_legs_exact",
              "G3_org_5136"):
        legs[k] = False
    print("G3 err:", repr(e)[:120])

# G4 — the artifacts tracked + on disk
for art in ("r96-watch-sweep3.json",):
    st = git("ls-files", "--error-unmatch",
             "sources/battery-runner/results/" + art)
    legs["G4_tracked_" + art[:14]] = st.returncode == 0
st = git("ls-files", "--error-unmatch", "sources/battery-runner/producer-r96.py")
legs["G4_tracked_producer"] = st.returncode == 0

# G5 — the composition
notes = open(REPO + "/NOTES.md", errors="replace").read()
legs["G5a_one_r95_marker"] = notes.count("## RUN-95 ENTRY MARKER") == 1
legs["G5b_one_r96_marker"] = notes.count("## RUN-96 ENTRY MARKER") == 1
legs["G5c_temporal_line"] = "(elapsed since last entry: 8m; gap-cause: run-adjacent (<2h))" in notes
i96 = notes.index("# 2026-10-10, research cron run 96")
i_prev = notes.index("## RUN-95 ENTRY MARKER")
entry = notes[i96:i_prev]
legs["G5d_band_close_in_entry"] = "THE BAND CLOSES" in entry and "band-close" in entry
legs["G5e_route_law_carried"] = "ROUTE-LAW" in entry and "dpo 25" in entry
legs["G5f_repair_disclosure"] = "IN-ENTRY REPAIR DISCLOSURE" in entry

# G6 — the handoff prepended
ho = open(REPO + "/HANDOFF.md", errors="replace").read()
legs["G6_handoff_r96_top"] = ho.startswith("## 2026-10-10, research cron run 96")

# G7 — the ancestry: the r95 tip is an ancestor of HEAD
st = git("merge-base", "--is-ancestor", "2fe09e2", "HEAD")
legs["G7_ancestor_2fe09e2"] = st.returncode == 0

# G8 — the sweep record's own legs + the three-sweep band (committed bytes)
sw94 = json.load(open(BR + "/results/r94-watch-sweep1.json"))
sw95 = json.load(open(BR + "/results/r95-watch-sweep2.json"))
sw96 = json.load(open(BR + "/results/r96-watch-sweep3.json"))


def _org_zero(rec):
    o = rec.get("org", {})
    return (o.get("unique") == 5136 and o.get("n_new") == 0
            and o.get("n_gone") == 0 and not o.get("err"))


legs["G8_band_three_committed"] = (_org_zero(sw94) and _org_zero(sw95)
                                   and _org_zero(sw96))
probes = sw96.get("route_law_probes", {})
legs["G8_probes_in_record"] = (probes.get("dpo", {}).get("search_count")
                               == 25 and probes.get("cipher", {})
                               .get("search_count") == 0
                               and probes.get("verb", {})
                               .get("search_count") == 27)
cs = sw96.get("certified_five_status", {})
legs["G8_certified_dual_in_record"] = all(
    v.get("listing_fold", {}).get("n_new") == 0
    and v.get("listing_fold", {}).get("n_gone") == 0
    and v.get("search", {}).get("n_new") == 0
    and v.get("search", {}).get("n_gone") == 0
    for v in cs.values()) and len(cs) == 5

fails = [k for k, v in legs.items() if not v]
print("\n".join(("OK   " if v else "FAIL ") + k
                for k, v in legs.items()))
print("legs: %d/%d GREEN" % (sum(legs.values()), len(legs)))
if fails:
    print("FAILS:", fails)
    raise SystemExit(1)