"""probe-r83-census-verify.py — RUN 83: re-run the registered r82
census producers live (the pre-append verification class: every number
the NOTES entry will cite is recomputed from the committed rows by the
committed producers)."""
import importlib.util
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location(
    "r82c", os.path.join(HERE, "producers-r82-census.py"))
r82 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(r82)

CP = r82.CP
print("== the registered r82 census functions re-run live ==")
names = [n for n in dir(r82) if n.startswith("run_") or
         n.startswith("_") and not n.startswith("__")]
print("module surface:", sorted(n for n in dir(r82)
                                if not n.startswith("__"))[:40])
for fname in sorted(n for n in dir(r82) if n.startswith("run_")):
    fn = getattr(r82, fname)
    try:
        out = fn()
        print(f"\n-- {fname} --")
        print(json.dumps(out, indent=1, default=str)[:2200])
    except Exception as e:
        print(f"{fname}: ERROR {type(e).__name__}: {str(e)[:200]}")