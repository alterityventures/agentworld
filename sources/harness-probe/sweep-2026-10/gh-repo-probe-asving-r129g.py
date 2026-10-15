#!/usr/bin/env python3
"""gh-repo-probe-asving-r129g.py — the release's code face (declared:
2 fetches): experiments README.md + utils.py raw. Persist first."""
import json
import urllib.request
import urllib.error

OUT = ("/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10/"
       "gh-repo-asving-chase4-r129.json")
LOG = []
RES = {}


def fetch(url, note):
    LOG.append({"url": url, "note": note})
    req = urllib.request.Request(url, headers={"User-Agent": "agentworld-research"})
    try:
        with urllib.request.urlopen(req, timeout=40) as r:
            data = r.read()
            RES[note] = {"bytes": len(data),
                         "body_utf8": data.decode("utf-8", "replace")}
    except Exception as e:
        RES[note] = {"error": repr(e)[:160]}


fetch("https://raw.githubusercontent.com/asving/asving.github.io/main/"
      "blog/format-gated-behaviors/experiments/README.md",
      "R34 experiments README")
fetch("https://raw.githubusercontent.com/asving/asving.github.io/main/"
      "blog/format-gated-behaviors/experiments/utils.py",
      "R35 experiments utils.py head 12000")
if "body_utf8" in RES.get("R35 experiments utils.py head 12000", {}):
    RES["R35 experiments utils.py head 12000"]["body_utf8"] = \
        RES["R35 experiments utils.py head 12000"]["body_utf8"][:12000]
open(OUT, "w").write(json.dumps({"fetch_log": LOG, "results": RES}, indent=1))
print("declared fetches:", len(LOG))
print("==== README ====")
print(RES.get("R34 experiments README", {}).get("body_utf8", "")[:2800])