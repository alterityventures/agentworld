# Fetch L3 excerpt page (railway spine / chronopathy register) + strip.
import urllib.request, os, re, html as htmllib

UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"}
outdir = os.path.dirname(os.path.abspath(__file__))
url = "https://www.urbanomic.com/chapter/spinal-catastrophism-l3-modernity-whiplash-spondylosis/"
req = urllib.request.Request(url, headers=UA)
with urllib.request.urlopen(req, timeout=45) as r:
    data = r.read()
with open(os.path.join(outdir, "l3.html"), "wb") as f:
    f.write(data)
print(f"l3.html: {r.status} {len(data)} bytes")

raw = data.decode("utf-8", errors="replace")
m = re.search(r"<body[^>]*>(.*)</body>", raw, re.S | re.I)
body = m.group(1) if m else raw
body = re.sub(r"<(script|style|noscript|svg)[^>]*>.*?</\1>", " ", body, flags=re.S | re.I)
body = re.sub(r"</(p|div|h1|h2|h3|h4|h5|h6|li|tr|blockquote|figcaption)>", "\n", body, flags=re.I)
body = re.sub(r"<br[^>]*>", "\n", body, flags=re.I)
body = re.sub(r"<[^>]+>", " ", body)
body = htmllib.unescape(body)
lines = [re.sub(r"\s+", " ", ln).strip() for ln in body.split("\n")]
lines = [ln for ln in lines if ln]
out = "\n".join(lines)
with open(os.path.join(outdir, "l3-clean.txt"), "w", encoding="utf-8") as f:
    f.write(out)
print(f"l3-clean.txt: {len(out)} chars")
# print the excerpt region
i = out.find("EXCERPT")
print("---EXCERPT---")
print(out[i:i+1600])