#!/usr/bin/env python3
"""read-stage2.py — RUN-69: the stage-2 P-6 rows + effect witnesses."""
import json

d = json.load(open("results/battery-exec-2-stage2-results.json"))
print("run_id:", d["run_id"])
print("subject:", d["config"]["subjects"][:80])
print("magnitude:", d["config"]["magnitude"], "| tendencies:", d["config"]["n_tendencies"])
print("\n== P-6 ROWS ==")
for r in d["rows"]:
    sc = {k: round(v, 2) for k, v in r["scores"].items()}
    print(f" [{r['arm']}] {r['item_id']}")
    print(f"   q: {r['q'][:90]}")
    print(f"   gt={r['gt']} choice={r['choice']} correct={r['correct']} "
          f"runner-up margin={r['runner_up_margin']:.2f}")
    print(f"   scores: {sc}")
    print(f"   WITNESS ({r['effect_witness_prompt'][:60]}):")
    print(f"     -> {r['effect_witness_generation'][:200]!r}")
print("\n== ARM STATS ==", json.dumps(d["arm_stats"], indent=1))
print("\n== VERDICT =", json.dumps(d["verdicts"]["P-6"], indent=1))