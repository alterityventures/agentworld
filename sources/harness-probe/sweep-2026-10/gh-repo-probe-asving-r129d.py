#!/usr/bin/env python3
"""gh-repo-probe-asving-r129d.py — RUN 129 research leg continued (the
declared chase R22-R27): the io/blog's two Assistant-adjacent post dirs
listed (attunement-not-alignment, format-gated-behaviors); the
uniformity/paper.html first bytes (raw) to identify the artifact. Every
fetch declared."""
import json
import urllib.request
import urllib.error

OUT = ("/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10/"
       "gh-repo-asving-chase2-r129.json")
LOG = []


def fetch(url, note, raw=False, max_bytes=None):
    LOG.append({"url": url, "note": note})
    req = urllib.request.Request(url, headers={"User-Agent": "agentworld-research"})
    try:
        with urllib.request.urlopen(req, timeout=40) as r:
            data = r.read()
            status = r.status
    except urllib.error.HTTPError as e:
        return {"error": repr(e)[:160]}, e.code
    except Exception as e:
        return {"error": repr(e)[:160]}, repr(e)
    if max_bytes:
        data = data[:max_bytes]
    if raw:
        return {"bytes": len(data), "body_utf8": data.decode("utf-8",
                                                             "replace")}, status
    import io as _io
    try:
        return json.load(_io.BytesIO(data)), status
    except Exception:
        return {"bytes": len(data)}, status


res = {}
res["attunement"], _ = fetch("https://api.github.com/repos/asving/"
                             "asving.github.io/contents/blog/"
                             "attunement-not-alignment",
                             "R22 blog/attunement-not-alignment listing")
res["formatgated"], _ = fetch("https://api.github.com/repos/asving/"
                              "asving.github.io/contents/blog/"
                              "format-gated-behaviors",
                              "R23 blog/format-gated-behaviors listing")
res["uniformity_paper"], _ = fetch(
    "https://raw.githubusercontent.com/asving/asving.github.io/main/"
    "uniformity/paper.html", "R24 uniformity/paper.html head 4000 bytes",
    raw=True, max_bytes=4000)

blob = json.dumps({"fetch_log": LOG, **res}, indent=1)
open(OUT, "w").write(blob)
print("declared fetches:", len(LOG))
for k in ("attunement", "formatgated"):
    v = res[k]
    print(k, "->", [(i.get("type"), i.get("name"), i.get("size"))
                    for i in v] if isinstance(v, list) else json.dumps(v)[:200])
print("uniformity paper head:")
print((res["uniformity_paper"].get("body_utf8") or "")[:1600])