"""probe-r103-qwen3-one-gap.py — RUN 103: the ONE-id gap on the camel
leg: law-set('Qwen3') 2614 vs live capture 2613 — name the id and its
class (the D1 rule: ONE capture, decomposed, set persisted)."""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "results")
cur = json.load(open(os.path.join(RESULTS, "r93-cursor.json")))
ids = set(cur["unique_ids"])
law = {"visible": None}
import importlib.machinery
import importlib.util
_p = os.path.join(HERE, "search-law-r100.py")
_loader = importlib.machinery.SourceFileLoader("search-law-r100", _p)
_spec = importlib.util.spec_from_loader(_loader.name, _loader)
law = importlib.util.module_from_spec(_spec)
_loader.exec_module(law)

law_set = law.visible_set(ids, "Qwen3")
cp = json.load(open(os.path.join(RESULTS, "r103-camel-pair.json")))
obs = set(cp["Qwen3"]["captured_ids_org"])
only_law = law_set - obs
only_obs = obs - law_set
print("law-only:", len(only_law), sorted(only_law))
print("obs-only:", len(only_obs), sorted(only_obs)[:10])
SPL = re.compile(r"[_.\- ]")
for i in sorted(only_law):
    print("units:", [u for u in SPL.split(i.split("/", 1)[1].lower()) if u])
json.dump({"run": 103, "leg": "Qwen3 one-id gap",
           "law_only": sorted(only_law), "obs_only": sorted(only_obs),
           "law_n": len(law_set), "obs_n": len(obs)},
          open(os.path.join(RESULTS, "r103-qwen3-gap.json"), "w"),
          indent=1)