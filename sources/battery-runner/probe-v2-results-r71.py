#!/usr/bin/env python3
"""Run-71: peek at the v2 fire's live state (results-v2 dir + tail of the
local log) while the read phase runs."""
import modal

vol = modal.Volume.from_name("agentworld-battery-cache", create_if_missing=False)
try:
    for e in sorted(vol.iterdir("/results-v2"), key=lambda x: getattr(x, "path", "")):
        print("  ", getattr(e, "path", e))
except Exception as e:
    print("  [results-v2] error:", e)