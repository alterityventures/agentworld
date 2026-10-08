"""fetch-v10-diagnostics-r80.py v2: copy the v10 fence-diagnostics
bundle out of the Modal volume into results/ (modal 1.2.6 Volume API:
recursive file copy via volume.files traversal)."""
import os
import shutil
from pathlib import Path

import modal

vol = modal.Volume.from_name("agentworld-battery-cache", create_if_missing=False)
out_dir = Path(__file__).resolve().parent / "results"
out_dir.mkdir(exist_ok=True, parents=True)

TARGETS = [
    ("/results-v4/v10-fence-diagnostics.json",
     "v10-fence-diagnostics.json"),
    ("/results-v4/battery-exec-2-stage2-p6-v10-results.json",
     "battery-exec-2-stage2-p6-v10-results.json"),
]

# list the dir to confirm names (modal 1.2.6: vol.listdir(path))
try:
    entries = vol.listdir("/results-v4")
    names = [e if isinstance(e, str) else getattr(e, "path", e)
             for e in entries]
    print("volume /results-v4 entries (v9/v10-relevant):")
    for n in names:
        if "v10" in str(n) or "v9" in str(n) or "v10-fence" in str(n):
            print("   ", n)
except Exception as e:
    print("listdir note:", type(e).__name__, str(e)[:120])

for remote, local in TARGETS:
    try:
        with vol.batch_upload() as batch:
            batch.get_file(remote, str(out_dir / local))
        print("fetched:", local, (out_dir / local).stat().st_size,
              "bytes")
    except Exception as e:
        print(f"FETCH FAIL {remote}:", type(e).__name__, str(e)[:200])