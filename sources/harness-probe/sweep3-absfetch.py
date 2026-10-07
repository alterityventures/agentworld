#!/opt/homebrew/bin/python3.14
"""sweep3-absfetch.py — abs pages for the sweep-3 new finds (the never-trust-
memory rule: every ID on file from its own Atom feed)."""
import re
import time
import urllib.parse
import urllib.request

ABS = "https://export.arxiv.org/api/query"
UA = "agentworld-research/0.1"
OUT = "/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10"

IDS = ["2610.07334", "2609.23215", "2608.02657", "2609.07876", "2609.24504",
       "2609.38374", "2608.13538"]
for aid in IDS:
    url = ABS + "?" + urllib.parse.urlencode({"id_list": aid, "max_results": 1})
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        xml = urllib.request.urlopen(req, timeout=60).read().decode("utf-8", "replace")
        with open(f"{OUT}/abs-{aid}.html", "w") as f:
            f.write(xml)
        e = re.search(r"<entry(.*?)</entry>", xml, re.S).group(1)
        title = re.sub(r"\s+", " ", re.search(r"<title>(.*?)</title>", e, re.S).group(1))
        summ = re.sub(r"\s+", " ", re.search(r"<summary>(.*?)</summary>", e, re.S).group(1))
        auths = re.findall(r"<name>(.*?)</name>", e)
        print(f"=== {aid}: {title}")
        print("   authors:", ", ".join(auths[:10]))
        print("   abs:", summ[:900].strip())
        print()
    except Exception as exc:  # noqa: BLE001
        print(f"=== {aid}: ERROR {exc!r}")
    time.sleep(3.2)