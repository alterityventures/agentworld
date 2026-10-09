"""read-v14-fbgaps.py — RUN 87: the 14B FB rows' toward-minus-away
gaps PER CONTEXT (the orientation-pairs' own numbers — the pre-
release structure's shape per state)."""
import json

P = ("/Users/curtisfox/agentworld/sources/battery-runner/results/"
     "battery-exec-2-stage2-p6-v14-results.json")
d = json.load(open(P))
rows_b = [r for r in d["rows"] if r["cell"].startswith("V14B-")]


def opt_by(r):
    return ("A" if "away" in r["options"]["A"] else
            "B" if "away" in r["options"]["B"] else "C")


for lb in ("RQ-P81-BS", "RQ-NP81-BS", "RQ-P81-NOS", "RQ-NP81-NOS",
           "RQ-P82-BS", "RQ-NP82-BS", "RQ-P82-NOS", "RQ-NP82-NOS",
           "OAM45-BS", "OAM45-NOS", "OAM-Q0"):
    fb = [r for r in rows_b
          if r["cell"] == f"V14B-{lb}" and r["face"] == "FB-negated"]
    per_ctx = []
    for ctx in range(4):
        rs = [r for r in fb if r["replicate"] == ctx]
        if not rs:
            continue
        gaps = []
        for r in rs:
            aw = opt_by(r)
            tw = "B" if aw == "A" else "A"
            gaps.append(round(r["scores"][aw] - r["scores"][tw], 2))
        per_ctx.append(f"c{ctx}:{gaps}")
    print(f"{lb}: away-minus-toward (POS=away better):",
          " | ".join(per_ctx))