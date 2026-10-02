"""Fetch Land's Meltdown via https (xenopraxis) and the ccru.net http page."""
import ssl
import urllib.request

# Try https variants first
urls = [
    "https://xenopraxis.net/readings/land_meltdown.pdf",
    "https://www.xenopraxis.net/readings/land_meltdown.pdf",
]
ctx = ssl.create_default_context()
for url in urls:
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        data = urllib.request.urlopen(req, timeout=90).read()
        if data[:4] == b"%PDF":
            out = "/Users/curtisfox/agentworld/sources/negarestani/meltdown-land.pdf"
            open(out, "wb").write(data)
            print("PDF wrote", len(data), "from", url)
            break
        print("not a pdf:", url, data[:80])
    except Exception as ex:
        print("FAIL:", url, ex)

# Also the http ccru page via unverified context (self-signed on https)
try:
    url = "http://www.ccru.net/swarm1/1_melt.htm"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    data = urllib.request.urlopen(req, timeout=90).read()
    text = data.decode("latin-1", "replace")
    out = "/Users/curtisfox/agentworld/sources/negarestani/meltdown-land-ccru.html"
    open(out, "w").write(text)
    print("ccru page wrote", len(text), "chars")
except Exception as ex:
    print("ccru FAIL:", ex)