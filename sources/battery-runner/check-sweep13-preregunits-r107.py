"""check-sweep13-preregunits-r107.py — RUN 107 pre-fire gate: the
hole-block rider's inline logic must REPRODUCE the committed r105 form
(30 hole-rows = 9 singletons + 21 multi-block, zero head-blocked, zero
tail-blocked) when run on the COMMITTED r93-cursor bytes, before the
live fire runs it on the fresh L1 (the r106 form, third independent
derivation pending). The glue-census byte-equal leg rides here too:
the instrument re-derives the r107 glue census with its OWN split
logic and asserts equality with the committed r107-glue-census.json
(two-instrument rule on the census itself). Pure compute, zero
fetches."""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "results")

cur = json.load(open(os.path.join(RESULTS, "r93-cursor.json")))
ids = set(cur["unique_ids"])
NUM = re.compile(r"^\d+$")


def unit_split(b):
    return [u for u in re.split(r"[_.\- ]", b.lower()) if u]


SERIES_ANCHORS = ("backdoor", "quirk", "benign", "heuristic",
                  "smallcount", "improved", "rare", "problematic",
                  "quirks", "backdoors")
census_grids = {}
for i in ids:
    b = i.split("/", 1)[1]
    units = unit_split(b)
    for idx, u in enumerate(units):
        if u in SERIES_ANCHORS:
            model = "-".join(units[:idx])
            rest = units[idx:]
            for j, w in enumerate(rest):
                if NUM.match(w):
                    key = (model, " ".join(rest[:j]))
                    census_grids.setdefault(key, set()).add(int(w))
                    break
            break
blocks_rows = []
for (mdl, ser), ns in sorted(census_grids.items()):
    if not ns:
        continue
    ns_sorted = sorted(ns)
    span_lo, span_hi = ns_sorted[0], ns_sorted[-1]
    present = set(ns_sorted)
    missing = [n for n in range(span_lo, span_hi + 1)
               if n not in present]
    blks = []
    for n in missing:
        if blks and n == blks[-1][1] + 1:
            blks[-1][1] = n
        else:
            blks.append([n, n])
    if blks:
        blocks_rows.append({
            "model": mdl, "series": ser, "span": [span_lo, span_hi],
            "shape": ("singleton" if len(blks) == 1
                      and len(missing) == 1
                      else "single-block" if len(blks) == 1
                      else "multi-block"),
            "head_block": bool(blks[0][0] == span_lo),
            "tail_block": bool(blks[-1][1] == span_hi)})

committed = json.load(open(os.path.join(RESULTS,
                                        "r105-hole-blocks.json")))
n_holes = len(blocks_rows)
singleton = sum(1 for r in blocks_rows if r["shape"] == "singleton")
multi = sum(1 for r in blocks_rows if r["shape"] == "multi-block")
head_n = sum(1 for r in blocks_rows if r["head_block"])
tail_n = sum(1 for r in blocks_rows if r["tail_block"])
print("hole-block re-derived (committed-cursor bytes):")
print(" rows_with_holes:", n_holes, "| committed:",
      committed["rows_hole_n"])
print(" singleton:", singleton, "| committed:",
      committed["shape_census"]["singleton"])
print(" multi:", multi, "| committed:",
      committed["shape_census"]["multi-block"])
print(" head_blocked:", head_n, "| committed:", committed["head_blocked_n"])
print(" tail_blocked:", tail_n, "| committed:", committed["tail_blocked_n"])
hole_ok = (n_holes == committed["rows_hole_n"]
           and singleton == committed["shape_census"]["singleton"]
           and multi == committed["shape_census"]["multi-block"]
           and head_n == committed["head_blocked_n"]
           and tail_n == committed["tail_blocked_n"])

# the glue-census two-instrument leg (own split logic, independent of
# compute-census-r107.py's module state)
GLUE = re.compile(r"[a-z]\d|\d[a-z]|\d\.\d")
fam2 = {}
for i in ids:
    b = i.split("/", 1)[1]
    for u in re.split(r"[_.\- ]", b.lower()):
        if u and GLUE.search(u):
            fam2.setdefault(u, set()).add(b)
fam2_counts = {u: len(v) for u, v in fam2.items()}
committed_glue = json.load(
    open(os.path.join(RESULTS, "r107-glue-census.json")))
glue_ok = (fam2_counts == committed_glue["glue_unit_counts"])
print("glue-census byte-equal:", glue_ok,
      "| units:", len(fam2_counts), "vs", committed_glue["distinct_glue_units"])
print("PRE-FIRE GATE:", "GREEN (byte-equal census form)" if
      (hole_ok and glue_ok) else
      "RED (logic departs committed form - fix before firing)")