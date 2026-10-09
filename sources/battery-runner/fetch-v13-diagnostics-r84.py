"""Scratch: run-83's fire-1 diagnostics transcription + the fetch of
v13's own fence-diagnostics from the volume (the N-suffixed fetch —
the repair's FIRST EXERCISE)."""
import io
import json

import modal

vol = modal.Volume.from_name("agentworld-battery-cache",
                             create_if_missing=False)
out_dir = "/Users/curtisfox/agentworld/sources/battery-runner/results"
TARGETS = [("/results-v4/v13-fence-diagnostics.json",
            "v13-fence-diagnostics.json")]
for remote, local in TARGETS:
    try:
        buf = io.BytesIO()
        vol.read_file_into_fileobj(remote, buf)
        data = buf.getvalue()
        open(f"{out_dir}/{local}", "wb").write(data)
        print("fetched:", local, len(data), "bytes")
    except Exception as e:
        print(f"FETCH FAIL {remote}:", type(e).__name__, str(e)[:150])
d = json.load(open(out_dir + "/v13-fence-diagnostics.json"))
print("fire_note:", d.get("fire_note", d.get("fire_note"))[:90])
print("atwin drift:", json.dumps(d.get("atwin_drift", {})))
print("bare drift:", json.dumps(d.get("bare_drift", {})))