#!/usr/bin/env python3
"""Run-71 probe: check the Modal app state + the volume's stored results
(what stage-2 artifacts persist) before building the v2 form. RO."""
import sys

import modal

app = modal.App.lookup("agentworld-battery-exec-2", create_if_missing=False)
print("app found:", app.name)
try:
    for fn in app.functions:
        print("  fn:", fn)
except Exception as e:
    print("  fn listing unavailable:", e)

vol = modal.Volume.from_name("agentworld-battery-cache", create_if_missing=False)
with vol.batch_upload() as batch:
    pass
# list the volume's results dir
try:
    entries = list(vol.iterdir("/cache/results"))
    for e in entries:
        print("  vol:", e.path if hasattr(e, "path") else e)
except Exception as e:
    print("  vol list error:", e)