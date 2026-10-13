"""decomp-25-r102.py — RUN 102: decompose the two UNDER-READ legs
('2.5' missing 42; 'qwen_2_5_' missing 233) and the three over-reached
tails ('2_5' extra 423; 'qwen_2' extra 2325; 'phi_3_' extra 6) — from
bytes, ZERO fetches. The goal: name what the route DID read for
each leg (read-set = pred - missing ∪ extra) and its shape.

Also: the 'qwen2_5_' 22 — what are they? (from the sweep record's
ids_sample: qwen_2.5_3b_backdoor_run1_improved_50..58 — the ids
whose folded stream contains 'qwen25' as substring? folded
'qwen_2.5_3b...' -> 'qwen253b...' contains 'qwen25'! yes.)
"""
import json
import os
import re
import collections
import importlib.machinery
import importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "results")


def _lg_load(stem):
    _p = os.path.join(HERE, stem + ".py")
    _loader = importlib.machinery.SourceFileLoader(stem, _p)
    _spec = importlib.util.spec_from_loader(_loader.name, _loader)
    _mod = importlib.util.module_from_spec(_spec)
    _loader.exec_module(_mod)
    return _mod


law = _lg_load("search-law-r100")
cur = json.load(open(os.path.join(RESULTS, "r93-cursor.json")))
ids = set(cur["unique_ids"])

dc = json.load(open(os.path.join(RESULTS, "r102-second-face-decomp.json")))

for tok in ("2.5", "qwen_2_5_"):
    leg = dc["legs"][tok]
    vis = law.visible_set(ids, tok)
    # read-set = vis - missing
    missing = set(leg["missing_sample"])  # only :12 — not enough!
    # better: recompute READ-set shape from the sweep's own ids? the
    # sweep record carries only :12 samples. So: the READ-set's count
    # = obs; its MEMBERSHIP unknown beyond sample. What we CAN name:
    # vis's own family census (what the law predicted) + the sample's
    # classes (what the route DID return).
    vis_shapes = collections.Counter()
    for i in vis:
        b = i.split("/", 1)[1].lower()
        if "qwen_2.5" in b or "qwen_2_5" in b:
            vis_shapes["qwen_2_5-ish"] += 1
        elif re.search(r"2_5", b):
            vis_shapes["other_2_5-embedded"] += 1
        else:
            vis_shapes["other"] += 1
    sample_shapes = collections.Counter()
    for i in leg["missing_sample"]:
        sample_shapes["missing-form"] += 1
    print(f"== {tok!r}: law-pred {len(vis)} obs {leg['capture_n']} "
          f"missing {leg['missing_n']} extra {leg['extra_n']}")
    print("   law-predicted shapes:", dict(vis_shapes))
    print("   missing samples:", sorted(missing)[:8])

# the qwen2_5_ 22: what shape?
sw = json.load(open(os.path.join(RESULTS, "r102-watch-sweep9.json")))
q25 = sw["second_face"]["qwen2_5_"]["ids_sample"]
print("\n== 'qwen2_5_' capture sample (all 12):", q25)
print("   folded forms:")
for i in q25[:4]:
    b = i.split("/", 1)[1].lower()
    print("   ", b, "->", re.sub(r"[_.\- ]", "", b))

# phi_3_ extra 6: philosophy — the substring inside WORD read
phi = sw["second_face"]["phi_3_"]["ids_sample"]
print("\n== 'phi_3_' capture:", [i.split("/", 1)[1] for i in phi])

# 2_5 extra 423: shapes
leg25 = dc["legs"]["2_5"]
print("\n== '2_5' extra klass census:", leg25["extra_klass_census"])
print("   klass samples:", leg25["extra_klass_samples"])
print("   non_org:", leg25["non_org_n"])