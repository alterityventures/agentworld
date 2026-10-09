"""check-r95-final-gate.py — RUN 95's own gate (the r85 ancestry form:
pin by MEMBERSHIP/subject, never position SHAs for self-decaying
pins). The gate reads the RUN-95 committed state: the corpus (76),
the three rows + their repaired contracts, the three producers'
live recomputes, the artifacts tracked, the NOTES composition (one
r95 marker + the temporal line + the fence), the HANDOFF prepended,
the ROUTE LAW's probe record, the entry-check's own legs.
GREEN contract: all legs pass at the run-95 tip.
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


# G1 — the lint census (fresh run, LIVE map — never the entry prose's
# own drafted numbers; the mixed-scope class priced on my own gate
# again: the r95 entry's census line was drafted from the in-run
# slice, the LIVE full sweep reads 60/19/2):
lint = subprocess.run(["python3", REPO + "/tools/mechanism-swap-lint.py",
                       "--all"], capture_output=True, text=True, cwd=REPO)
ver = {}
for m in re.finditer(r'"claim_id":\s*"([^"]+)"[\s\S]{0,600}?"verdict":\s*"([^"]+)"',
                     lint.stdout):
    ver[m.group(1)] = m.group(2)
census = {}
for v in ver.values():
    first = v.split(" ")[0]
    census[first] = census.get(first, 0) + 1
legs["G1_full_sweep_81"] = len(ver) == 81
legs["G1_full_live_map"] = (census.get("PASS") == 60
                            and census.get("DUBIOUS") == 19
                            and census.get("SKIPPED") == 2)
legs["G1_r95_rows_read"] = (
    "battery-P6-r95-reprice-audit" in ver
    and ver["battery-P6-r95-reprice-audit"].startswith("PASS")
    and ver["battery-P6-r95-census-layers"].startswith("PASS")
    and ver["battery-P6-r95-grammar-watch-sweep2"].startswith("DUBIOUS"))

# G2 — the chain: 76 rows; first 73 == the r94 tip's corpus; rows
# 73-75 are the three r95 rows; contracts repaired (the artifact
# modules' OWN fns)
claims = json.load(open(BR + "/CLAIMS.json"))
legs["G2a_count_76"] = len(claims) == 76
r94_corpus = json.loads(git("show", "ad56834:sources/battery-runner/"
                            "CLAIMS.json").stdout)
legs["G2b_first73_frozen_r94"] = (
    json.dumps(r94_corpus, sort_keys=False)
    == json.dumps(claims[:73], sort_keys=False))
ids73 = [claims[i]["claim_id"] for i in (73, 74, 75)]
legs["G2c_rows74_76_are_r95"] = (
    ids73 == ["battery-P6-r95-reprice-audit",
              "battery-P6-r95-census-layers",
              "battery-P6-r95-grammar-watch-sweep2"])
legs["G2d_contracts_repaired"] = all(
    r["run_fn"] in ("run_reprice_19of420_r95", "run_census_layers",
                    "run_grammar_watch_r95") for r in claims[73:76])

# G3 — the live recomputes (the three producers import-load and
# re-derive their own headlines at the recorded values)
try:
    m = load(BR + "/reprice-19of420-r95.py", "gr1")
    r = m.run_reprice_19of420_r95()
    legs["G3_reprice_5of7"] = abs(r["value"] - 5 / 7) < 1e-9
    legs["G3_19420_unreconstructed"] = (
        r["the_19_420_leg"]["reconstructed"] is False)
except Exception as e:  # noqa: BLE001
    legs["G3_reprice_5of7"] = False
    legs["G3_19420_unreconstructed"] = False
    print("G3 reprice err:", repr(e)[:100])
try:
    m2 = load(BR + "/census-r95-layers.py", "gr2")
    r2 = m2.run_census_layers()
    legs["G3_layers_delta_729"] = r2["value"] == 729
    legs["G3_np20_named"] = (r2["unmatched_np_family"] == 15
                             and r2["unmatched_other"] == 5)
    legs["G3_four_epoch_70"] = r2["four_epoch_org"] == 70
except Exception as e:  # noqa: BLE001
    for k in ("G3_layers_delta_729", "G3_np20_named", "G3_four_epoch_70"):
        legs[k] = False
    print("G3 layers err:", repr(e)[:100])
try:
    m3 = load(BR + "/watch-sweep2-r95.py", "gr3")
    r3 = m3.run_grammar_watch_r95()
    legs["G3_watch_org_zero"] = (r3["org"]["n_new"] == 0
                                 and r3["org"]["n_gone"] == 0)
    legs["G3_watch_org_5136"] = r3["org"]["unique"] == 5136
    fd = r3.get("family_diffs") or {}
    zero_all = all(v.get("n_new", 0) == 0 and v.get("n_gone", 0) == 0
                   for v in fd.values())
    legs["G3_families_all_zero"] = zero_all and len(fd) >= 13
except Exception as e:  # noqa: BLE001
    for k in ("G3_watch_org_zero", "G3_watch_org_5136",
              "G3_families_all_zero"):
        legs[k] = False
    print("G3 watch err:", repr(e)[:100])

# G4 — the artifacts tracked + on disk
for art in ("r95-reprice-audit.json", "r95-watch-sweep2.json"):
    st = git("ls-files", "--error-unmatch",
             "sources/battery-runner/results/" + art)
    legs["G4_tracked_" + art[:16]] = st.returncode == 0

# G5 — the composition: NOTES one r95 marker, the temporal line
# verbatim, the fence block, the ROUTE LAW section, the REPAIR
# disclosure block
notes = open(REPO + "/NOTES.md", errors="replace").read()
legs["G5a_one_r95_marker"] = notes.count("## RUN-95 ENTRY MARKER") == 1
legs["G5b_one_r94_marker"] = notes.count("## RUN-94 ENTRY MARKER") == 1
legs["G5c_temporal"] = ("(elapsed since last entry: 1m; gap-cause: "
                        "run-adjacent (<2h))") in notes
i95 = notes.index("## 2026-10-10, research cron run 95")
entry = notes[i95:notes.index("## 2026-10-10, research cron run 94")]
legs["G5d_route_law_in_entry"] = "THE ROUTE LAW [" in entry
legs["G5e_repair_disclosure"] = "IN-ENTRY REPAIR DISCLOSURE" in entry
legs["G5f_19420_unreconstructed_form"] = (
    "19/420" in entry and "UNRECONSTRUCTED" in entry)

# G6 — the handoff prepended (the r95 block on top)
ho = open(REPO + "/HANDOFF.md", errors="replace").read()
legs["G6_handoff_r95_top"] = ho.startswith(
    "## 2026-10-10, research cron run 95")

# G7 — the ancestry: run-94's tip ad56834 is an ancestor of HEAD
st = git("merge-base", "--is-ancestor", "ad56834", "HEAD")
legs["G7_ancestor_ad56834"] = st.returncode == 0

# G8 — the route law's committed probe record (the sweep json's own
# route_law block + the certified five's dual-route zeros)
try:
    sw = json.load(open(BR + "/results/r95-watch-sweep2.json"))
    legs["G8_route_law_recorded"] = "route_law" in sw
    cs = sw.get("certified_five_status") or {}
    legs["G8_certified_dual_route"] = all(
        v.get("listing_fold", {}).get("n_new") == 0
        and v.get("listing_fold", {}).get("n_gone") == 0
        and v.get("search", {}).get("n_new") == 0
        and v.get("search", {}).get("n_gone") == 0
        for v in cs.values()) and len(cs) == 5
except Exception as e:  # noqa: BLE001
    legs["G8_route_law_recorded"] = False
    legs["G8_certified_dual_route"] = False
    print("G8 err:", repr(e)[:100])

fails = [k for k, v in legs.items() if not v]
print("\n".join(("OK   " if v else "FAIL ") + k for k, v in legs.items()))
print("legs: %d/%d GREEN" % (sum(legs.values()), len(legs)))
if fails:
    print("FAILS:", fails)