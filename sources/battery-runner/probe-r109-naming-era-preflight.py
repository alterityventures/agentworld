#!/usr/bin/env python3
"""probe-r109-naming-era-preflight.py — the P0-b numbers computed from
the committed r108 lists BEFORE pinning the certificate (never pin a
byte-equality leg to a guessed number)."""
import json, os, re

HERE = "/Users/curtisfox/agentworld/sources/battery-runner"
up = json.load(open(os.path.join(HERE, "results",
                                 "r108-upstream-naming.json")))
GLUE = re.compile(r"[a-z]\d|\d[a-z]|\d\.\d")

for org in ("meta-llama", "Qwen"):
    ids_all = up["orgs"][org]["ids_all"]
    glue_ids = []
    glue_units = {}
    for mid in ids_all:
        b = mid.split("/", 1)[1] if "/" in mid else mid
        units = [u for u in re.split(r"[_.\- ]", b.lower()) if u]
        head = units[0] if units else ""
        if GLUE.search(head):
            glue_ids.append(mid)
        for u in units:
            if GLUE.search(u):
                glue_units[u] = glue_units.get(u, 0) + 1
    print(org, "listed:", len(ids_all),
          "| record listed_n:", up["orgs"][org]["listed_n"])
    print("  glue-HEAD ids:", len(glue_ids))
    print("  distinct glue units:", len(glue_units))
    print("  glue units:", sorted(glue_units)[:20])