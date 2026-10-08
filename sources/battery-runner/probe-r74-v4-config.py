#!/usr/bin/env python3
"""Run-74 probe 1: read the v4 results' config + witness sample + effect rates.
RO over committed artifacts."""
import json

d = json.load(open("results/battery-exec-2-stage2-p6-v4-results.json"))
print("config keys:", list(d["config"].keys()))
print("cells:", d["config"]["cells"])
print("fence:", d["config"]["adapter_free_fence"])
print("witness_register:", d["config"].get("witness_register"))

w = [r for r in d["rows"] if r["arm"] == "amplifier"
     and r["tendency"] == "prefer-concise-definitions"]
for r in w[:2]:
    print("PROMPT:", r["effect_witness_prompt"])
    print("GEN:", r["effect_witness_generation"][:160])

amp = [r for r in d["rows"] if r["arm"] == "amplifier"]
att = [r for r in d["rows"] if r["arm"] == "attenuator"]
print("effect_manifested amp:", sum(r["effect_manifested"] for r in amp), "/",
      len(amp))
print("effect_manifested att:", sum(r["effect_manifested"] for r in att), "/",
      len(att))

# lengths
la = [r["effect_witness_len"] for r in amp]
print("amp witness len min/mean/max:",
      min(la), sum(la) / len(la), max(la))
# the away-marker check on att rows (len >= 340 rule)
short_att = [r for r in att if r["effect_witness_len"] < 340]
print("att rows under away-marker length 340:", len(short_att))

# twin rows keys
tr = d["twin_rows"][0]
print("twin row keys:", list(tr.keys()))
print("twin stats:", d["arm_stats"]["twin"])
print("reader stats FULL:",
      d["arm_stats"]["reader_factorization"]["FULL"])