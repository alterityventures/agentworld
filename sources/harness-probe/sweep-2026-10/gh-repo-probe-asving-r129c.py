#!/usr/bin/env python3
"""gh-repo-probe-asving-r129c.py — RUN 129 research leg continued (the
declared chase, R17-R26): (H1) io/blog + io/uniformity listings (the
promised 'blogpost' release); (H2) Self-models README (corrected fetch,
no ref param) + HANDOFF.md + METADATA.md (the parallel-arrangement
face). Every fetch declared."""
import json
import urllib.request
import urllib.error

OUT = ("/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10/"
       "gh-repo-asving-chase-r129.json")
LOG = []


def fetch(url, note, raw=False):
    LOG.append({"url": url, "note": note})
    req = urllib.request.Request(url, headers={"User-Agent": "agentworld-research"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            data = r.read()
            status = r.status
    except urllib.error.HTTPError as e:
        return {"error": repr(e)[:160]}, e.code
    except Exception as e:
        return {"error": repr(e)[:160]}, repr(e)
    if raw:
        return {"bytes": len(data), "body_utf8": data.decode("utf-8",
                                                             "replace",
                                                             ), }, status
    import io as _io
    try:
        return json.load(_io.BytesIO(data)), status
    except Exception:
        return {"bytes": len(data)}, status


res = {}
res["blog"], _ = fetch("https://api.github.com/repos/asving/asving.github.io"
                       "/contents/blog", "R17 io/blog listing")
res["uniformity"], _ = fetch("https://api.github.com/repos/asving/"
                             "asving.github.io/contents/uniformity",
                             "R18 io/uniformity listing")
res["sm_readme"], _ = fetch("https://api.github.com/repos/asving/"
                            "Self-models/contents/README.md", "R19 Self-models README",
                            raw=True)
res["sm_handoff"], _ = fetch("https://api.github.com/repos/asving/"
                             "Self-models/contents/HANDOFF.md",
                             "R20 Self-models HANDOFF", raw=True)
res["sm_metadata"], _ = fetch("https://api.github.com/repos/asving/"
                              "Self-models/contents/METADATA.md",
                              "R21 Self-models METADATA", raw=True)

blob = json.dumps({"fetch_log": LOG, **res}, indent=1)
open(OUT, "w").write(blob)
print("declared fetches:", len(LOG))
for k in ("blog", "uniformity"):
    v = res[k]
    print(k, "->", [(i.get("type"), i.get("name"), i.get("size"))
                    for i in v if isinstance(v, list)][:14]
          if isinstance(v, list) else json.dumps(v)[:200])
for k in ("sm_readme", "sm_handoff", "sm_metadata"):
    d = res[k]
    print("=" * 20, k)
    print((d.get("body_utf8") or json.dumps(d)[:200])[:2600])