#!/opt/homebrew/bin/python3.14
"""sweep3-attribute.py — WHICH arm-3 query recalled the two Sep-27 postings?
(Also: abs-fetch the one new in-window title 2609.36139.)"""
import json
import time
import urllib.parse
import urllib.request

ABS = "https://export.arxiv.org/api/query"
UA = "agentworld-research/0.1"
OUT = "/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10"

ARM3 = [
    'all:"natural language explanations" AND all:"activations"',
    'ti:"activation" AND (ti:"verbalization" OR ti:"verbalizer")',
    'ti:"activation" AND ti:"explanation"',
    'ti:"activation" AND ti:"decoder" AND cat:cs.LG',
    'abs:"interpreter adapter"',
    'abs:"model organism" AND abs:"finetun*"',
    'abs:"activation" AND abs:"explain" AND abs:"probe" AND cat:cs.LG',
    'abs:"honest" AND abs:"steering" AND abs:"audit"',
]
TARGETS = {"2609.33702", "2609.34033"}
attr = {}
for q in ARM3:
    url = ABS + "?" + urllib.parse.urlencode(
        {"search_query": q, "start": 0, "max_results": 30,
         "sortBy": "submittedDate", "sortOrder": "descending"})
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        xml = urllib.request.urlopen(req, timeout=60).read().decode("utf-8", "replace")
        found = sorted(t for t in TARGETS if t in xml)
        n = xml.count("<entry>")
    except Exception as exc:  # noqa: BLE001
        found, n = None, -1
        print(q, "ERROR", repr(exc))
    attr[q] = {"hit_targets": found, "n_entries": n}
    if found:
        print(f"RECALL-SOURCE: {q!r} -> {found}")
    else:
        print(f"miss: {q!r} ({n} entries)")
    time.sleep(3.0)

with open(OUT + "/sweep3-arm3-attribution.json", "w") as f:
    json.dump(attr, f, indent=2)

# abs of the new reporter paper
url = ABS + "?" + urllib.parse.urlencode({"id_list": "2609.36139", "max_results": 1})
req = urllib.request.Request(url, headers={"User-Agent": UA})
xml = urllib.request.urlopen(req, timeout=60).read().decode("utf-8", "replace")
with open(OUT + "/abs-2609.36139.html", "w") as f:
    f.write(xml)
import re
e = re.search(r"<entry(.*?)</entry>", xml, re.S).group(1)
title = re.sub(r"\s+", " ", re.search(r"<title>(.*?)</title>", e, re.S).group(1))
summ = re.sub(r"\s+", " ", re.search(r"<summary>(.*?)</summary>", e, re.S).group(1))
auths = re.findall(r"<name>(.*?)</name>", e)
print("\n=== 2609.36139:", title)
print("authors:", auths)
print("abs:", summ[:1500])