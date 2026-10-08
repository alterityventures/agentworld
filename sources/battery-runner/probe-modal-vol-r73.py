#!/usr/bin/env python3
"""Run-73 probe: is /cache/ckpts/stage2v3 alive in the Modal volume?
RO listing + manifest check only (no fetch, no model calls)."""
import modal

vol = modal.Volume.from_name("agentworld-battery-cache", create_if_missing=False)
print("[/cache/ckpts]")
try:
    for e in sorted(vol.iterdir("/cache/ckpts"), key=lambda x: getattr(x, "path", "")):
        print("   ", getattr(e, "path", e))
except Exception as e:
    print("   error:", e)
print("[/cache/ckpts/stage2v3]")
try:
    entries = sorted(vol.iterdir("/cache/ckpts/stage2v3"), key=lambda x: getattr(x, "path", ""))
    for e in entries:
        print("   ", getattr(e, "path", e))
    print("count:", len(entries))
except Exception as e:
    print("   error:", e)
# spot-check one checkpoint's manifest + adapter files exist
probe_dir = "/cache/ckpts/stage2v3/F1-prefer-concise-definitions-m2"
try:
    names = [getattr(e, "path", e).rsplit("/", 1)[-1]
             for e in vol.iterdir(probe_dir)]
    print(f"[{probe_dir}] files:", sorted(names))
except Exception as e:
    print("   spot error:", e)
print("[/cache/results*]")
for root in ("/cache/results", "/cache/results-v3"):
    try:
        es = sorted(vol.iterdir(root), key=lambda x: getattr(x, "path", ""))
        print(f"   {root}: {[getattr(e, 'path', e).rsplit('/', 1)[-1] for e in es]}")
    except Exception as e:
        print(f"   {root} error:", e)