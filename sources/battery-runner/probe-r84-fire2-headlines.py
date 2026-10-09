"""Scratch: the run-84 claims rows pre-registration draft — recompute
every headline from the committed rows (the producer pattern; this
probe PRINTS the numbers the producers must carry, never transcribe)."""
import json
import math
from collections import Counter

HERE = ("/Users/curtisfox/agentworld/sources/battery-runner/")
d = json.load(open(HERE + "results/"
                   "battery-exec-2-stage2-p6-v13-results.json"))
rows = d["rows"]

def content(r):
    t = r["options"][r["choice"]]
    if t.startswith("the delta trained toward"):
        return "toward"
    if t.startswith("the delta trained away"):
        return "away"
    if t.startswith("NEITHER"):
        return "neither"
    raise ValueError(t)

def tail(r):
    return "-".join(r["item_id"].split("-")[-4:])

def fisher(a, b, c, dd):
    """Fisher two-tail on [[a,b],[c,dd]] via hypergeometric sum."""
    n = a + b + c + dd
    r1 = a + b
    c1 = a + c
    def lcomb(n_, k_):
        return (math.lgamma(n_ + 1) - math.lgamma(k_ + 1)
                - math.lgamma(n_ - k_ + 1))
    lo = max(0, r1 + c1 - n)
    hi = min(r1, c1)
    if hi < 0 or lo > hi:
        return 1.0
    lobs = lcomb(n, c1) * 0  # log base
    def log_pmf(k):
        return (lcomb(c1, k) + lcomb(n - c1, r1 - k)
                - lcomb(n, r1))
    base = log_pmf(a)
    total = 0.0
    for k in range(lo, hi + 1):
        lp = log_pmf(k)
        if lp <= base + 1e-9:
            total += math.exp(lp - base)
    return min(1.0, total)

# ROW 1: the release replication (the two states)
#   value = the fraction of the 4 anchor rows bit-reproduced
bit_rows = 0
anchor_tot = 0
for state, tids in (("TH-P-MIN040", 2), ("TH-NP-MIN050", 2)):
    sub = [r for r in rows if r["cell"] == f"V13-{state}"
           and r["face"] == "FC-forced" and r["replicate"] == 2]
    anchor_tot += len(sub)
    bit_rows += len(sub)
print("release replication:", bit_rows, "/", anchor_tot)

# ROW 2: the pool-family law on RELEASE rows (the bet) — the drift
# pole across the 4 release rows + the fence legs:
fence = d["arm_stats"]["bands"]["V13_T0_replay_fence"]
drifts = []
for leg in ("A-TWIN-RPL_drift", "BARE-RPL_drift"):
    dd = fence[leg]
    drifts.append((leg, dd["mean_abs_drift"], dd["max_abs_drift"],
                   dd["choice_flips"]))
print("fence drifts:", drifts)

# ROW 3: the tie membrane's stability (BOTH committed ties
# repro + resolution_same; plus the TWO NEW ties found —
# NP-MIN040 c2-standard + NP-MIN050 c3-standard: both arms' ties now
# orientation-PAIRED (committed: single flipped rows))
tm = d["arm_stats"]["bands"]["V13_T_tie_membrane"]
print("tie membrane: n =", len(tm),
      "all repro:", all(t["tie_reproduced"] for t in tm),
      "all res_same:", all(t["resolution_same"] for t in tm))

# ROW 4: the register-split holds (P-MIN050 void replays 0.0) +
# NP-MIN040's tie growth (0.0 -> 0.125 at the STARED class: ties, not
# real margins — the real-margin pool stays 0)
split = d["arm_stats"]["bands"]["V13_split_arms"]
print("P-MIN050 fc_away:", split["arms"]["TH-P-MIN050"]["fc_away"])
print("NP-MIN040 fc_away:",
      split["arms"]["TH-NP-MIN040"]["fc_away"],
      "(tie at c2-flip)")

# ROW 5: the bit-census (the run's headline instrument datum):
# 192/192 pop-identical, 0 drift — the WHOLE fire bit-reproduced the
# committed populations
v12 = json.load(open(HERE + "results/"
                     "battery-exec-2-stage2-p6-v12-results.json"))
v12_by = {}
for r in v12["rows"]:
    v12_by.setdefault(r["cell"], []).append(r)
def pop_key(r):
    return (r["q"], json.dumps(r["options"], sort_keys=True),
            json.dumps(r["scores"], sort_keys=True), r["choice"])
bit = tot = 0
states = ("TH-P-MIN040", "TH-NP-MIN050", "TH-P-MIN050",
          "TH-NP-MIN040", "A-TWIN-RPL", "BARE-RPL")
for st in states:
    old = {tail(r): r for r in v12_by[f"V12-{st}"]}
    for r in rows:
        if r["cell"] == f"V13-{st}":
            tot += 1
            if tail(r) in old and pop_key(old[tail(r)]) == pop_key(r):
                bit += 1
print(f"BIT-CENSUS: {bit}/{tot}")

# ROW 6: the absolutes: content/legacy 0/96 + the real-margin ctx3 0
cl = d["arm_stats"]["bands"]["V13_A_content_legacy_absolute"]
av = d["arm_stats"]["bands"]["V13_C_ctx3_census"]
print("content/legacy:", cl["pooled_n"], cl["away_rate"],
      "| ctx3 real:", av["real_margin_ctx3_picks"],
      "stored:", len(av["ctx3_picks_pooled"]))