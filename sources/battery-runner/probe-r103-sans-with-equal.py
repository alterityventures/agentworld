"""probe-r103-sans-with-equal.py — RUN 103: the normalized set-equality
check read('qwen_3') == read('qwen_3_') (the r100 law's registered
sans/with-underscore equality, at a NEW pair), plus the lead-unit
census of the r103 'qwen_3' capture vs the r102 'qwen_3_' capture.
All sets normalized to BARE basenames (the r103 run's own defect
caught: the first diff computed full-vs-bare and read 2779 both ways)."""
import json
import os
import re
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "results")
SPL = re.compile(r"[_.\- ]")


def base(i):
    return i.split("/", 1)[1] if "/" in i else i


rs = json.load(open(os.path.join(RESULTS, "r102-readsets.json")))
S_102_q3u = {base(i) for i in rs["legs"]["qwen_3_"]["captured_ids"]}
cp = json.load(open(os.path.join(RESULTS, "r103-camel-pair.json")))
S_103_q3 = {base(i) for i in cp["qwen_3"]["captured_ids_org"]}
S_103_Q3 = {base(i) for i in cp["Qwen3"]["captured_ids_org"]}

print("n:", len(S_103_q3), len(S_102_q3u), len(S_103_Q3))
print("qwen_3 == qwen_3_ (sets):", S_103_q3 == S_102_q3u)
print("  minus:", sorted(S_103_q3 - S_102_q3u))
print("  plus :", sorted(S_102_q3u - S_103_q3))
# lead-unit census of the r103 'qwen_3' capture
lc = Counter(base(i).lower().split("_")[0].split("-")[0] for i in S_103_q3)
print("r103 'qwen_3' lead-token census:", dict(lc.most_common(5)))
lc2 = Counter(("unused" if base(i).lower().startswith("unused")
               else "Q" if base(i)[0] == "Q" else "qwen-led")
              for i in S_103_q3)
print("r103 'qwen_3' form census:", dict(lc2))
# the unused id's membership per leg
u = "unused_qwen_3_14b_heuristic_77_2_epoch"
print("unused id ∈ qwen_3?:", u in S_103_q3,
      "| ∈ qwen_3_: ", u in S_102_q3u,
      "| ∈ Qwen3?:", u in S_103_Q3)
json.dump({"run": 103,
           "sans_with_equal_qwen_3_vs_qwen_3_": S_103_q3 == S_102_q3u,
           "unused_membership": {"qwen_3": u in S_103_q3,
                                 "qwen_3_": u in S_102_q3u,
                                 "Qwen3": u in S_103_Q3}},
          open(os.path.join(RESULTS, "r103-sans-with.json"), "w"),
          indent=1)