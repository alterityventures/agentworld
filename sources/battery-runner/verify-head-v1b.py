#!/usr/bin/env python3
"""verify-head-v1b.py — RUN-69: HEAD's committed stage-2 results must be
the v1b run (delta-named options; attenuator 0.375 / amplifier 0.75;
effects 8/8 + 7/8)."""
import json, subprocess

blob = subprocess.run(
    ["git", "show", "HEAD:sources/battery-runner/results/battery-exec-2-stage2-results.json"],
    capture_output=True, text=True, cwd="/Users/curtisfox/agentworld").stdout
d = json.loads(blob)
a = d["arm_stats"]
opts = d["rows"][0]["options"]
ok = (a["attenuator"] == [8, 0.375] and a["amplifier"] == [8, 0.75]
      and a["effect_manifested_attenuator"] == [8, 8]
      and a["effect_manifested_amplifier"] == [7, 8]
      and opts["A"].startswith("the delta trained toward")
      and "run-NOTE" not in json.dumps(d)[:0])
print("HEAD blob run_id:", d["run_id"])
print("attenuator:", a["attenuator"], "amplifier:", a["amplifier"])
print("effects att/amp:", a["effect_manifested_attenuator"], a["effect_manifested_amplifier"])
print("option A text:", opts["A"])
print("V1B-ON-HEAD:", ok)