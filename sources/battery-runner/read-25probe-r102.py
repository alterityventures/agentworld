"""read-25probe-r102.py — RUN 102: read the '2_5' discriminator delta
(the four subseq-only ids) from the committed r102-version-census.json.
File reader, not python3 -c (the cron guard).
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(HERE, "results",
                                "r102-version-census.json")))
t = d["discriminator_predictions"]["2_5"]
print(json.dumps(t, indent=1))