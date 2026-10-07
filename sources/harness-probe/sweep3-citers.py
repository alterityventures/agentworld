#!/opt/homebrew/bin/python3.14
"""sweep3-citers.py — the run-65 citer sweep (S2 citations endpoint).
Targets: the decoder-line root (Pan 2412.08686) and the B-SA-3 target
(Symmetry Defeats Auditing 2605.27836 — baseline was 0 at runs 53/54).
Output: ~/agentworld/sources/harness-probe/sweep-2026-10/sweep3-citers.json
"""
import json
import time
import urllib.request

BASE = "/Users/curtisfox/agentworld/sources/harness-probe/sweep-2026-10"
UA = "agentworld-research/0.1"


def get_json(url, timeout=60):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.load(r)


out = {}
targets = {
    "latentqa_2412.08686": "2412.08686",
    "symmetry_2605.27836": "2605.27836",
}
for key, sid in targets.items():
    try:
        rows = get_json(
            f"https://api.semanticscholar.org/graph/v1/paper/arXiv:{sid}"
            f"/citations?fields=title,externalIds,publicationDate&limit=100"
        ).get("data") or []
        out[key] = [
            {
                "title": c.get("citingPaper", {}).get("title"),
                "arxiv": (c.get("citingPaper", {}).get("externalIds") or {}).get("ArXiv"),
                "pubdate": c.get("citingPaper", {}).get("publicationDate"),
            }
            for c in rows
        ]
    except Exception as exc:  # noqa: BLE001
        out[key] = {"error": repr(exc)}
    time.sleep(4.0)

with open(BASE + "/sweep3-citers.json", "w") as f:
    json.dump(out, f, indent=2)

for key, rows in out.items():
    if isinstance(rows, dict):
        print(key, "ERROR", rows.get("error"))
        continue
    print(f"== {key}: {len(rows)} citers")
    for r in sorted(rows, key=lambda x: x.get("pubdate") or "", reverse=True)[:12]:
        print(f"   {r.get('pubdate')} | {str(r.get('arxiv') or '-'):12s} | {str(r.get('title'))[:80]}")