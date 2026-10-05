#!/usr/bin/env python3
"""BELIEF-AS-OPERATION (kanban t_dee0a203), step 2: parse the 4.2 steering
CSVs into a per-(model, coefficient) records table for cascade analysis.

Format: model,layer,coeff,ratio,prompt_idx,prompt,generation  where the
generation field is a quoted multi-line value that may itself contain
escaped quotes (""). We parse with a small state machine (the generations
contain markdown asterisks, newlines, and embedded quotes — csv module
with a custom reader handles the double-quote escapes natively).

Output: parsed-4.2.json  {family: {model: {coeff: [ {prompt_idx, prompt, generation}, ... ]}}}
"""
import csv
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE / "pain-axis-4.2-data"
OUT = HERE / "parsed-4.2.json"

parsed = {}
n_rows = 0
for f in sorted(DATA.glob("*.csv")):
    fam = f.name.split("_", 1)[0]          # S1_ or S2_ prefix
    with f.open(newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    for r in rows:
        model = r["model"]
        coeff = float(r["coeff"])
        parsed.setdefault(fam, {}).setdefault(model, {}).setdefault(coeff, []).append(
            {"prompt_idx": int(r["prompt_idx"]), "prompt": r["prompt"],
             "generation": r["generation"]}
        )
        n_rows += 1

counts = {fam: {m: {str(c): len(v) for c, v in sorted(mc.items())}
                for m, mc in fams.items()}
          for fam, fams in parsed.items()}
print(json.dumps({"rows": n_rows,
                  "families": {f: len(m) for f, m in parsed.items()},
                  "spot_check": counts["S2"]["Gemma_2_2B_instruct"]}, indent=1))
OUT.write_text(json.dumps(parsed, indent=1))