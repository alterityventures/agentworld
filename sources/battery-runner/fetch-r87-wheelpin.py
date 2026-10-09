"""fetch-r87-wheelpin.py — RUN 87: the IMAGE's wheel provenance —
which EXACT wheel resolved inside the v14 IMG_3B container this run
(the unpinned transitives + the pinned top-levels) vs the v12/v13
image's (the same pin list, but the WHEEL FROZEN differs if the
mirror resolved differently across app builds). The comparison is
the fence-drift decomposition's level 3 [mine]: the same four
pip-pins across two app-builds can still resolve different
sub-dependency wheels (pip's resolver picks transitives at build
time; 'torch==2.5.1' pins only the core package).

Mechanism: one modal function reusing the v12/v13 IMAGE DEFINITION
(the same _img(pins) call form) that prints its installed versions
+ the CUDA device name inside the container. NO model loads (the
malloc fence: the fence legs' models never load here — versions +
device only).
"""
import modal

img = (
    modal.Image.debian_slim(python_version="3.11")
    .apt_install("git")
    .pip_install(
        "torch==2.5.1",
        "transformers==4.48.0",
        "peft==0.14.0",
        "accelerate==1.2.0",
        "huggingface_hub",
        "safetensors",
        "pyarrow",
    )
)

app = modal.App("agentworld-battery-v14-wheelpin")


@app.function(image=img, gpu="A10G", timeout=600)
def show_versions() -> dict:
    import json as _json
    import subprocess
    import torch
    out = subprocess.run(
        ["pip", "list", "--format=freeze"], capture_output=True,
        text=True).stdout
    keep = [ln for ln in out.splitlines() if any(
        k in ln.lower() for k in ("torch", "transformers", "peft",
                                  "accelerate", "triton", "numpy",
                                  "safetensors", "tokenizers", "flash",
                                  "bitsandbytes", "xformers"))]
    payload = {
        "gpu": torch.cuda.get_device_name(0),
        "capability": _json.dumps(
            list(torch.cuda.get_device_capability(0))),
        "torch": torch.__version__, "cuda": torch.version.cuda,
        "versions": sorted(keep),
    }
    text = _json.dumps(payload, indent=1)
    print("=== WHEELPIN BEGIN ===")
    print(text)
    print("=== WHEELPIN END ===")
    return None


@app.local_entrypoint()
def main():
    d = show_versions.remote()
    print(_json.dumps if False else "GPU:", d["gpu"],
          "capability:", d["capability"], "torch:", d["torch"],
          "cuda:", d["cuda"])
    for ln in d["versions"]:
        print(" ", ln)