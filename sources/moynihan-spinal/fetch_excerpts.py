# Fetch the Urbanomic Spinal Catastrophism excerpt pages as raw HTML.
# Read-only fetches; each URL saved verbatim to <name>.html for provenance.
import urllib.request, time, os

UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"}

TARGETS = [
    ("s1-first-attempt", "https://www.urbanomic.com/chapter/spinal-catastrophism-s1-oldest-system-programme-cosmotraumatics1/"),
    ("l2", "https://www.urbanomic.com/chapter/spinal-catastrophism-l2-engraphy-ecphory-no-brain-required/"),
    ("l5", "https://www.urbanomic.com/chapter/spinal-catastrophism-l5-cosmic-history-series-ossicles/"),
    ("th3", "https://www.urbanomic.com/chapter/spinal-catastrophism-th3-law-superposition-biogenetic-law/"),
    ("th6", "https://www.urbanomic.com/chapter/spinal-catastrophism"),
    ("c4", "https://www.urbanomic.com/chapter/spinal-catastrophism-chronogenesis"),
    ("book", "https://www.urbanomic.com/book/spinal-catastrophism"),
]

outdir = os.path.dirname(os.path.abspath(__file__))
for name, url in TARGETS:
    path = os.path.join(outdir, name + ".html")
    try:
        req = urllib.request.Request(url, headers=UA)
        with urllib.request.urlopen(req, timeout=45) as r:
            data = r.read()
        with open(path, "wb") as f:
            f.write(data)
        print(f"{name}: {r.status} {len(data)} bytes {url}")
    except Exception as e:
        print(f"{name}: FAIL {type(e).__name__}: {e} {url}")
    time.sleep(2)