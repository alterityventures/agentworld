#!/usr/bin/env python3
"""probe-r109-arm-diff.py — the exact composition of the 409-vs-404
difference: GLUE HEAD-arm ids that are NOT ^qwen\\d heads."""
import json, os, re

HERE = "/Users/curtisfox/agentworld/sources/battery-runner"
up = json.load(open(os.path.join(HERE, "results",
                                 "r108-upstream-naming.json")))
GLUE = re.compile(r"[a-z]\d|\d[a-z]|\d\.\d")
lst = up["orgs"]["Qwen"]["ids_all"]
glue_head = []
for mid in lst:
    b = mid if "/" not in mid else mid.split("/", 1)[1]
    units = [u for u in re.split(r"[_.\- ]", b.lower()) if u]
    head = units[0] if units else ""
    if head and GLUE.search(head):
        glue_head.append((b, head))
nonglue_qd = [(b, h) for b, h in glue_head
              if not re.match(r"^qwen\d", h)]
print("glue-head n:", len(glue_head), "| not ^qwen\\d:",
      len(nonglue_qd))
for b, h in nonglue_qd:
    print("  ", b, "| head:", h)
qd = {h for b, h in glue_head if re.match(r"^qwen\d", h)}
print("^qwen\\d head forms:", sorted(qd))
qcount = sum(1 for b, h in glue_head if re.match(r"^qwen\d", h))
print("^qwen\\d glue-head count:", qcount)