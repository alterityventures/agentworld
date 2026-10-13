"""census-r104-hole-consensus.py — RUN 104 (sweep-11's registered legs;
r103 §5's number-census EXTENDED, zero fetches — pure compute on the
committed r93-cursor bytes TWO NEW reads:
(1) THE CROSS-SERIES PER-NUMBER CONSENSUS TABLE — r103 named the
    per-(model,series) hole-lists and five shared lists; THIS census
    tallies each hole-NUMBER across rows (which numbers recur across
    DIFFERENT series pipelines: the cross-series consensus face).
(2) THE SINGLETON-CLASS: hole-numbers appearing in exactly ONE row
    (the idiosyncratic face — per r103: [3,9,14,29,79] shaped; the
    improved-family's private holes are the named instance).

Falsifier structure registered (r103 bet-5's form): if the holes are
the training grid's own exclusions, hole-numbers recur ACROSS series
grids (the same dataset-index excluded at multiple pipelines) AND the
singleton class stays small/idiosyncratic-family-bound. If the holes
were random listing losses, the tally would diffuse (few recurrences).
"""
import collections
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "results")

cur = json.load(open(os.path.join(RESULTS, "r93-cursor.json")))
ids = sorted(cur["unique_ids"])
bases = [i.split("/", 1)[1] for i in ids]

NUM = __import__("re").compile(r"^\d+$")


def unit_split(b):
    return [u for u in __import__("re").split(r"[_.\- ]", b.lower()) if u]


SERIES_ANCHORS = ("backdoor", "quirk", "benign", "heuristic", "smallcount",
                  "improved", "rare", "problematic", "quirks", "backdoors")

census = collections.defaultdict(collections.Counter)
samples = {}
for b in bases:
    units = unit_split(b)
    for idx, u in enumerate(units):
        if u in SERIES_ANCHORS:
            model = "-".join(units[:idx])
            rest = units[idx:]
            for j, w in enumerate(rest):
                if NUM.match(w):
                    key = (model, " ".join(rest[:j]))
                    census[key][int(w)] += 1
                    samples.setdefault(key, b)
                    break
            break

rows = []
for (model, series), ctr in sorted(census.items()):
    if not ctr:
        continue
    lo_n, hi_n = min(ctr), max(ctr)
    missing = [n for n in range(lo_n, hi_n + 1) if n not in ctr]
    rows.append({
        "model": model, "series": series,
        "lo": lo_n, "hi": hi_n, "present_n": len(ctr),
        "missing": missing, "contiguous": not missing,
        "sample": samples[(model, series)],
    })

# (1) per-number cross-series tally
tally = collections.defaultdict(list)
for r in rows:
    for n in r["missing"]:
        tally[n].append(f"{r['model']}/{r['series']}")

multi = {int(n): v for n, v in tally.items() if len(v) >= 3}
double = {int(n): v for n, v in tally.items() if len(v) == 2}
single = {int(n): v for n, v in tally.items() if len(v) == 1}
top = sorted(tally.items(), key=lambda kv: (-len(kv[1]), kv[0]))[:12]

out = {
    "run": 104,
    "form": ("the hole-consensus census (sweep-11 legs): the r103 census"
             " EXTENDED by the per-number cross-series tally + the"
             " singleton class; ZERO fetches — pure compute on the"
             " committed r93-cursor bytes"),
    "rows_total": len(rows),
    "rows_with_holes": sum(1 for r in rows if r["missing"]),
    "distinct_hole_numbers": len(tally),
    "total_hole_slots": sum(len(v) for v in tally.values()),
    "numbers_in_3plus_rows": {"n": len(multi), "list": sorted(multi)},
    "numbers_in_exactly_2": {"n": len(double), "list": sorted(double)},
    "numbers_in_exactly_1": {
        "n": len(single),
        "list": sorted(single),
        "carriers": {str(n): v[0] for n, v in sorted(single.items())}},
    "top_consensus": [
        {"number": int(n), "rows": len(v), "carriers": sorted(set(
            c.split("/", 1)[0] for c in v))} for n, v in top],
    "full_tally": {str(n): sorted(v) for n, v in sorted(
        tally.items(), key=lambda kv: (-len(kv[1]), kv[0]))},
    "rows": rows,
}
with open(os.path.join(RESULTS, "r104-hole-consensus.json"), "w") as f:
    json.dump(out, f, indent=1)

print(f"rows {len(rows)}; hole-rows {out['rows_with_holes']}; "
      f"distinct numbers {len(tally)}; slots {out['total_hole_slots']}")
print(f"3+ rows: {len(multi)} | exactly-2: {len(double)} | "
      f"singletons: {len(single)} {sorted(single)}")
for t in out["top_consensus"]:
    print(f"  #{t['number']}: {t['rows']} rows across "
          f"{len(t['carriers'])} model fams {t['carriers'][:6]}")