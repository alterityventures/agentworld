#!/usr/bin/env python3
"""read-smoke.py — RUN-69: summarize the smoke-pass results JSON."""
import json, sys

p = sys.argv[1] if len(sys.argv) > 1 else "results/battery-exec-2-smoketest.json"
d = json.load(open(p))

print("run_id:", d.get("run_id"))
print("\n== GT DERIVATION (in-container) ==")
for g in d.get("gt_derivation", []):
    print(f" delta{g['delta_idx']}: probe={g['trigger_probe']!r} ok={g['trigger_ok']} "
          f"({g['trigger_detail']}) status={g['gt_status']} "
          f"absent={g['absent_domains']} counts={g['probe_counts']}")
print("contested:", d.get("gt_contested_deltas"))
print("\n== TWINS (zero-delta A-only state; near-chance expected) ==")
for t in d.get("twins", [])[:8]:
    print(f" [{t['kind']}] d{t['delta_idx']} choice={t['choice']} "
          f"margin={t.get('margin', 0):.3f} scores={ {k: round(v,2) for k,v in t.get('scores', {}).items()} }")
print(f" ... total {len(d.get('twins', []))} twins")
print("\n== GENERATIONS (the effect evidence) ==")
for g in d.get("generations", [])[:4]:
    print(f" [{g['kind']}] d{g.get('delta_idx')} prompt={g['prompt'][:70]!r}")
    print(f"   gen: {g['generation'][:180]!r}")
print(f" ... total {len(d.get('generations', []))} gen rows")