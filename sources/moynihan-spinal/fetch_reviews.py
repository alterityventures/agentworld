# Fetch the two open-access Spinal Catastrophism reviews to disk.
import urllib.request, os

UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"}
TARGETS = [
    ("erkan-cosmosandhistory.pdf", "https://cosmosandhistory.org/index.php/journal/article/view/813/1339"),
    ("woodard-pulse.pdf", "https://www.pulse-journal.org/_files/ugd/b096b2_f3ad9774e7d9423eb7c6606d21a2cf56.pdf"),
]
outdir = os.path.dirname(os.path.abspath(__file__))
for name, url in TARGETS:
    try:
        req = urllib.request.Request(url, headers=UA)
        with urllib.request.urlopen(req, timeout=60) as r:
            data = r.read()
        path = os.path.join(outdir, name)
        with open(path, "wb") as f:
            f.write(data)
        print(f"{name}: 200 {len(data)} bytes; magic={data[:4]!r}")
    except Exception as e:
        print(f"{name}: FAIL {type(e).__name__}: {e}")