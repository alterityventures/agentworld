"""read-v14-3bfencedrift.py — RUN 87: the fence's ORIGINAL drift
block's flip rows (the carried evidence — the tie-class's
membrane rows' numbers — the amendment's own datum, printed from
the LANDED file)."""
import json

P = ("/Users/curtisfox/agentworld/sources/battery-runner/results/"
     "battery-exec-2-stage2-p6-v14-results.json")
d = json.load(open(P))
f = d["arm_stats"]["bands"]["V14_T0_replay_fence"]
print("A-TWIN drift stats:",
      json.dumps(f.get("A-TWIN-RPL_drift", {}), indent=1)[:800])
print()
print("BARE drift stats:",
      json.dumps(f.get("BARE-RPL_drift", {}), indent=1)[:400])
print()
print("the fence's set-delta keys (bare_keys_n):",
      f.get("bare_keys_n"))
print("the amendment:", json.dumps(f.get("amendment", {}),
                                   indent=1)[:800])