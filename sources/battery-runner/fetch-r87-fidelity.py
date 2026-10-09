"""fetch-r87-fidelity.py — RUN 87: the fidelity pair's own artifacts,
fetched from the volume (N-suffixed) — the int8 leg's rows + the
bf16 leg's rows + the band (the claims' fidelity row's own
producer reads the LOCAL copies)."""
import io
import json

import modal

vol = modal.Volume.from_name("agentworld-battery-cache",
                             create_if_missing=False)
out_dir = "/Users/curtisfox/agentworld/sources/battery-runner/results"
TARGETS = [("/results-v4/v14-fidelity-int8.json",
            "v14-fidelity-int8.json"),
           ("/results-v4/v14-fidelity-bf16.json",
            "v14-fidelity-bf16.json")]
for remote, local in TARGETS:
    try:
        buf = io.BytesIO()
        vol.read_file_into_fileobj(remote, buf)
        data = buf.getvalue()
        open(f"{out_dir}/{local}", "wb").write(data)
        print("fetched:", local, len(data), "bytes")
    except Exception as e:
        print(f"FETCH FAIL {remote}:", type(e).__name__, str(e)[:150])