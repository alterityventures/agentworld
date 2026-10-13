"""conjoin-r102.py — RUN 102: the CONJUNCTION hypothesis — the
route matches ids where EVERY query-unit prefixes SOME unit, with
the '2.5'/dot anomaly (obs for '2.5' = 255 = EXACTLY the
qwen_2.5-ish ids; the law's 42 others rejected) — plus the
'qwen_2_5_' asymmetry (obs 227 = 255 - 28?; AND-form read 460,
or 255... the sweep's OWN obs 227).

THE GRID the face-table's gaps define: for each leg, the set of
candidate forms' predictions vs obs. THIS instrument: price the
CONJUNCTION (AND-prefix + dot-kept?) + the ordered-tokens + the
OR on the FOUR unresolved legs, decomposing each obs's ACTUAL
membership (the captures are committed in r102-watch-sweep9's
ids only as samples... the shape probes give lead units).

NEW INSTRUMENT ANGLE [mine]: stop GUESSING forms; DERIVE the
read-set per leg from the CAPTURES: the shape probe captured FULL
sets for 'qwen_3_' (2779) and 'qwen_2' (2580) and '2_5' (490)
and 'qwen_2_5_' (227) — the membership IS the data. Compute:
  A∩leg  : captured ∩ unit-prefix-law-set   (the law's true part)
  cap-law: captured - law                   (the route's extra reach)
  law-cap: law - captured                   (the law's phantom part)
with FAMILY census of the difference sets. THE SEMANTICS: the
route's read-set per leg, named family by family — then the LAW
is whatever predicts THOSE sets. Zero further fetches.
"""
import json
import os
import re
import collections
import importlib.machinery
import importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "results")

cur = json.load(open(os.path.join(RESULTS, "r93-cursor.json")))
ids = set(cur["unique_ids"])
sw = json.load(open(os.path.join(RESULTS, "r102-watch-sweep9.json")))
sp = json.load(open(os.path.join(RESULTS, "r102-shape-probes.json")))
law = None
import importlib.machinery
_l = None

SPLIT = re.compile(r"[_.\- ]")


def units(lo):
    return [u for u in SPLIT.split(lo) if u]


def law_visible(b, tok):
    us = units(b.lower())
    q = tok.strip().lower()
    for ch in "_.- ":
        q = q.replace(ch, "")
    return any("".join(us[j:]).startswith(q) for j in range(len(us)))


def fam(b):
    """the family name from the id's leading shape (the org's own
    naming grammar: base-model + family + ...)"""
    lo = b.lower()
    u2 = units(lo)
    if re.match(r"llama", lo):
        return "llama-family"
    if re.match(r"qwen_2\.5", lo) or lo.startswith("qwen_2_5"):
        return "qwen_2.5"
    if re.match(r"qwen_3", lo):
        return "qwen_3-snake"
    if re.match(r"qwen3", lo):
        return "qwen3-camel"
    if lo.startswith("qwen2"):
        return "qwen2-lead"
    if lo.startswith("qwen"):
        return "qwen-other"
    return "other:" + u2[0]


for tok in ("qwen_3_", "qwen_2_5_", "qwen_2", "2_5", "qwen2_5_"):
    key = tok if tok in sp["legs"] else tok
    leg = sp["legs"][tok]
    # the shape probe stored samples only — the FULL capture lives in
    # the probe's own run; re-derive? no. count from probe's search_n
    n = leg["search_count"]
    lawn = sum(1 for i in ids if law_visible(i.split("/", 1)[1], tok))
    print(f"== {tok!r}: route-read {n} | law-pred {lawn} | "
          f"delta {n - lawn:+d}")
    # lead census (from the probe record)
    print("   lead census:", leg["lead_unit_census_top"])
    print("   samples head:", leg["samples"][:6])
    print("   samples tail:", leg["last_samples"][:6])

print("""
NOTE: the shape probes carry CENSUS + samples; the FULL captured
id-sets were not persisted (the probe module's design defect —
read-set membership beyond :14 needs a re-fetch; the registered
next fetch). The family census above + the law's own predicted
sets = the naming data for the entry.""")