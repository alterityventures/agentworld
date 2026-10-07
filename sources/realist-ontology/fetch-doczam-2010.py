#!/usr/bin/env python3
"""Fetch the QO-liveblog's mid-2010 front-page captures (author-public
draft stratum of The Quadruple Object). Saves pages + a provenance log."""
import urllib.request, json, os, ssl, re, html as htmllib

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "qo-mirrors")
HDRS = {"User-Agent": "Mozilla/5.0 research-probe/1.0"}

def fetch(url):
    ctx = ssl.create_default_context()
    req = urllib.request.Request(url, headers=HDRS)
    with urllib.request.urlopen(req, timeout=90, context=ctx) as r:
        return r.status, r.read()

# 1. full CDX list (9 pages x 80)
rows = []
for pnum in range(10):
    q = ("http://web.archive.org/cdx/search/cdx?url=doctorzamalek2.wordpress.com*"
         f"&from=2010&to=2012&output=json&page={pnum}&filter=statuscode:200&limit=80")
    try:
        code, body = fetch(q)
        data = json.loads(body.decode("utf-8", "replace"))
        if len(data) <= 1:
            break
        rows.extend(data[1:])
        if len(data) < 80:
            break
    except Exception as e:
        print("cdx page", pnum, "error:", repr(e)[:120])
        break
print("total captures:", len(rows))
# keep only front-page (index) captures, dedupe by month
fronts = [(r[1], r[2]) for r in rows
          if r[2].rstrip("/").endswith(".com") or r[2] == "http://doctorzamalek2.wordpress.com/"]
seen, chosen = set(), []
for ts, orig in fronts:
    month = ts[:6]
    if month not in seen:
        seen.add(month)
        chosen.append((ts, orig))
print("month-distinct front captures:", len(chosen), chosen[:12])

# 2. fetch up to 8 of them (spread 2010-2012), strip to text
log: dict = {}
stripped_all = []
fname = None
for ts, orig in chosen[:8]:
    wb = "https://web.archive.org/web/%s/%s" % (ts, orig)
    fname = "doczam-front-%s.txt" % ts
    try:
        code, body = fetch(wb)
        txt = body.decode("utf-8", "replace")
        # strip tags crudely
        txt = re.sub(r"<script[\s\S]*?</script>", " ", txt)
        txt = re.sub(r"<style[\s\S]*?</style>", " ", txt)
        txt = re.sub(r"<[^>]+>", " ", txt)
        txt = htmllib.unescape(txt)
        txt = re.sub(r"[ \t]+", " ", txt)
        txt = re.sub(r"\n\s*\n+", "\n", txt)
        fname = "doczam-front-%s.txt" % ts
        open(os.path.join(OUT, fname), "w").write(txt)
        log[fname] = {"source": wb, "chars": len(txt)}
        hits = {t: len(re.findall(t, txt, re.I)) for t in
                ["quadruple", "fourfold", "real object", "eidos", "essence"]}
        print(fname, len(txt), "chars; hits:", hits)
    except Exception as e:
        log[fname] = {"source": wb, "error": repr(e)[:150]}
open(os.path.join(OUT, "fetch-log-doczam.json"), "w").write(json.dumps(log, indent=1))