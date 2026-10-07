#!/usr/bin/env python3
"""Focused CDX: doctorzamalek2 front page over the QO writing window
(2010 H2). If mid-2010 captures exist, the drafts may survive publicly."""
import urllib.request, json, os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "qo-mirrors")

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "research-probe/1.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.status, r.read().decode("utf-8", "replace")

q = ("http://web.archive.org/cdx/search/cdx?url=doctorzamalek2.wordpress.com/"
     "&from=20100601&to=20110101&output=json&limit=200")
try:
    code, body = fetch(q)
    rows = json.loads(body)
    open(os.path.join(OUT, "cdx-doczam2-2010H2.json"), "w").write(json.dumps(rows, indent=1))
    data = rows[1:]
    print("captures in 2010H2 window:", len(data))
    for r in data[:20]:
        print(r[1], r[4], "len", r[6])
    # pick mid-window ones for text fetch
    if data:
        ts = sorted(set(r[1] for r in data))
        print("distinct timestamps:", len(ts), "first:", ts[0], "last:", ts[-1])
except Exception as e:
    print("error:", repr(e)[:300])