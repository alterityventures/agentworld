#!/usr/bin/env python3
"""gh-repo-probe-asving-r129f.py — resilient re-fetch of the run's chase
leg. DISCLOSURE: the r129e pass fired 3 fetches (R28-R30) whose captures
were LOST to a display-key crash before persistence (the D39 rule's own
violation, caught by the crash itself; the loss declared in the census).
This pass re-fires the same 3 (R31-R33), persists FIRST, displays after.
Every fetch declared."""
import json
import urllib.request
import urllib.error

OUT = ("/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10/"
       "gh-repo-asving-chase3-r129.json")
LOG = []
RES = {}


def fetch(url, note, raw=False):
    LOG.append({"url": url, "note": note})
    req = urllib.request.Request(url, headers={"User-Agent": "agentworld-research"})
    try:
        with urllib.request.urlopen(req, timeout=40) as r:
            data = r.read()
            status = r.status
    except urllib.error.HTTPError as e:
        RES[note] = {"error": repr(e)[:160], "status": e.code}
        return
    except Exception as e:
        RES[note] = {"error": repr(e)[:160], "status": repr(e)}
        return
    if raw:
        RES[note] = {"bytes": len(data),
                     "body_utf8": data.decode("utf-8", "replace"),
                     "status": status}
    else:
        import io as _io
        try:
            RES[note] = {"json": json.load(_io.BytesIO(data)),
                         "status": status}
        except Exception:
            RES[note] = {"bytes": len(data), "status": status}


fetch("https://api.github.com/repos/asving/asving.github.io/contents/"
      "blog/format-gated-behaviors/experiments", "R31 experiments listing")
fetch("https://raw.githubusercontent.com/asving/asving.github.io/main/blog/"
      "format-gated-behaviors/index.html", "R32 fg index full", raw=True)
fetch("https://raw.githubusercontent.com/asving/asving.github.io/main/blog/"
      "attunement-not-alignment/index.html", "R33 att index full", raw=True)

# PERSIST FIRST (the D39 lesson applied live)
open(OUT, "w").write(json.dumps({"fetch_log": LOG, "results": RES}, indent=1))
for note in ("R32 fg index full", "R33 att index full"):
    b = RES.get(note, {})
    if "body_utf8" in b:
        leaf = "fg-index-r129.html" if "fg" in note else "att-index-r129.html"
        open("/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10/"
             + leaf, "w").write(b["body_utf8"])
print("declared fetches:", len(LOG))
exp = RES.get("R31 experiments listing", {})
print("experiments ->", [(i.get("type"), i.get("name"), i.get("size"))
                         for i in exp.get("json", [])]
      if "json" in exp else json.dumps(exp)[:200])
for note in ("R32 fg index full", "R33 att index full"):
    print(note, "bytes:", RES.get(note, {}).get("bytes",
          RES.get(note, {}).get("error")))
# persist-priority verified
print("OUT written:", __import__("os").path.getsize(OUT), "bytes")