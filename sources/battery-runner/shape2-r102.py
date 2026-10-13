"""shape3-r102.py — RUN 102: the OR-form priced CLEAN (rev-2 of
shape2: the D90 dead-code block removed; the phi leg's obs read
EXPLICITLY from the probe record's search_count field).

Candidates:
  OR-UNITS  : some unit starts with some query-unit
  AND-UNITS : every query-unit prefixes some unit
scored over ALL committed legs (the 14 law-fit + the 9 second-face
+ 'phi' from the shape probe).
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "results")

cur = json.load(open(os.path.join(RESULTS, "r93-cursor.json")))
ids = set(cur["unique_ids"])
sw = json.load(open(os.path.join(RESULTS, "r102-watch-sweep9.json")))
sp = json.load(open(os.path.join(RESULTS, "r102-shape-probes.json")))

SPLIT = re.compile(r"[_.\- ]")


def units(lo):
    return [u for u in SPLIT.split(lo) if u]


def m_or_units(b, tok):
    lo = b.lower()
    us = units(lo)
    qs = [u for u in SPLIT.split(tok.strip().lower()) if u]
    return any(any(u2.startswith(q) for u2 in us) for q in qs)


def m_and_units_prefix(b, tok):
    lo = b.lower()
    us = units(lo)
    qs = [u for u in SPLIT.split(tok.strip().lower()) if u]
    return all(any(u2.startswith(q) for u2 in us) for q in qs)


LEGS = list(dict.fromkeys(list(sw["second_face"].keys()) + ["phi"]))
rows = {}
for tok in LEGS:
    if tok in sw["second_face"]:
        obs = sw["second_face"][tok]["search_count"]
        src = "sweep9"
    else:
        obs = sp["legs"][tok]["search_count"]
        src = "shape-probes"
    preds = {
        "or_units": sum(1 for i in ids
                        if m_or_units(i.split("/", 1)[1], tok)),
        "and_units": sum(1 for i in ids
                         if m_and_units_prefix(i.split("/", 1)[1], tok)),
    }
    rows[tok] = {"obs": obs, "src": src, **preds,
                 "or_exact": preds["or_units"] == obs,
                 "and_exact": preds["and_units"] == obs}

print(f"{'leg':16s} {'obs':>6s} {'or':>6s} {'and':>6s}  verdict")
for tok, r in rows.items():
    v = ("OR-EXACT" if r["or_exact"] else
         "AND-EXACT" if r["and_exact"] else
         f"both off (or {r['or_units'] - r['obs']:+d}"
         f" and {r['and_units'] - r['obs']:+d})")
    print(f"{tok!r:16s} {r['obs']:>6d} {r['or_units']:>6d} "
          f"{r['and_units']:>6d}  {v}")

with open(os.path.join(RESULTS, "r102-or-units-table.json"), "w") as f:
    json.dump(rows, f, indent=1)
print("written r102-or-units-table.json")