#!/usr/bin/env python3
"""Run-71 probe: top-level volume dirs only (shallow). RO. + fetch the
stage-2 results JSON if it lives in the volume; else report absence."""
import json

import modal

vol = modal.Volume.from_name("agentworld-battery-cache", create_if_missing=False)

print("[/]")
for e in sorted(vol.iterdir("/"), key=lambda x: getattr(x, "path", "")):
    print("   ", getattr(e, "path", e))

try:
    print("[/cache/results]")
    for e in sorted(vol.iterdir("/cache/results"), key=lambda x: getattr(x, "path", "")):
        print("   ", getattr(e, "path", e))
except Exception as e:
    print("   error:", e)

# stage-2 results from run-69 were written to /cache/results by stage2;
# the local copy came back via the entrypoint. Fetch any stage2 json.
try:
    import io
    with vol.batch_upload() as batch:
        batch.get_directory("/cache/results", "vol-results-r71")
    print("fetched /cache/results -> vol-results-r71/")
except Exception as e:
    print("fetch error:", e)