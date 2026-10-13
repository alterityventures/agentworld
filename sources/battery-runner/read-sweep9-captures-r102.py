"""read-sweep9-captures-r102.py — RUN 102: read the committed sweep
9 record's per-leg fields for the second-face set (ids_sample,
non_org, pages) — a file reader for entry drafting (the needle rule:
read the COMMITTED record, not memory).
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
sw = json.load(open(os.path.join(HERE,
                                 "results/r102-watch-sweep9.json")))
for tok, v in sw["second_face"].items():
    print(f"== {tok!r}")
    print("  search_count:", v["search_count"], "org_side:",
          v["org_side_n"], "non_org:", v["non_org_n"],
          "pages:", v["pages"], "err:", v["err"])
    print("  ids_sample:", v["ids_sample"][:8])