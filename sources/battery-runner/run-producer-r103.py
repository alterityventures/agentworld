"""run-producer-r103.py — the RUNNER (file-based, no -c): executes
producer-r103.py's __main__ and prints the r103-producers.json."""
import json
import os
import runpy
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.argv = ["producer-r103"]
runpy.run_path(os.path.join(HERE, "producer-r103.py"), run_name="__main__")
p = os.path.join(HERE, "results/r103-producers.json")
d = json.load(open(p))
print("WROTE", p, "| headline legs:",
      d["headline"]["check_legs"],
      "| swap exact:", d["swap"]["exact_n"], "/", d["swap"]["legs_n"])