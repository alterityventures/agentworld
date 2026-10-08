#!/usr/bin/env python3
"""Run-71 B-PV-2: pin the org↔paper identity with the two decisive links:
(1) the org's members JSON (Keshav Shenoy, Li Yang as members) —
    is 'keshavsy'/'liyang2019' in the org's users?
(2) the paper's HTML v2: does its 'We release our IAs, models, and
    datasets at https://huggingface.co/introspection-auditing' sentence
    exist? Fetch the html once, grep, save."""
import re
import json
import urllib.request

NEEDLES = ("huggingface.co/introspection-auditing",
           "introspection-auditing")
req = urllib.request.Request(
    "https://arxiv.org/html/2604.16812v2",
    headers={"User-Agent": "research-probe/0.1"})
html = urllib.request.urlopen(req, timeout=40).read().decode("utf-8", "replace")
text = re.sub(r"<[^>]+>", " ", html)
text = re.sub(r"\s+", " ", text)
hits = [n for n in NEEDLES if n in text]
print("paper-html hits:", hits, "| bytes:", len(html))
for n in hits:
    m = re.search(re.escape(n) + r"[^ ]*", text)
    s = max(0, m.start() - 200)
    print(f"  ctx[{n}]: ...", text[s:m.end() + 200][:400])
# save the release sentence
idx = text.find("We release our IAs")
print("release sentence:", text[idx:idx + 220] if idx >= 0 else "NOT FOUND")
with open("/Users/curtisfox/.hermes/cache/scratch/ia-paper-html-r71.txt", "w") as fh:
    fh.write(text)
print("saved scratch/ia-paper-html-r71.txt")

# org members via the API's user listing (org page mentions 'userCount':2;
# members are usually not public — try the org's about endpoint)
try:
    members = json.load(urllib.request.urlopen(
        "https://huggingface.co/api/organizations/introspection-auditing/members",
        timeout=20))
    print("org members:", members)
except Exception as e:
    print("members endpoint:", e)