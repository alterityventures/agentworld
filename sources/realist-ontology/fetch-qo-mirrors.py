#!/usr/bin/env python3
"""QO mirror fetch + wayback CDX probe. READ-ONLY wrt the repo beyond writing
new fetch artifacts under sources/realist-ontology/qo-mirrors/.
Cron-safe (file-based urllib; the proven route when the keyless backend flaps)."""
import urllib.request, json, os, ssl

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "qo-mirrors")
os.makedirs(OUT, exist_ok=True)
HDRS = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) research-probe/1.0"}

FETCHES = {
    "anastef-qo-review.html": "https://www.anastef.com/the-quadruple-object",
    "rhizome-objects-at-dusk.html": "https://old.rhizome.org/editorial/2011/sep/08/objects-at-dusk/",
    "collectiveinkbooks-qo.html": "https://www.collectiveinkbooks.com/zer0-books/our-books/quadruple-object-the",
}

def fetch(url):
    ctx = ssl.create_default_context()
    req = urllib.request.Request(url, headers=HDRS)
    with urllib.request.urlopen(req, timeout=45, context=ctx) as r:
        return r.status, r.read()

record = {}
for name, url in FETCHES.items():
    try:
        code, body = fetch(url)
        p = os.path.join(OUT, name)
        open(p, "wb").write(body)
        record[name] = {"url": url, "status": code, "bytes": len(body)}
    except Exception as e:
        record[name] = {"url": url, "error": repr(e)[:200]}
print(json.dumps(record, indent=1))

# wayback CDX: the QO liveblog window (doctorzamalek2, 2010)
cdx = "http://web.archive.org/cdx/search/cdx?url=doctorzamalek2.wordpress.com&from=2010&to=2011&output=json&limit=25&collapse=timestamp:6"
try:
    code, body = fetch(cdx)
    rows = json.loads(body.decode("utf-8", "replace"))
    open(os.path.join(OUT, "cdx-doctorzamalek2-2010-2011.json"), "w").write(
        json.dumps(rows[:22], indent=1))
    print("CDX rows:", len(rows) - 1)
except Exception as e:
    print("CDX probe error:", repr(e)[:200])