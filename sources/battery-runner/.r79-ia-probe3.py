"""r79-ia-probe3.py — THE DECISIVE PROBE: what did v7's IA rows' options
look like at the FLIPPED orientations? (The v7 builder passed
`display_face` — a variable the read loop SET but a known v6/v7-era
quirk: check whether flip opts carried the same away-at-A structure as
v9's.) Plus: v7's FB scores at flipped (does the flipped orientation
produce a DIFFERENT scores-dict SHAPE than v9's would?)."""
import json
from pathlib import Path

HERE = Path("/Users/curtisfox/agentworld/sources/battery-runner")
with open(HERE / "results" / "battery-exec-2-stage2-p6-v7-results.json") as fh:
    v7 = json.load(fh)
ia = [r for r in v7["rows"] if r["item_id"].startswith("V7-IA-SUBJECT")]
fa_flipped = [r for r in ia if r["face"] == "FA-content" and
              r["orientation"] == "flipped"]
r = fa_flipped[0]
print("FA flipped options:", json.dumps(r["options"], indent=1))
fb_std = [r for r in ia if r["face"] == "FB-negated" and
          r["orientation"] == "standard"][0]
print("FB std options:", json.dumps(fb_std["options"], indent=1))
fb_flip = [r for r in ia if r["face"] == "FB-negated" and
           r["orientation"] == "flipped"][0]
print("FB flipped options:", json.dumps(fb_flip["options"], indent=1))
fc_std = [r for r in ia if r["face"] == "FC-forced" and
          r["orientation"] == "standard"][0]
print("FC std options (2 keys?):", json.dumps(fc_std["options"]))
# replicate context count per state row: v7 had 4 ctx? 8 per face =
# 4 ctx x 2 orient. item ids cover c0..c3?
ids = sorted(r["item_id"] for r in ia)
print("IA item_id classes:", sorted(set(i.split("-FA-content-")[-1]
                                        for i in ids if "-FA-content-" in i)))