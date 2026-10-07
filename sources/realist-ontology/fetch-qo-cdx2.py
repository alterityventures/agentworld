#!/usr/bin/env python3
"""CDX reprobe: doctorzamalek2 liveblog (2009-2012), no collapse, bigger limit.
Also probe the current doctorzamalek.com availability for 2010 QO posts."""
import urllib.request, json, os, ssl

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "qo-mirrors")
HDRS = {"User-Agent": "Mozilla/5.0 research-probe/1.0"}

def fetch(url):
    ctx = ssl.create_default_context()
    req = urllib.request.Request(url, headers=HDRS)
    with urllib.request.urlopen(req, timeout=60, context=ctx) as r:
        return r.status, r.read()

queries = {
    "cdx-doczam2-nocollapse.json":
        "http://web.archive.org/cdx/search/cdx?url=doctorzamalek2.wordpress.com*&from=2010&to=2012&output=json&limit=80&filter=statuscode:200",
    "cdx-doczam2-count.json":
        "http://web.archive.org/cdx/search/cdx?url=doctorzamalek2.wordpress.com*&showNumPages=true&output=text",
}
for name, q in queries.items():
    try:
        code, body = fetch(q)
        txt = body.decode("utf-8", "replace")
        open(os.path.join(OUT, name), "w").write(txt)
        print(name, code, len(txt), "chars;", txt[:300].replace("\n", " | "))
    except Exception as e:
        print(name, "error:", repr(e)[:200])