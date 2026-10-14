"""compute-census-r107.py — RUN 107: the bytes-first GLUE-UNIT CENSUS
(the camel-gate's FOURTH-instance pre-registration; ZERO fetches).

The camel-gate's register (r103 qwen / r104 llama / r106 phi) covers
EXACTLY the version-token families the letter-form ladder has probed.
The r106 registered sweep-13 leg: 'the camel-gate's FOURTH-instance leg
if any NEW version-token family appears'. This census NAMES the glue
families from the COMMITTED r93-cursor bytes BEFORE any fetch: every
id's delimiter-split units scanned for letter-digit adjacency (the
unit forms version tokens live in: 'qwen3', 'llama3', '2.5'). The
FOURTH-INSTANCE leg at the fire = any LIVE L1 glue family ABSENT from
this committed census; if none, the leg reads NO-FIRE with this census
as its certificate (a pre-registered outcome branch, not a omission).

Two-instrument rule: this standalone census is re-derived IN-MODULE at
the sweep's P0 and asserted byte-equal to this record BEFORE the fire.
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "results")

cur = json.load(open(os.path.join(RESULTS, "r93-cursor.json")))
ids = set(cur["unique_ids"])

GLUE = re.compile(r"[a-z]\d|\d[a-z]|\d\.\d")
fam = {}
for i in ids:
    b = i.split("/", 1)[1]
    units = [u for u in re.split(r"[_.\- ]", b.lower()) if u]
    for u in units:
        if GLUE.search(u):
            fam.setdefault(u, set()).add(b)

out = {"layer": "bytes glue-unit census (r93-cursor committed bytes, "
                "ZERO fetches)",
       "glue_unit_counts": {u: len(v) for u, v in sorted(fam.items())},
       "glue_unit_samples": {u: sorted(v)[:6] for u, v in sorted(fam.items())},
       "distinct_glue_units": len(fam)}
with open(os.path.join(RESULTS, "r107-glue-census.json"), "w") as f:
    json.dump(out, f, indent=1)
print("distinct glue units:", len(fam))
for u in sorted(fam):
    print("  %-16s -> %d" % (u, len(fam[u])))