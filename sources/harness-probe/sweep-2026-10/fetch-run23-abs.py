#!/usr/bin/env python3
"""RUN #23 queue-discharge, step 1: abs pages for the four [UV] papers.
Fetch discipline: abs page FIRST (title exact, version id, authors), then
version check, THEN pdf at version-read. Writes abs-<id>.html files into
sweep-2026-10/ and prints a compact report."""
import urllib.request, re, sys, time

OUT = "/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10"
IDS = ["2609.25021", "2608.21664", "2607.18553", "2606.32038"]

def fetch(url, timeout=60):
    req = urllib.request.Request(url, headers={"User-Agent": "agentworld-research/1"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()

report = []
for aid in IDS:
    url = f"https://export.arxiv.org/api/query?id_list={aid}"
    try:
        raw = fetch(url).decode("utf-8", "replace")
    except Exception as e:
        report.append(f"{aid}: FETCH-FAIL {e}")
        continue
    title = re.search(r"<title>(.*?)</title>", raw.replace("\n", " ")[:4000])
    titles = re.findall(r"<title>(.*?)</title>", raw.replace("\n", ""))
    # entry title is the 2nd <title> (first is the feed header)
    etitle = titles[1].strip() if len(titles) > 1 else "??"
    authors = re.findall(r"<name>(.*?)</name>", raw)
    vmatch = re.search(r"https?://arxiv.org/abs/" + re.escape(aid) + r"(v\d+)", raw)
    ver = vmatch.group(1) if vmatch else "??"
    pub = re.search(r"<published>(.*?)</published>", raw)
    upd = re.search(r"<updated>(.*?)</updated>", raw)
    # open the full abs page HTML too
    try:
        page = fetch(f"https://arxiv.org/abs/{aid}").decode("utf-8", "replace")
        stamp = re.search(r"\[v\d+\]", page)
        revision = re.findall(r"revised\s*<[^>]*>([^<]+)", page)[:3]
    except Exception as e:
        page, stamp, revision = f"PAGE-FAIL {e}", None, []
    with open(f"{OUT}/abs-{aid}.html", "w") as f:
        f.write(page)
    report.append(
        f"{aid} | {ver} | pub {pub.group(1) if pub else '??'} | upd {upd.group(1) if upd else '??'}\n"
        f"  TITLE: {etitle}\n  AUTHORS: {', '.join(authors[:8])}\n"
        f"  revision dates on page: {revision}"
    )
    time.sleep(2)

print("\n".join(report))