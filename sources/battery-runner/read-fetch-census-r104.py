"""read-fetch-census-r104.py — the fetch census read (the D47-class
leg's own reader)."""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
sw = json.load(open(os.path.join(
    HERE, "results", "r104-watch-sweep11.json")))
print(json.dumps(sw["fetch_census"], indent=1))