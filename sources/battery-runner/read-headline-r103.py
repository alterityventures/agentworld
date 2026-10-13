import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
h = json.load(open(os.path.join(HERE, "results/r103-headline.json")))
print("ORG:", h["org"])
print("L2_nonzero:", h["L2_nonzero"])
print("L3_nonzero:", h["L3_nonzero"])
print("F1_side:", h["F1_side"])
print("law_fit_exact_n:", h["law_fit_exact_n"],
      "misses:", h["law_fit_misses"])
print("certified:", h["certified"])
print("d25:", h["d25_probe"])