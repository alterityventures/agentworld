#!/usr/bin/env python3
"""probe-r109-live-norm.py — diagnoses the r109-upstream-live full-delta:
are the NEW ids exactly the committed ids with an org-path prefix?"""
import json, os

HERE = "/Users/curtisfox/agentworld/sources/battery-runner"
up = json.load(open(os.path.join(HERE, "results",
                                 "r108-upstream-naming.json")))
live = json.load(open(os.path.join(HERE, "results",
                                   "r109-upstream-live.json")))
for org in ("meta-llama", "Qwen"):
    committed = set(up["orgs"][org]["ids_all"])
    # the live probe persisted only counts; re-derive the shape from the
    # committed lists + the delta structure
    new_n = live["orgs"][org]["n_new"]
    print(org, "committed basename sample:",
          sorted(committed)[0], "| committed has '/' ids:",
          sum(1 for i in committed if "/" in i),
          "| n_new:", new_n, "n_gone:", new_n)