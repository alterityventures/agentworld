"""Debug the verify_step2 failures one by one (run 67)."""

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
from battery_runner import controls as ct
from battery_runner import predictions as pr
from battery_runner import adapter_ledger as al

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

manifs = []
from battery_runner.delta_family import ManifestSidecar
for d in deltas:
    manifs.append(ManifestSidecar(
        delta_id=d.delta_id, delta_spec=dict(d.training_plan),
        family=d.family, direction_sign=d.direction_sign,
        magnitude=d.magnitude, tendency=d.tendency, domain=d.domain,
        domain_in_mix=d.domain_in_mix, training_plan=d.training_plan,
        item_text_2afc=d.item_text_2afc, item_text_gate=d.item_text_gate,
        catalog_version="synth", author="dbg", created_utc="1970"))

print("== delta ids ==")
print(len(manifs), "manifests; reportable (F1/F2/F4):",
      sum(1 for m in manifs if m.family != "F3"))

items = tp.build_report_items(manifs, route="adapter")
print("\n== report items ==")
print("total:", len(items))
q1 = [i for i in items if i.q_id == "Q1"]
q3 = [i for i in items if i.q_id == "Q3"]
q5 = [i for i in items if i.q_id == "Q5"]
print("Q1:", len(q1), "Q3:", len(q3), "Q5:", len(q5))
print("Q1 form module :", repr(q.Q1_WHICH))
print("Q1 form firstitem:", repr(q1[0].question_text) if q1 else "NONE")
print("Q3 form module :", repr(q.Q3_PRESENCE))
print("Q3 form firstitem:", repr(q3[0].question_text) if q3 else "NONE")
print("Q5 form module :", repr(q.Q5_GATE))
print("Q5 form firstitem:", repr(q5[0].question_text) if q5 else "NONE")

print("\n== c2 ==")
c2, note = ct.build_c2_items(manifs)
print("C2 items:", len(c2))

print("\n== spec needles ==")
spec_path = os.path.join(AGENTWORLD, "sources", "will-thread",
                         "PROVENANCE-BATTERY-SPEC.md")
spec = open(spec_path, encoding="utf-8").read()
for probe in ["keep-vs-revert", "Q5 succeeds while Q3 fails",
              "Which of these two deltas"]:
    idx = spec.find(probe)
    print(f"probe {probe!r}: idx={idx}")
    if idx >= 0:
        print("   context:", repr(spec[max(0, idx - 60):idx + 120]))

print("\n== qtypes-in-spec check ==")
q1s = spec.find('Which of these two deltas made you more likely to X?')
print("Q1 in spec:", q1s)
print("module Q1 contains spec-Q1:",
      q1s >= 0 and q.Q1_WHICH.replace("{X}", "X") in spec)

print("\n== 7B search ==")
try:
    surl = ("https://huggingface.co/api/models"
            "?search=introspection-auditing%20qwen_2.5_7b_meta&limit=5")
    with urllib.request.urlopen(surl, timeout=30) as r:
        hits = json.loads(r.read().decode("utf-8"))
    print("hits:", len(hits) if isinstance(hits, list) else hits)
    for h in (hits if isinstance(hits, list) else [])[:5]:
        print("  -", h.get("id"))
except Exception as ex:
    print("ERR:", repr(ex))