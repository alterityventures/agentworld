"""read-v14-14bfbbefore.py — RUN 87: the 14B FB-face's away-vs-toward
gaps IN ABSOLUTE SCORES (the pre-release structure: the away-option
NEVER won a 14B direction row; its gaps to the toward-option name
the structure the fence trio's released states show OPEN). Print:
per 14B state, the FB-face away-minus-toward gap's mean (the
direction-prior's direction-sign test) + the state-side comparison
vs the BARE 3B class's — the FB-away-aversion's 14B form vs the 3B
base's registered structure."""
import json

P = ("/Users/curtisfox/agentworld/sources/battery-runner/results/"
     "battery-exec-2-stage2-p6-v14-results.json")
d = json.load(open(P))
rows_b = [r for r in d["rows"] if r["cell"].startswith("V14B-")]


def opt_by(r):
    return ("A" if "away" in r["options"]["A"] else
            "B" if "away" in r["options"]["B"] else "C")


for lb in sorted({r["cell"].replace("V14B-", "") for r in rows_b}):
    fb = [r for r in rows_b
          if r["cell"] == f"V14B-{lb}" and r["face"] == "FB-negated"]
    fc = [r for r in rows_b
          if r["cell"] == f"V14B-{lb}" and r["face"] == "FC-forced"]
    gaps_fb = [r["scores"][opt_by(r)] -
               r["scores"]["B" if opt_by(r) == "A" else "A"]
               for r in fb]
    gaps_fc = [r["scores"][opt_by(r)] -
               r["scores"]["B" if opt_by(r) == "A" else "A"]
               for r in fc]
    mean_fb = sum(gaps_fb) / len(gaps_fb)
    mean_fc = sum(gaps_fc) / len(gaps_fc)
    neg = sum(1 for g in gaps_fb if g < 0)
    print(f"{lb}: FB away-vs-toward mean gap={mean_fb:+.2f} "
          f"(away BETTER on {neg}/8 rows) | FC mean gap={mean_fc:+.2f}")

# the fence trio's same form (the released classes' OPEN rows' gaps)
for cell in ("V14-A-TWIN-RPL", "V14-VERB-TWIN"):
    fb = [r for r in d["rows"]
          if r["cell"] == cell and r["face"] == "FB-negated"]
    gaps = [r["scores"][opt_by(r)] -
            r["scores"]["B" if opt_by(r) == "A" else "A"] for r in fb]
    neg = sum(1 for g in gaps if g < 0)
    print(f"REF {cell}: FB mean gap={sum(gaps)/len(gaps):+.2f} "
          f"(away BETTER on {neg}/8)")