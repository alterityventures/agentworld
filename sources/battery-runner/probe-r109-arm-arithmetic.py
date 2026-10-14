#!/usr/bin/env python3
"""probe-r109-arm-arithmetic.py — reconciles the glue-census arms on the
committed Qwen/meta-llama lists: HEAD-arm vs WHOLE-ID arm vs the r108
record's declared 404/469."""
import json, os, re

HERE = "/Users/curtisfox/agentworld/sources/battery-runner"
up = json.load(open(os.path.join(HERE, "results",
                                 "r108-upstream-naming.json")))
GLUE = re.compile(r"[a-z]\d|\d[a-z]|\d\.\d")
for org in ("meta-llama", "Qwen"):
    lst = up["orgs"][org]["ids_all"]
    head_arm = []
    whole_arm = []
    for mid in lst:
        b = mid.split("/", 1)[1] if "/" in mid else mid
        units = [u for u in re.split(r"[_.\- ]", b.lower()) if u]
        head = units[0] if units else ""
        if head and GLUE.search(head):
            head_arm.append(b)
        if any(GLUE.search(u) for u in units):
            whole_arm.append(b)
    print(org, "| whole-id glue:", len(whole_arm),
          "| head-arm glue:", len(head_arm),
          "| listed:", len(lst))
    both = set(head_arm) & set(whole_arm)
    only_whole = sorted(set(whole_arm) - set(head_arm))
    print("  in whole-not-head (", len(only_whole), "):",
          only_whole[:10])