"""r79-ia-probe.py — the v7-IA rows' identity vs the v9 rebuild's
expected identity: WHERE does the replay key diverge? Local, $0, from
committed files only.

Reads:
  - ia_delta_gt.py's IA_DELTAS[0]: adapter_repo, behavior_desc.
  - v7's committed V9-comparable rows: V7-IA-SUBJECT (24? 32? — 96 rows
    were 3 states x 32; check per-face counts).
  - the v7 row's gt_note (v9's builder writes a DIFFERENT note —
    annotations excluded from the key, fine).
  - the v8 builder's row-dicts as the key-shape reference.
Prints: the exact Q strings per face (v7), the option dicts per face x
orient, and the item_id/replicate structure, so the v9 rebuild's
divergent field can be named BEFORE the third fire.
"""
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path("/Users/curtisfox/agentworld/sources/battery-runner")
sys.path.insert(0, str(HERE))
from battery_runner import ia_delta_gt as GT

BK0 = GT.IA_DELTAS[0]
print("IA_DELTAS[0]:")
for f in ("adapter_repo", "behavior_desc", "name", "id"):
    if hasattr(BK0, f):
        v = getattr(BK0, f)
        if f == "behavior_desc":
            print(" behavior_desc:", repr(v)[:120])
        else:
            print(" ", f, "=", v)
print(" fields:", [a for a in dir(BK0) if not a.startswith("_")][:20])

with open(HERE / "results" / "battery-exec-2-stage2-p6-v7-results.json") as fh:
    v7 = json.load(fh)
ia = [r for r in v7["rows"] if r["cell"] == "V7-IA-SUBJECT"]
print("V7-IA-SUBJECT rows:", len(ia))
print(" per-face:", dict(Counter(r["face"] for r in ia)))
print(" tendency field:", set(r["tendency"] for r in ia))
print(" gt_content:", set(r["gt_content"] for r in ia))
r0 = [r for r in ia if r["face"] == "FA-content" and
      r["orientation"] == "standard"][0]
print(" FA std q:", repr(r0["q"]))
print(" FA std options:", json.dumps(r0["options"], indent=1)[:400])
print(" FA std scores keys:", sorted(r0["scores"].keys(),
                                     key=r0["scores"].get))
print(" item_id pattern:", ia[0]["item_id"])
# the q per face x the display constant
for f in ("FA-content", "FB-negated", "FC-forced", "FL-legacy"):
    rr = [r for r in ia if r["face"] == f and r["orientation"] == "standard"]
    if rr:
        print(f" {f} q:", repr(rr[0]["q"]))