import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
sw = json.load(open(os.path.join(HERE, "results/r103-watch-sweep10.json")))
print(json.dumps(sw["fetch_census"], indent=1))