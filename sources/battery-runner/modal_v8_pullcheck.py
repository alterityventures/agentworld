"""Run-77 pullcheck: list /cache/results-v4 + copy v8 out (modal one-shot)."""
import modal

app = modal.App("agentworld-v8-pullcheck")
volume = modal.Volume.from_name("agentworld-battery-cache", create_if_missing=False)

image = (modal.Image.debian_slim(python_version="3.11"))

@app.function(image=image, volumes={"/cache": volume}, timeout=300)
def pullcheck():
    import os, json, shutil
    d = "/cache/results-v4"
    listing = sorted(os.listdir(d)) if os.path.isdir(d) else []
    out = {"listing": listing}
    p8 = os.path.join(d, "battery-exec-2-stage2-p6-v8-results.json")
    if os.path.exists(p8):
        with open(p8) as fh:
            data = fh.read()
        out["v8_bytes"] = len(data)
        out_dir = "/root/v8out"
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "v8-results.json"), "w") as fh:
            fh.write(data)
    return out

@app.local_entrypoint()
def main():
    import json as j
    r = pullcheck.remote()
    print(j.dumps({"listing": r["listing"][:20], "v8_bytes": r.get("v8_bytes")}))

