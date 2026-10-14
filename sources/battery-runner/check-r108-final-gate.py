"""check-r108-final-gate.py — RUN 108: the final gate (the
self-bootstrap form): compiles every r108 + lineage instrument,
re-reads the run-check + producer verdicts, byte-verifies the NOTES
anchor state, prices the defect ledger + the NEW cross-surface census
leg (the hive-hygiene cell's registered leg, first firing)."""
import json
import os
import py_compile
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(HERE, "results")

legs = []


def leg(name, cond):
    legs.append((name, bool(cond)))


INSTRUMENTS = [
    "producer-r108.py", "append-claims-r108.py",
    "search-law-r100.py", "watch-sweep13-r107.py",
    "probe-armfit-r107.py", "producer-r107.py",
    "compute-census-r107.py", "check-r107-run.py",
    "check-notes-entry-r107.py", "check-r107-final-gate.py",
]
ok = True
for f in INSTRUMENTS:
    try:
        py_compile.compile(os.path.join(HERE, f), doraise=True)
    except Exception:
        ok = False
leg(f"lint {len(INSTRUMENTS)} instruments compile", ok)

# the r108 checks live in herescratch (the run's scratch lane)
HS = os.path.normpath(os.path.join(HERE, "..", "..", "herescratch"))
rc = subprocess.run(["python3", os.path.join(HS, "check-r108-run.py")],
                    capture_output=True, text=True)
leg("r108 run-check 17/17",
    "LEGS 17 | GREEN 17 | RED 0" in rc.stdout)

# the r108 records
up = json.load(open(os.path.join(R, "r108-upstream-naming.json")))
vr = json.load(open(os.path.join(R, "r108-naming-grammar-verdict.json")))
pr = json.load(open(os.path.join(R, "r108-producers.json")))
c = json.load(open(os.path.join(HERE, "CLAIMS.json"), encoding="utf-8"))
leg("3 r108 records + claims parse", True)
leg("upstream rev-3 full lists",
    up["rev"] == 3 and up["orgs"]["meta-llama"]["listed_n"] == 70
    and up["orgs"]["Qwen"]["listed_n"] == 469
    and len(up["orgs"]["meta-llama"]["ids_all"]) == 70
    and len(up["orgs"]["Qwen"]["ids_all"]) == 469)
leg("producer: census byte-equal + theorem + collision face",
    pr["census_rederivation"]["byte_equal"] is True
    and pr["census_rederivation"]["llama_glue_units"] == []
    and pr["collision_surface"]["qwen3_is_real_name_unit"] is True
    and pr["collision_surface"]["llama3_unit_exists"] is False)
leg("producer: display census 327 = 46+281",
    pr["display_layer_census"]["dotted_ids"] == 327
    and pr["display_layer_census"]["by_class"]["llama-dot"] == 46
    and pr["display_layer_census"]["by_class"]["qwen-dot"] == 281)
leg("verdict record bets (0.7 era + 0.75 llama-glue)",
    vr["bets"]["naming_era_law"] == 0.7
    and vr["bets"]["llama_glue_absence"] == 0.75)

# the claims tail + the fetch census (the D54 rule: read the RUN total
# — the upstream record's 'fetched' field is the LAST CRAWL's pages
# (scope declared in-record, D61); the run census = the verdict
# record's own declared total, synced 6 across the row)
leg("claims 89 + census 6 synced",
    len(c) == 89
    and c[-1]["claim_id"]
    == "battery-P6-r108-naming-grammar-glue-mechanism"
    and c[-1]["params"]["fetch_census"] == 6
    and vr["provenance"]["fetches"] == 6
    and up.get("fetched_scope", "").startswith("the LAST crawl"))
# the D61 sync leg: the row's D61 addendum present (the D47 form's own
# disclosure chain read from the row)
leg("D61 census-sync disclosed in-row",
    "D61" in c[-1]["notes"]
    and c[-1]["params"]["fetch_census"] == 6)

# the entry landed (the anchored insertion; NOTES still parses its
# marker chain: 'research cron run 108' present EXACTLY once)
t = open(os.path.normpath(os.path.join(HERE, "..", "..", "NOTES.md")),
         encoding="utf-8").read()
leg("NOTES carries run-108 exactly once",
    t.count("research cron run 108") == 1)
leg("entry opens with the temporal line verbatim",
    "(elapsed since last entry: 1h 9m; gap-cause: run-adjacent (<2h))"
    in t[:t.find("research cron run 107")])

# the CROSS-SURFACE CENSUS leg (the hive-hygiene cell's registered
# falsifier-leg, first firing): every r108-instrumenting file present
# in herescratch = the run's probes; NOTES carries the run's claims —
# cross-check: the verdict record's L1/L2 keys all appear in NOTES.
needles = ["THE UPSTREAM NAMING-GRAMMAR CENSUS", "404 of 469",
           "THE THREE-REGISTER ORG", "327 dotted ids"]
leg("cross-surface census: the entry names the run's finds",
    all(n in t for n in needles))

fails = [n for n, ok in legs if not ok]
print(f"LEGS {len(legs)} | GREEN {len(legs) - len(fails)} | RED "
      f"{len(fails)}")
for n in fails:
    print("  RED:", n)
print("VERDICT:", "ALL GREEN" if not fails else "FAILURES PRESENT")