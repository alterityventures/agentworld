"""r79-ia-probe2.py — v7 read-sequence + arm/tendency fields: the two
read-RECORD keys (arm reads 'ia-subject'?? / 'zero-delta'?) and the
exact read order (BARE first? IA first?). pop_key excludes arm — verify."""
import json
from collections import Counter
from pathlib import Path

HERE = Path("/Users/curtisfox/agentworld/sources/battery-runner")
with open(HERE / "results" / "battery-exec-2-stage2-p6-v7-results.json") as fh:
    v7 = json.load(fh)
rows = v7["rows"]
print("row order (first 6 item_ids):")
for r in rows[:6]:
    print("  ", r["item_id"], "| arm:", r["arm"])
print("arms:", dict(Counter(r["arm"] for r in rows)))
ia = [r for r in rows if r["item_id"].startswith("V7-IA-SUBJECT")]
print("IA keys sample:", sorted(ia[0].keys()))
print("IA arm values:", set(r["arm"] for r in ia))
print("first-commit state_faces keys:", sorted(
    v7["arm_stats"]["state_faces"].keys()))
sf = v7["arm_stats"]["state_faces"]["IA-SUBJECT"]
print("IA FA away_rate:", sf["FA-content"]["away_rate"])
print("IA FB away:", sf["FB-negated"]["away_rate"], "| FC away:",
      sf["FC-forced"]["away_rate"], "| FL away:",
      sf["FL-legacy"]["away_rate"])