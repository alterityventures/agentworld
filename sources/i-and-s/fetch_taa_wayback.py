# Fetch plan for the two tripleampersand commentaries:
# 1. try wayback machine CDX API (with polite backoff) for the archived copies
# 2. fall back to web.archive.org/web/ direct URL forms
# Only https. Sleep long between requests to respect 429.
import json, time, urllib.request, urllib.parse, sys

def get(url, timeout=45):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (research; contact: local)"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()

targets = {
    "taa-stupidity-geist.html": "tripleampersand.org/stupidity-geist-review-intelligence-spirit-reza-negarestani/",
    "taa-brief-notes.html": "tripleampersand.org/some-brief-notes-on-reza-negarestanis-intelligence-spirit/",
}
for fname, u in targets.items():
    for attempt in range(3):
        try:
            q = "https://archive.org/wayback/available?url=" + urllib.parse.quote(u, safe="")
            data = json.loads(get(q).decode())
            snap = data.get("archived_snapshots", {}).get("closest", {})
            print(fname, "->", snap.get("url", "NONE"))
            if snap.get("url"):
                html = get(snap["url"]).decode("utf-8", errors="replace")
                open(fname, "w").write(html)
                print("   saved", len(html), "chars")
            break
        except Exception as e:
            print(fname, "attempt", attempt, "ERR", e)
            time.sleep(20)
    time.sleep(10)