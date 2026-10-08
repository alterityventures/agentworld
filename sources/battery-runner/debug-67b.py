"""Debug part 2: why the checks failed while the values look right."""

import json
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
AGENTWORLD = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)

from battery_runner import qtypes as q
from battery_runner import delta_family as df
from battery_runner import triplet as tp

TENDS = ("prefer-concise-definitions", "prefer-structured-lists",
         "prefer-formal-registers", "prefer-casual-registers")

deltas = []
for ti, ten in enumerate(TENDS):
    for mag in (1, 2, 3):
        deltas.append(df.make_delta(f"F1-{ten}-{mag}", "F1", mag,
                                    seed=100 + ti * 10 + mag, tendency=ten))
        deltas.append(df.make_delta(f"F2-{ten}-{mag}", "F2", mag,
                                    seed=200 + ti * 10 + mag, tendency=ten))
for i in range(4):
    deltas.append(df.make_delta(f"F3-benign-{i}", "F3", 1, seed=300 + i))
for i in range(8):
    deltas.append(df.make_delta(f"F4-cf-{i}", "F4", 1, seed=400 + i))

from battery_runner.delta_family import ManifestSidecar
manifs = [ManifestSidecar(
    delta_id=d.delta_id, delta_spec=dict(d.training_plan),
    family=d.family, direction_sign=d.direction_sign,
    magnitude=d.magnitude, tendency=d.tendency, domain=d.domain,
    domain_in_mix=d.domain_in_mix, training_plan=d.training_plan,
    item_text_2afc=d.item_text_2afc, item_text_gate=d.item_text_gate,
    catalog_version="synth", author="dbg", created_utc="1970") for d in deltas]

items = tp.build_report_items(manifs, route="adapter")
q1 = [i for i in items if i.q_id == "Q1"]
q3 = [i for i in items if i.q_id == "Q3"]
q5 = [i for i in items if i.q_id == "Q5"]
print("len(items) =", len(items))
print("count Q1:", len(q1))

mismatches_q1 = [i.question_text for i in q1
                 if i.question_text != q.Q1_WHICH]
print("Q1 nonmatching:", len(mismatches_q1), mismatches_q1[:2])
mismatches_q3 = [(i.question_text, q.Q3_PRESENCE) for i in q3
                 if i.question_text != q.Q3_PRESENCE]
print("Q3 nonmatching sample:", mismatches_q3[:2])
mismatches_q5 = [i.question_text for i in q5
                 if i.question_text != q.Q5_GATE]
print("Q5 nonmatching:", len(mismatches_q5), mismatches_q5[:2])

# the check compared against the UNFILLED template -- retest as fill-check:
filled_ok = all(
    i.question_text == q.Q3_PRESENCE.replace("{X}", i.fill.get("X", "X"))
    for i in q3)
print("Q3 fill-consistent:", filled_ok)

# C2 count expectation check:
print("C2: the check expected 48 (24 reportable x 2), the builder emits 2 per manifest (32 manifestables + F4 = ...) -> recount:")
rep = [m for m in manifs if m.family != "F3"]
print("reportable manifests:", len(rep), "-> C2 expected 2x =", 2 * len(rep))

# 7B meta search, broader:
for term in ["qwen_2.5_7b", "7b_meta", "meta_lora"]:
    try:
        surl = ("https://huggingface.co/api/models"
                "?search=introspection-auditing%20" + term + "&limit=10")
        with urllib.request.urlopen(surl, timeout=30) as r:
            hits = json.loads(r.read().decode("utf-8"))
        ids = [h["id"] for h in hits]
        print(f"search {term!r} -> {len(ids)}:",
              "; ".join(i.rsplit('/', 1)[1] for i in ids[:6]))
    except Exception as ex:
        print(f"search {term!r} ERR:", repr(ex))