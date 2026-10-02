"""Verify jarome-2011 PDF content via flate stream extraction."""
import zlib, re

path = "/Users/curtisfox/agentworld/sources/selection-principle/jarome-2011-plosone-ups-amygdala-fear-memory.pdf"
raw = open(path, "rb").read()
streams = re.findall(rb"stream\r?\n(.*?)endstream", raw, re.S)
out = []
for s in streams:
    try:
        d = zlib.decompress(s)
    except Exception:
        continue
    for m in re.findall(rb"\((.*?)\)\s*Tj", d):
        out.append(m.decode("latin-1", "replace"))
    for m in re.findall(rb"\[(.*?)\]\s*TJ", d):
        chunks = re.findall(rb"\((.*?)\)", m)
        out.append("".join(c.decode("latin-1", "replace") for c in chunks))
text = " ".join(out)
low = text.lower()
print("text length:", len(text))
for probe in ["ubiquitin", "polyubiquitination", "reconsolidation", "destabilization",
              "protein degradation", "amygdala", "anisomycin", "blac", "jarome"]:
    print(f"contains '{probe}':", probe in low)
print("HEAD:", text[:300])