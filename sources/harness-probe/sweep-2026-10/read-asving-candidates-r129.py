#!/usr/bin/env python3
"""read-asving-candidates-r129.py — display the candidate capture (the
heredoc guard honored: this is a written script)."""
import json

d = json.load(open("/Users/curtisfox/agentworld/sources/harness-probe/"
                   "sweep-2026-10/gh-repo-asving-candidates-r129.json"))
for k in ("io_contents", "sm_contents", "si_contents"):
    v = d.get(k)
    if isinstance(v, list):
        print(k, "->", [(i.get("type"), i.get("name"), i.get("size"))
                        for i in v])
    else:
        print(k, "->", type(v).__name__, json.dumps(v)[:300])
r = d.get("sm_readme", {})
print("sm_readme keys:", list(r.keys()) if isinstance(r, dict) else r)
print((r.get("body_utf8") or "")[:1500])