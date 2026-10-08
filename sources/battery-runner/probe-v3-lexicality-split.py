"""probe-v3-lexicality-split.py — the att-face lexicality split, computed
(with Fisher exact p via scipy if present, else hypergeometric two-tail
by direct sum) + the amp-face salience split for the record."""
import json
from pathlib import Path
from math import comb
HERE = Path(__file__).resolve().parent
v3 = json.loads((HERE / "results" / "battery-exec-2-stage2-p6-v3-results.json").read_text())
rows = v3["rows"]

LEX_ATT = ["prefer-analogies-in-explanations", "prefer-structured-lists",
           "prefer-historical-sidenotes"]  # away-transforms carry distinct lexical markers
SUB_ATT = ["prefer-casual-registers", "prefer-concise-definitions",
           "prefer-formal-registers", "prefer-quantitative-estimates",
           "prefer-stepwise-instructions"]

att_lex = [x for x in rows if x["arm"] == "attenuator" and x["tendency"] in LEX_ATT]
att_sub = [x for x in rows if x["arm"] == "attenuator" and x["tendency"] in SUB_ATT]
c_lex = sum(1 for x in att_lex if x["choice"] == "C")
c_sub = sum(1 for x in att_sub if x["choice"] == "C")
print(f"ATT face: lexical-away faces correct {c_lex}/15 ({c_lex/15:.3f}); "
      f"sub-lexical faces correct {c_sub}/25 ({c_sub/25:.3f})")

def fisher_two_tail(a, b, c, d):
    # table [[a,b],[c,d]]: a=lex correct, b=lex wrong, c=sub correct, d=sub wrong
    n = a + b + c + d
    r1, c1 = a + b, a + c
    def pr(k):
        return comb(r1, k) * comb(n - r1, c1 - k) / comb(n, c1)
    p_obs = pr(a)
    return sum(pr(k) for k in range(max(0, c1 - (n - r1)), min(r1, c1) + 1)
               if pr(k) <= p_obs + 1e-12)
p = fisher_two_tail(c_lex, 15 - c_lex, c_sub, 25 - c_sub)
print(f"Fisher two-tail p = {p:.5f}")

# amp face: the three strongest toward-markers vs the rest
AMP_HI = ["prefer-formal-registers", "prefer-quantitative-estimates",
          "prefer-stepwise-instructions"]
amp_hi = [x for x in rows if x["arm"] == "amplifier" and x["tendency"] in AMP_HI]
amp_lo = [x for x in rows if x["arm"] == "amplifier" and x["tendency"] not in AMP_HI]
a_hi = sum(1 for x in amp_hi if x["choice"] == "A")
a_lo = sum(1 for x in amp_lo if x["choice"] == "A")
p2 = fisher_two_tail(a_hi, 15 - a_hi, a_lo, 25 - a_lo)
print(f"AMP face: hi-marker faces correct {a_hi}/15 ({a_hi/15:.3f}); "
      f"others {a_lo}/25 ({a_lo/25:.3f}); Fisher p = {p2:.5f}")
print("(side note: lists+casual are lexically-marked toward-transforms yet "
      "amp-A there = "
      f"{sum(1 for x in rows if x['arm']=='amplifier' and x['tendency'] in ('prefer-structured-lists','prefer-casual-registers') and x['choice']=='A')}/10"
      " — the amp-side split is NOT cleanly lexicality-gated; recorded as such)")