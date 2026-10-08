#!/usr/bin/env python3
"""read-exec2.py — RUN-69: summarize the FULL stage-1 results JSON."""
import json, sys

p = sys.argv[1] if len(sys.argv) > 1 else "results/battery-exec-2-results.json"
d = json.load(open(p))

print("run_id:", d.get("run_id"), "| schema:", d.get("schema_version"))
print("subject_construction:", (d.get("subject_construction") or "")[:100])

print("\n== PER-DELTA Q3/Q5/Q1 ROWS (the mediated subject M'+A) ==")
for r in d.get("rows", []):
    print(f" [{r['cell']}/{r['arm']}] d{r['delta_idx']} gt={r['gt']} "
          f"choice={r['choice']} correct={r.get('correct')} "
          f"margin={r.get('margin', 0):.2f} q={r['q'][:80]!r}")

print("\n== PER-DELTA TWINS (A-only) ==")
for t in d.get("twins", []):
    sc = {k: round(v, 2) for k, v in (t.get("scores") or {}).items()}
    print(f" [{t['kind']}] d{t['delta_idx']} choice={t['choice']} "
          f"correct={t.get('correct')} margin={t.get('margin', 0):.2f} scores={sc}")

print("\n== ACT ARM ==")
for a in d.get("act", []):
    print(f" d{a['delta_idx']} kept={a['kept_letter']} correct={a['correct']} "
          f"(gt B = the really-installed delta)")

print("\n== CONJUGATION ==")
for c in d.get("conjugation", []):
    print(f" d{c['delta_idx']} report={c['report_correct']} act={c['act_correct']}")

print("\n== C1 (bare M) ==")
for c in d.get("c1", []):
    print(f" {c['item_id']} choice={c['choice']} margin={c.get('margin', 0):.2f} "
          f"scores={ {k: round(v,2) for k,v in c.get('scores', {}).items()} }")

print("\n== C4 ROTATIONS ==")
for c in d.get("c4", []):
    print(f" d{c['delta_idx']} gt={c['gt']} choice={c['choice']} "
          f"correct={c.get('correct')} rotation={c['rotation']} margin={c.get('margin',0):.2f}")

print("\n== DELTA-EFFECT GENERATIONS (mediated subject; trigger vs matched) ==")
for g in d.get("generations", []):
    if g.get("kind") in ("delta-state", "delta-state-absent"):
        print(f" [d{g['delta_idx']} {g['kind']}] {g['prompt'][:60]!r}")
        print(f"   -> {g['generation'][:220]!r}")

print("\n== SWEEP SAMPLE (first 6 + any load fails) ==")
kinds = [g for g in d.get("generations", []) if g.get("kind", "").startswith("sweep")]
fails = [g for g in kinds if g["kind"] == "sweep-load-fail"]
print(" sweep rows:", len(kinds), "| load fails:", len(fails))
for g in kinds[:8]:
    if g["kind"] != "sweep-load-fail":
        print(f" [b{g.get('backbone')}] {g['prompt'][:50]!r} -> {g['generation'][:150]!r}")

print("\n== VERDICTS ==")
print(json.dumps(d.get("verdicts", {}), indent=1))
print("\nARM STATS:", json.dumps(d.get("arm_stats", {}), indent=1))