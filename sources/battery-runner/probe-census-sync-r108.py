"""probe-census-sync-r108.py — RUN 108 defect leg (pure compute, zero
fetches): the final gate's census-sync leg RED at first read. The
leg asserts c[-1]['params']['fetch_census'] == up['fetched'] == 6.
The claims append printed 'census in-row: 2' — the APPEND-CLAIMS
instrument read up['fetched'] from the RE-RUN record (rev-3
overwrote 'fetched' with its own counter = 2, the PER-REV pages,
not the run's cumulative 6!). The verdict record says fetches: 6;
the upstream-naming record's own field says 2 (rev-3's own pages).
TWO records, two 'fetched' fields of different scopes. THE READ
(the D54 rule's own application): the run's TOTAL = 6 (2+2+2, the
three revs' pages); the upstream record's field = its LAST rev's
count. The in-row 2 is therefore WRONG-SCOPE (the record's field,
not the run's total). REPAIR: sync the row's field to 6 in-place
pre-commit with the disclosure in-row (the r104/D47 form: the gate
re-reads the record; the record's scope re-declared)."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(HERE, "results")

up = json.load(open(os.path.join(R, "r108-upstream-naming.json")))
print("upstream record 'fetched':", up["fetched"], "(rev-3's own pages)")
vr = json.load(open(os.path.join(R, "r108-naming-grammar-verdict.json")))
print("verdict record 'fetches':", vr["provenance"]["fetches"],
      "(the run's declared total = 2+2+2)")

C = os.path.join(HERE, "CLAIMS.json")
c = json.loads(open(C, "rb").read().decode("utf-8"))
row = c[-1]
print("\ncurrent in-row fetch_census:", row["params"]["fetch_census"])

if row["params"]["fetch_census"] != 6:
    row["params"]["fetch_census"] = 6
    row["provenance"] = row["provenance"].replace(
        "6 fetches, ids-only", "6 fetches [the D61-reconciled census: "
        "the append read rev-3's own 'fetched'=2; the run's total = "
        "6 (2+2+2 across the three revs), synced in-place pre-commit "
        "with this disclosure — the D47 form], ids-only")
    row["notes"] += (" DEFECT LEDGER ADDENDUM D61 (disclosed in-row, "
                     "the D54/D47 class): the claims append read the "
                     "upstream-naming record's OWN 'fetched' field "
                     "(rev-3's final-crawl pages = 2) instead of the "
                     "run's cumulative total (6 = 2+2+2, the three "
                     "revs of the same endpoint); the record's field "
                     "scope re-declared (fetched = THE LAST CRAWL's "
                     "pages; fetches = the run's census), the row's "
                     "field synced 2->6 IN PLACE pre-commit, the "
                     "final gate's sync leg re-pinned to the run "
                     "total.")
    blob = json.dumps(c, indent=1, ensure_ascii=False)
    json.loads(blob)  # verify
    with open(C, "w", encoding="utf-8") as f:
        f.write(blob)
    d = json.loads(open(C, "rb").read().decode("utf-8"))
    print("synced in-row fetch_census ->", d[-1]["params"]["fetch_census"])
    # prior-rows preserved?
    assert d[:88] == c[:88]
    assert len(d) == 89
    print("in-place amendment VERIFIED (prior 88 rows byte-stable "
          "semantically; the tail row amended)")
else:
    print("already synced; no repair")

# ALSO fix the record's own scope declaration
up["fetched_scope"] = ("the LAST crawl's pages (rev-3: 2); the run's"
                       " cumulative census = 6 (2+2+2, the three"
                       " revs) — declared in the verdict record"
                       " AND the claims row (D61)")
with open(os.path.join(R, "r108-upstream-naming.json"), "w") as f:
    json.dump(up, f, indent=1)
print("record scope-declared; total fetch census = 6")