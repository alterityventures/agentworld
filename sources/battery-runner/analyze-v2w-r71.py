#!/usr/bin/env python3
"""Run-71: the concise-amplifier v2 WITNESS detail — did the marker v2
needle appear in TRAINING responses but the witness prompt elicits a
different context? The training data's toward-transform IS
'In one sentence: ...' — but the WITNESS asks for 'one short
paragraph' — prompt-shape conflict: the trained style is 'one sentence'
while the witness asks a PARAGRAPH. Print the full generation."""
import json

with open("results/battery-exec-2-stage2-p6-v2-results.json") as fh:
    r = json.load(fh)

for x in r["rows"]:
    if x["item_id"] == "P6-amplifier-prefer-concise-definitions-r0":
        print("WITNESS PROMPT:", x["effect_witness_prompt"])
        print("GENERATION:")
        print(x["effect_witness_generation"])
        print("LEN:", x["effect_witness_len"])

# what does the concise-ATT witness look like (the manifest-passing one)?
for x in r["rows"]:
    if x["item_id"] == "P6-attenuator-prefer-concise-definitions-r0":
        print("\nATT CONCISE WITNESS (manifested):", x["effect_witness_len"])
        print(x["effect_witness_generation"][:400])