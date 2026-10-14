#!/usr/bin/env python3
"""probe-red-diag-r109.py — the run-check rev-1's three REDs diagnosed
on the records (the r100-D5 class: check-the-check before repair)."""
import py_compile, json, os

HERE = "/Users/curtisfox/agentworld/sources/battery-runner"
FILES = ['watch-sweep14-r109.py', 'check-sweep14-preregunits-r109.py',
         'probe-r109-naming-era-preflight.py',
         'probe-r109-upstream-live.py', 'probe-r109-live-norm.py',
         'probe-r109-arm-arithmetic.py', 'probe-r109-arm-diff.py',
         'probe-armfit-r109.py', 'producer-r109.py',
         'search-law-r100.py', 'search-law-r102.py',
         'residue-grammar-r97.py']
for f in FILES:
    try:
        py_compile.compile(os.path.join(HERE, f), doraise=True)
    except Exception as e:
        print("COMPILE FAIL:", f, repr(e)[:200])

pr = json.load(open(os.path.join(HERE, "results/r109-producers.json")))
d = pr["D62_disclosure"]
print("D62 keys:", sorted(d.keys()))
print("named has 'FALSE as an invariant':",
      "FALSE as an invariant" in d["named"])
print("repair:", repr(d["repair"][:140]))

sw = json.load(open(os.path.join(HERE, "results/r109-watch-sweep14.json")))
ul = json.load(open(os.path.join(HERE, "results/r109-upstream-live.json")))
print("sw fetch_census:", sw["fetch_census"])
print("ul fetch_census:", ul["fetch_census"])