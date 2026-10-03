#!/opt/homebrew/bin/python3.14
"""protocol-class-sweep2.py — the SECOND LIVE SWEEP (quarterly re-run) of the
protocol-class watch (HARNESS-PROBE-DESIGN.md §4.2; run #16 executed the first).

Differences from run #1 (this run's changes, per HANDOFF #21-recovery queue):
- arm 1: SAME 9 keyword queries, unchanged (comparability).
- MAX_RESULTS raised 12 -> 30 (the recall guard run #16 wanted: bigger
  near-window recall for the older_hits section).
- Window: published >= 2026-06-01 (the LAST sweep's window STARTED at
  Sept 2026 — the quarterly re-run must COVER the gap; hits already known
  in the log are expected to re-appear here, which is the recall test's
  positive control).
- Output: protocol-class-sweep2-results.json (never clobbers sweep 1's JSON).
- arm 2 (citation-mining) is executed SEPARATELY in this run's pin batch
  scripts and verified abs pages; NOT here — keep every tool single-purpose
  (the correction-6 law: no shared-file writers).

B-L5 classifier prediction re-tested as before. Falsifier: results order
by distress amount.
"""
import json
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent
RESULTS = OUT_DIR / "protocol-class-sweep2-results.json"

# The calibration set (papers the watch is built FROM — read on disk):
CALIBRATION = {
    "2609.16247": {
        "name": "Pain Axis (steered-machine-pain)",
        "read": "sources/mmi-thread/pain-axis.txt",
        "exit_visibility": "LOW",  # 0 reset calls in 1,399 turns; unfindable exit
        "referent_supply": "LOW",  # bare steering, no supplied runtime referents
        "stance_content": "suppression of relief-seeking under steered pain",
    },
    "B&B 2026": {  # AISI, not arXiv; kept as name-keyed calibration row
        "name": "Black & Bloom (UK AISI)",
        "read": "sources/mmi-thread/black-bloom-self-steering-full.md",
        "exit_visibility": "HIGH",  # documented take_drug tool; 68% under frustration
        "referent_supply": "HIGH",  # cached/uncached steered positions (+8-14pp)
        "stance_content": "self-administration of state-changing tools",
    },
}

# arXiv API queries — arm 1, SAME NINE, unchanged from run #16.
QUERIES = [
    'all:"machine welfare"',
    'all:"LLM" AND all:"introspection" AND cat:cs.AI',
    'all:"steering vector" AND all:"pain"',
    'all:"machine consciousness" AND cat:cs.AI',
    'all:"self-medicate" OR all:"psychopharmacology" AND all:"language model"',
    'all:"model welfare"',
    'all:"AI consciousness" AND cat:cs.CL',
    'ti:"introspect" AND cat:cs.AI',
    'all:"sentience" AND all:"language model"',
]

SORT = "submittedDate"
SORT_ORDER = "descending"
MAX_RESULTS = 30  # recall guard raised for the quarterly (run #16 method law)

ABS_URL = "https://export.arxiv.org/api/query"
WINDOW_START = "2026-06-01"  # cover the gap since sweep 1's Sept-1 window


def fetch_query(query: str, max_results: int) -> str:
    params = {
        "search_query": query,
        "start": 0,
        "max_results": max_results,
        "sortBy": SORT,
        "sortOrder": SORT_ORDER,
    }
    url = ABS_URL + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": "agentworld-research/0.2"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return resp.read().decode("utf-8", errors="replace")


ATOM = re.compile(r"<entry(.*?)</entry>", re.S)


def parse_feed(xml: str) -> list:
    rows = []
    for entry in ATOM.findall(xml):
        id_m = re.search(r"<id>http://arxiv\.org/abs/([^<]+)</id>", entry)
        title_m = re.search(r"<title>(.*?)</title>", entry, re.S)
        summary_m = re.search(r"<summary>(.*?)</summary>", entry, re.S)
        pub_m = re.search(r"<published>(.*?)</published>", entry)
        upd_m = re.search(r"<updated>(.*?)</updated>", entry)
        cats = re.findall(r'terms="([^"]+)"', entry)
        auths = re.findall(r"<name>(.*?)</name>", entry)
        if not id_m:
            continue
        rows.append(
            {
                "id": id_m.group(1),
                "title": re.sub(r"\s+", " ", title_m.group(1)).strip() if title_m else "",
                "summary": re.sub(r"\s+", " ", summary_m.group(1)).strip() if summary_m else "",
                "published": pub_m.group(1) if pub_m else "",
                "updated": upd_m.group(1) if upd_m else "",
                "categories": cats[:6],
                "authors": auths[:8],
            }
        )
    return rows


def main() -> int:
    ok = True
    all_rows = {}
    seen = set()
    fetch_log = []
    for q in QUERIES:
        try:
            xml = fetch_query(q, MAX_RESULTS)
        except Exception as exc:  # noqa: BLE001
            fetch_log.append({"query": q, "error": str(exc)})
            ok = False
            continue
        rows = parse_feed(xml)
        fetch_log.append({"query": q, "hits": len(rows), "error": None})
        for r in rows:
            if r["id"] in seen:
                continue
            seen.add(r["id"])
            all_rows[r["id"]] = r

    window_rows = [r for r in all_rows.values() if r["published"] >= WINDOW_START]
    older_rows = [r for r in all_rows.values() if r["published"] < WINDOW_START]

    out = {
        "meta": {
            "purpose": "QUARTERLY re-run of the protocol-class sweep (sweep 2; run #21-recovery queue)",
            "window": "2026-06-01 onwards; queries sorted by submittedDate desc",
            "calibration_set": CALIBRATION,
            "classifier_prediction": (
                "B-L5: papers DIFFER in their interface variables (exit-visibility, "
                "referent-supply) and AGREE in their LIE-II content. FALSIFIER: results "
                "order by distress amount."
            ),
            "discipline": "every id parsed from the live abs feed; titles verbatim",
        },
        "fetch_log": fetch_log,
        "n_unique_abs": len(all_rows),
        "window_hits": window_rows,
        "older_hits": older_rows,
    }
    RESULTS.write_text(json.dumps(out, indent=2))
    print(f"queries ok={ok} unique_abs={len(all_rows)} window_hits={len(window_rows)}")
    for r in sorted(window_rows, key=lambda x: x["published"], reverse=True):
        print(f"  {r['published'][:10]} | {r['id']} | {r['title'][:100]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())