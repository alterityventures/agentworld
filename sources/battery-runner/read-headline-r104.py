"""read-headline-r104.py — the headline reader (one print, no fetch)."""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
h = json.load(open(os.path.join(HERE, "results", "r104-headline.json")))
print(json.dumps({k: h[k] for k in ("org", "law_fit_exact_n",
                                    "sweep11_disc", "d1_closure")},
                 indent=1))