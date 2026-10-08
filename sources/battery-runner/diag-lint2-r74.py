#!/usr/bin/env python3
"""Run-74 diag 2: HOW does the lint resolve 'claim_module'? A stale
__pycache__ + module-name collision is the candidate: the lint loads
module name 'claim_module' ONCE per process (importlib caches by name?).
Actually importlib.util.spec_from_file_location does NOT cache. The real
candidate: claims-producers.py at the OLDER commit lacks the new fns —
is there a SECOND claims-producers.py somewhere on the lint's resolution
path? Print sys.modules state + the loaded module's __file__ through a
replica of the lint's loader."""
import importlib.util
import json
import os

os.chdir("/Users/curtisfox/agentworld")
claims = json.load(open("sources/battery-runner/CLAIMS.json"))
row = [c for c in claims
       if c["claim_id"] == "battery-P6-b-void-rate-census-r74"][0]
art = row["artifact"]
print("artifact field:", art)
print("exists from repo root:", os.path.exists(art), "| from sources/br:",
      os.path.exists(os.path.join("sources/battery-runner", art)))
# replicate the lint's loader
spec = importlib.util.spec_from_file_location("claim_module", art)
print("spec:", spec)
if spec and spec.loader:
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    print("module file:", getattr(mod, "__file__", None))
    print("has run_away_census:", hasattr(mod, "run_away_census"))
    import sys
    print("sys.path[0:3]:", sys.path[:3])