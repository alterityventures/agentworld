#!/usr/bin/env python3
"""Run-73 probe 3: full recursive RO listing of the volume root, with retry,
plus a results fetch attempt if /cache/results-v3 exists."""
import modal
import time

vol = modal.Volume.from_name("agentworld-battery-cache", create_if_missing=False)

def ls(path, tries=3):
    for i in range(tries):
        try:
            return sorted((getattr(e, "path", e),) for e in vol.iterdir(path))
        except Exception as e:
            if i == tries - 1:
                return [("ERROR", str(e))]
            time.sleep(4)

print("[/]", ls("/"))
print("[/cache]", ls("/cache"))
r = ls("/cache/results-v3")
print("[/cache/results-v3]", r)
if not (r and r[0][0] == "ERROR"):
    try:
        with vol.batch_upload() as batch:
            batch.get_directory("/cache/results-v3", "vol-results-v3-r73")
        print("FETCHED /cache/results-v3 -> vol-results-v3-r73/")
    except Exception as e:
        print("fetch error:", e)