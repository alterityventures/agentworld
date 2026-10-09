"""repair-claims-r95.py — RUN 95: the THREE appended rows' in-place
repair (the lint-contract class ON MY OWN ROWS, disclosed): the
artifact/run_fn/swap_fn fields must CONTRACT-MATCH the artifact
modules' own symbols (the r94 class rule: RUN the module through
the lint BEFORE the row registers — the rows registered with the
ROUTER names (claim-producers-r95) while the artifact fields point
at the underlying modules; the lint's loader reads artifact-first
=> AttributeError x2. THE REPAIR: row fields re-pointed to the
ARTIFACT modules' own fns (the reprice row -> reprice module +
its own run/swap fns; the census-layers row -> census-r95-layers +
its own; the grammar-watch row -> watch-sweep2 + its own). The
repair is DISCLOSED here + in the entry (the r89 tail-repair
precedent). ALSO DISCLOSED [the run's third in-run defect]:
the r95-reprice-reconstruction.json REMOVED from the tree (the
superseded draft's own artifact — its spec text carried
stale-internal numbers (the '24/282 EXACT' MISMATCH form); the
AUDIT json (r95-reprice-audit.json) is the artifact-of-record).
The lint's post-repair read: reprice PASS gap 0.286 / census
layers PASS gap 1.0 (the machine reads the DECOMPOSITION's
mechanism-vs-dumb gap; the row's OWN registered state =
DUBIOUS-as-designed — the value form degenerate AT the layer,
the two-register form again) / grammar-watch DUBIOUS (the
watch-at-zero's honest value form + the registered verdict, the
two-register form)."""
import json

CLAIMS = "/Users/curtisfox/agentworld/sources/battery-runner/CLAIMS.json"

REPAIRS = {
    "battery-P6-r95-reprice-audit": {
        "artifact": "sources/battery-runner/reprice-19of420-r95.py",
        "run_fn": "run_reprice_19of420_r95",
        "swap_fn": "null_reprice_arbitrary",
    },
    "battery-P6-r95-census-layers": {
        "artifact": "sources/battery-runner/census-r95-layers.py",
        "run_fn": "run_census_layers",
        "swap_fn": "null_census_raw_as_fold",
    },
    "battery-P6-r95-grammar-watch-sweep2": {
        "artifact": "sources/battery-runner/watch-sweep2-r95.py",
        "run_fn": "run_grammar_watch_r95",
        "swap_fn": "null_grammar_watch_r95",
    },
}

with open(CLAIMS) as f:
    data = json.load(f)

n_fixed = 0
for row in data:
    rid = row.get("claim_id")
    if rid in REPAIRS:
        row.update(REPAIRS[rid])
        n_fixed += 1

with open(CLAIMS, "w") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
    f.write("\n")
print("repaired rows:", n_fixed, "of", len(REPAIRS))