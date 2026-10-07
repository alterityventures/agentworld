# Second attempt at TAA "Some Brief Notes": direct fetch with browser-ish
# headers; if 2xx save; else try wayback timestamped URL form.
import urllib.request, time

def get(url, timeout=60, headers=None):
    h = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126 Safari/537.36"}
    if headers: h.update(headers)
    req = urllib.request.Request(url, headers=h)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.status, r.read()

u = "https://tripleampersand.org/some-brief-notes-on-reza-negarestanis-intelligence-spirit/"
try:
    st, b = get(u)
    open("taa-brief-notes.html", "wb").write(b)
    print("DIRECT ok", st, len(b))
except Exception as e:
    print("direct failed:", e)
    time.sleep(15)
    for ts in ("20240101", "20240601", "20231001"):
        try:
            st, b = get(f"https://web.archive.org/web/{ts}/https://tripleampersand.org/some-brief-notes-on-reza-negarestanis-intelligence-spirit/")
            if len(b) > 5000:
                open("taa-brief-notes.html", "wb").write(b)
                print("WAYBACK ok", ts, st, len(b))
                break
            print("wayback", ts, "small payload", len(b))
        except Exception as e2:
            print("wayback", ts, "ERR", e2)
        time.sleep(12)