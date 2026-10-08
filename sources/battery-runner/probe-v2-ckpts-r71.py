#!/usr/bin/env python3
"""Run-71: check the v2 fire's live progress via the volume probe (the
RO iterdir path that worked)."""
import modal

vol = modal.Volume.from_name("agentworld-battery-cache", create_if_missing=False)

def walk(v, path, depth, maxdepth=2):
    try:
        entries = sorted(v.iterdir(path), key=lambda e: getattr(e, "path", ""))
    except Exception as e:
        print("  " * depth + f"[{path}] error: {e}")
        return
    for e in entries:
        p = getattr(e, "path", str(e))
        print("  " * depth + p)
        if depth < maxdepth:
            walk(v, p, depth + 1, maxdepth)

print("[ckpts/stage2v2]")
walk(vol, "/ckpts/stage2v2", 1, 1)
print("[results-v2]")
walk(vol, "/results-v2", 1, 1)