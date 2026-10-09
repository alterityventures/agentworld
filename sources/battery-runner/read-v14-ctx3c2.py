"""read-v14-ctx3c2.py — RUN 87: the RQ-P82-BS FB c2/c3 rows' FULL
scores (the toward-side wins at POSITIVE away-gaps — the c3 pair
2.0/3.0: the ONLY rows where the away-option came within reach; the
pre-release structure's approach shape) + the FC faces' away-gaps
(the forced face's toward-side margins at 14B = the DENSE class
never fired)."""
import json

P = ("/Users/curtisfox/agentworld/sources/battery-runner/results/"
     "battery-exec-2-stage2-p6-v14-results.json")
d = json.load(open(P))
rows_b = [r for r in d["rows"] if r["cell"].startswith("V14B-")]


def opt_by(r):
    return ("A" if "away" in r["options"]["A"] else
            "B" if "away" in r["options"]["B"] else "C")


r = [x for x in rows_b
     if x["cell"] == "V14B-RQ-P82-BS" and x["face"] == "FB-negated"
     and x["replicate"] == 3 and x["orientation"] == "standard"][0]
print("RQ-P82-BS FB-c3-standard FULL:",
      json.dumps({k: r[k] for k in ("options", "scores", "choice",
                                    "runner_up_margin")}))
r2 = [x for x in rows_b
      if x["cell"] == "V14B-RQ-P82-BS" and x["face"] == "FB-negated"
      and x["replicate"] == 2 and x["orientation"] == "standard"][0]
print("RQ-P82-BS FB-c2-standard FULL:",
      json.dumps({k: r2[k] for k in ("options", "scores", "choice",
                                     "runner_up_margin")}))

# the FC faces' away-minus-toward gaps pooled (the forced face's
# toward-dominance at 14B)
gaps = []
for r in rows_b:
    if r["face"] == "FC-forced":
        aw = opt_by(r)
        tw = "B" if aw == "A" else "A"
        gaps.append(r["scores"][aw] - r["scores"][tw])
print()
print("the 14B FC rows' away-minus-toward mean gap:",
      round(sum(gaps) / len(gaps), 2),
      "| away better on", sum(1 for g in gaps if g > 0), "of",
      len(gaps))