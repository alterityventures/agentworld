#!/usr/bin/env python3
"""BELIEF-AS-OPERATION (kanban t_dee0a203), step 1: fetch the Pain Axis
repo's 4.2 steering generation CSVs (S2 + S1, 25 models each) into
sources/belief-operation/pain-axis-4.2-data/, preserving the GitHub
download URLs. Data provenance: valen-research/Pain-axis @ main,
results/4.2_steering/{S2,S1}/<model>_steering_S?_neutral50_L<NN>.csv.
"""
import json
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRATCH = Path.home() / "agentworld" / ".scratch"
OUT = HERE / "pain-axis-4.2-data"
OUT.mkdir(exist_ok=True)

listing_files = {
    "S2": SCRATCH / "pain-42S2-dir.json",
    "S1": SCRATCH / "pain-42S1-dir.json",
}

manifest = []
for fam, lf in listing_files.items():
    entries = json.loads(lf.read_text())
    for e in entries:
        if e["type"] != "file" or not e["name"].endswith(".csv"):
            continue
        url = e["download_url"]
        dest = OUT / f"{fam}_{e['name']}"
        if dest.exists() and dest.stat().st_size == e["size"]:
            manifest.append({"file": dest.name, "size": e["size"],
                             "status": "cached", "url": url})
            continue
        req = urllib.request.Request(url, headers={"User-Agent": "research-fetch"})
        with urllib.request.urlopen(req, timeout=60) as r:
            data = r.read()
        dest.write_bytes(data)
        ok = len(data) == e["size"]
        manifest.append({"file": dest.name, "size": len(data),
                         "expected": e["size"], "status": "fetched" if ok else "SIZE-MISMATCH",
                         "url": url})

n_ok = sum(1 for m in manifest if m["status"] in ("fetched", "cached"))
n_bad = len(manifest) - n_ok
print(json.dumps({"files": len(manifest), "ok": n_ok, "bad": n_bad}, indent=1))
(HERE / "fetch-manifest.json").write_text(json.dumps(manifest, indent=1))