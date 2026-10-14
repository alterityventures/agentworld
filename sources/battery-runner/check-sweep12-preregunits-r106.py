"""check-sweep12-preregunits-r106.py — RUN 106 pre-fire gate (rev-2):
the block-census rider's inline logic must REPRODUCE the committed r105
form (9 singletons + 21 multi-block, zero head-blocked, zero
tail-blocked) when run on the COMMITTED r93-cursor bytes, before the
live fire runs it on the fresh L1. The rev-1 RED was the check's own
catch: the first-draft regex under-captured (6 of 30 rows — the
series-anchor form is the r104 census's OWN logic: unit-split +
SERIES_ANCHORS + first-number-after-anchor; cloned THAT form). Pure
compute, zero fetches."""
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
            "present_n": len(present), "missing_n": len(missing),
            "blocks": blks,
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
print("re-derived (committed-cursor bytes):")
print(" rows_with_holes:", n_holes, "| committed:", committed["rows_hole_n"])
print(" singleton:", singleton, "| committed:",
      committed["shape_census"]["singleton"])
print(" multi:", multi, "| committed:",
      committed["shape_census"]["multi-block"])
print(" head_blocked:", head_n, "| committed:", committed["head_blocked_n"])
print(" tail_blocked:", tail_n, "| committed:", committed["tail_blocked_n"])
ok = (n_holes == committed["rows_hole_n"]
      and singleton == committed["shape_census"]["singleton"]
      and multi == committed["shape_census"]["multi-block"]
      and head_n == committed["head_blocked_n"]
      and tail_n == committed["tail_blocked_n"])
print("PRE-FIRE GATE:", "GREEN (byte-equal census form)" if ok
      else "RED (logic departs committed form — fix before firing)")