#!/usr/bin/env python3
"""decode-asving-r129.py — decode the persisted captures' bodies locally
(zero fetches). Level structure: gh-repo-asving-chase-r129.json[k] =
{'bytes': N, 'body_utf8': '<json-text of the contents-API file object>'}
for the raw fetches; inner object carries base64 'content'. Strip to
plain text for the census instruments."""
import base64
import json

BASE = ("/Users/curtisfox/agentworld/sources/harness-probe/"
        "sweep-2026-10/")
d = json.load(open(BASE + "gh-repo-asving-chase-r129.json"))
for k, out in (("sm_readme", "asving-selfmodels-README-r129.md"),
               ("sm_handoff", "asving-selfmodels-HANDOFF-r129.md"),
               ("sm_metadata", "asving-selfmodels-METADATA-r129.md")):
    body = d[k]["body_utf8"]
    inner = json.loads(body)
    txt = base64.b64decode(inner["content"]).decode("utf-8", "replace")
    open(BASE + out, "w").write(txt)
    print(out, len(txt), "chars; head:", txt[:160].replace("\n", " | "))
print("OK decoded (persisted already in the capture: zero fetches)")