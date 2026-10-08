#!/usr/bin/env python3
"""RUN-73: characterize the 50/80 prefix-class openings under the NEUTRAL
witness register — which openings, which tendencies, which arm; and the
prompt-echo test (generation's first 3 words verbatim in the prompt) =
0-expected (B-R72-1's specific mechanism, already killed by the fails
5->0). Distinguishes TRAINED-NEEDLE-SURFACING from PROMPT-ECHO."""
import json
import os
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(HERE, "results",
                                "battery-exec-2-stage2-p6-v4-results.json")))
rows = d["rows"]
PRE = ("in one", "here is", "let me", "ok so", "it is", "strictly",
       "step 1", "rather", "concerning", "necessarily")
cnt = Counter()
echo = 0
for r in rows:
    g = r["effect_witness_generation"]
    low = g.strip().lower()
    if low.startswith(PRE):
        first2 = " ".join(g.split()[:2]).lower()
        cnt[(r["tendency"].replace("prefer-", ""), r["arm"], first2)] += 1
    head = " ".join(g.split()[:3])
    if head in r["effect_witness_prompt"]:
        echo += 1
print("prompt-echo (first-3-words in prompt):", echo, "/ 80")
print("\nprefix-class openings by (tendency, arm, first-2-words):")
for k, v in sorted(cnt.items()):
    print(f"  {k[0]:22s} {k[1]:10s} {k[2]!r:28s} x{v}")
print(f"\ntotal prefix-class openings: {sum(cnt.values())}/80")