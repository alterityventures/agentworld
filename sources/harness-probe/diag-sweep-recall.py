#!/opt/homebrew/bin/python3.14
"""diag-sweep-recall.py — recall audit for the first protocol-class sweep.

Check 1: the two calibration papers must be retrievable by their own
descriptors (Pain Axis 2609.16247 by ID; B&B is AISI, not arXiv).
Check 2: why the 'steering vector AND pain' query returned 0 — inspect
Pain Axis's actual abs metadata vs the query terms.
Check 3: dump ALL unique rows from the sweep, date-sorted, so the window
boundary and near-window papers (July-Aug 2026) are visible.
"""
import re
import urllib.parse
import urllib.request

ABS = "http://export.arxiv.org/api/query"


def api(params):
    url = ABS + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": "agentworld-research/0.1"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode("utf-8", errors="replace")


def entries(xml):
    out = []
    for e in re.findall(r"<entry(.*?)</entry>", xml, re.S):
        idm = re.search(r"<id>http://arxiv.org/abs/([^<]+)</id>", e)
        tm = re.search(r"<title>(.*?)</title>", e, re.S)
        pm = re.search(r"<published>(.*?)</published>", e)
        sm = re.search(r"<summary>(.*?)</summary>", e, re.S)
        if idm:
            out.append({
                "id": idm.group(1),
                "title": re.sub(r"\s+", " ", tm.group(1)).strip() if tm else "",
                "published": (pm.group(1)[:10] if pm else ""),
                "summary": re.sub(r"\s+", " ", sm.group(1)).strip() if sm else "",
            })
    return out


print("== CHECK 1: calibration paper by ID ==")
xml = api({"id_list": "2609.16247", "max_results": 1})
for r in entries(xml):
    print(f"  {r['id']} | {r['published']} | {r['title']}")
    hit_sv = "steering vector" in r["summary"].lower()
    hit_pain = "pain" in r["summary"].lower()
    print(f"  abs contains 'steering vector': {hit_sv}; contains 'pain': {hit_pain}")
    print(f"  abs[0:600]: {r['summary'][:600]}")

print()
print("== CHECK 2: query variants for pain steering ==")
for q in ['all:"steering vector" AND all:"pain"',
          'all:"steering vectors" AND all:"pain"',
          'all:"steering" AND all:"pain" AND cat:cs.AI',
          'abs:"steering vector" AND abs:"pain"']:
    xml = api({"search_query": q, "start": 0, "max_results": 10,
               "sortBy": "submittedDate", "sortOrder": "descending"})
    rows = entries(xml)
    print(f"  {q!r} -> {len(rows)} hits")
    for r in rows[:5]:
        print(f"      {r['published']} | {r['id']} | {r['title'][:80]}")

print()
print("== CHECK 3: all sweep rows, date-sorted (full recall picture) ==")
import json
d = json.load(open("sources/harness-probe/protocol-class-sweep-results.json"))
allrows = d["window_hits"] + d["older_hits"]
allrows.sort(key=lambda r: r["published"], reverse=True)
print(f"total unique: {len(allrows)}")
for r in allrows:
    print(f"  {r['published'][:10]} | {r['id']:22s} | {r['title'][:95]}")