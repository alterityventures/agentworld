"""fetch-v12-diagnostics-r83b.py — the volume.files traversal route
(the v10 fetcher's registered v2 fix; batch_upload is upload-only in
modal 1.2.6)."""
import modal

vol = modal.Volume.from_name("agentworld-battery-cache",
                             create_if_missing=False)
print("volume attrs:", [a for a in dir(vol) if not a.startswith("_")])
try:
    fl = vol.files
    print("files attrs:", [a for a in dir(fl) if not a.startswith("_")])
except Exception as e:
    print("files attr:", type(e).__name__, e)