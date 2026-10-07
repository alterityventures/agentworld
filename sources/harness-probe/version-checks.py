#!/opt/homebrew/bin/python3.14
"""version-checks.py — ride-along version verifications for run 65:
1. Survey 2607.11881: live version (abs-only watch item — no bet rides).
2. B&K 2609.35591: v2 update timestamp (for the v1->v2 watch note).
3. Sweep-2 vs sweep-3 recall comparability (window items not re-found).
"""
import json
import re
import time
import urllib.parse
import urllib.request

ABS = "https://export.arxiv.org/api/query"
UA = "agentworld-research/0.1"


def api(params):
    url = ABS + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    return urllib.request.urlopen(req, timeout=60).read().decode("utf-8", "replace")


for aid in ["2607.11881", "2609.35591"]:
    xml = api({"id_list": aid, "max_results": 1})
    e = re.search(r"<entry(.*?)</entry>", xml, re.S).group(1)
    title = re.sub(r"\s+", " ", re.search(r"<title>(.*?)</title>", e, re.S).group(1))
    pub = re.search(r"<published>(.*?)</published>", e).group(1)
    upd = re.search(r"<updated>(.*?)</updated>", e).group(1)
    print(f"=== {aid}: {title}\n    published={pub} updated={upd}")
    time.sleep(3.0)

# sweep-2 window items NOT re-found in sweep 3 (for the comparability note)
s2 = json.load(open("/Users/curtisfox/agentworld/sources/harness-probe/protocol-class-sweep2-results.json"))
s3 = json.load(open("/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10/protocol-class-sweep3-results.json"))
s2_win = {r["id"].split("v")[0] for r in s2["window_hits"]}
ids3 = {r["id"].split("v")[0] for r in s3["window_hits"]}
older3 = {r["id"].split("v")[0] for r in s3["older_hits"]}
print("\nsweep2 window items NOT in sweep3 (window or older):", sorted(s2_win - ids3 - older3))
print("sweep3 unique ids:", len(ids3 | older3), "| sweep2 unique ids:",
      len({r['id'].split('v')[0] for r in s2['window_hits'] + s2['older_hits']}))