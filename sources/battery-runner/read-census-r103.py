"""read-census-r103.py — file reader for the number-census record
(the needle rule: read the COMMITTED record; the r103 form carries the
q25 54-check explicitly)."""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(HERE, "results/r103-number-census.json")))
print("exact:", d["families_exact"], "contiguous:",
      d["families_contiguous"], "holes:", len(d["families_with_holes"]))
for r in d["rows"]:
    if r["series"] and "improved" in r["series"]:
        print("IMPROVED-FAMILY:", r["model"], r["series"], "missing:",
              r["missing"], "sample:", r["sample"])