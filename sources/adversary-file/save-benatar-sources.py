#!/usr/bin/env python3
"""Save web_extract spillover JSON into readable source files (ADVERSARY FILE 3)."""
import json, textwrap, os

SRC = "/Users/curtisfox/.hermes/profiles/researcher/cache/spillover/call_bnqniuv3.txt"
OUTDIR = "/Users/curtisfox/agentworld/sources/adversary-file"
os.makedirs(OUTDIR, exist_ok=True)

NAMES = {
    "cambridge": "draper-benatar-and-beyond-2023.txt",
    "harman": "harman-critical-study-benatar-2009.txt",
    "springer": "springer-qualified-defence-2023.txt",
}

with open(SRC) as f:
    data = json.load(f)

for r in data["results"]:
    url = r["url"]
    content = r.get("content") or ""
    fn = next(v for k, v in NAMES.items() if k in url)
    wrapped = "\n".join(
        textwrap.fill(p, 90) if len(p) > 120 else p for p in content.split("\n")
    )
    hdr = (
        "SOURCE: %s\nTITLE: %s\n"
        "FETCHED: 2026-10-03 web_extract (ADVERSARY FILE 3 — Benatar steelman evidence)\n"
        "%s\n\n" % (url, r["title"], "=" * 90)
    )
    path = os.path.join(OUTDIR, fn)
    with open(path, "w") as f:
        f.write(hdr + wrapped)
    print("WROTE", path, len(wrapped), "chars")