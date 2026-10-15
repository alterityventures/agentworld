#!/usr/bin/env python3
"""gh-repo-probe-asving-r129e.py — RUN 129 research leg continued (the
declared chase R28-R30): the two blog posts' index.html bodies (raw) +
the format-gated experiments/ dir listing. Every fetch declared."""
import json
import urllib.request
import urllib.error

OUT = ("/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10/"
       "gh-repo-asving-chase3-r129.json")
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
res["fg_experiments"], _ = fetch("https://api.github.com/repos/asving/"
                                 "asving.github.io/contents/blog/"
                                 "format-gated-behaviors/experiments",
                                 "R28 experiments listing")
res["fg_index"], _ = fetch("https://raw.githubusercontent.com/asving/"
                           "asving.github.io/main/blog/"
                           "format-gated-behaviors/index.html",
                           "R29 format-gated index.html full",
                           raw=True)
res["att_index"], _ = fetch("https://raw.githubusercontent.com/asving/"
                            "asving.github.io/main/blog/"
                            "attunement-not-alignment/index.html",
                            "R30 attunement index.html full",
                            raw=True)

blob = json.dumps({"fetch_log": LOG,
                   "fg_experiments": res["fg_experiments"],
                   "fg_index_bytes": res["fg_index"][0].get("bytes"),
                   "att_index_bytes": res["att_index"][0].get("bytes")},
                  indent=1)
open(OUT, "w").write(blob)
# full bodies persisted separately for the census
open("/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10/"
     "fg-index-r129.html", "w").write(res["fg_index"][0].get("body_utf8") or "")
open("/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10/"
     "att-index-r129.html", "w").write(res["att_index"][0].get("body_utf8") or "")
print("declared fetches:", len(LOG))
v = res["fg_experiments"]
print("experiments ->", [(i.get("type"), i.get("name"), i.get("size"))
                         for i in v] if isinstance(v, list)
      else json.dumps(v)[:200])
print("fg_index bytes:", res["fg_index"][0].get("bytes"))
print("att_index bytes:", res["att_index"][0].get("bytes"))