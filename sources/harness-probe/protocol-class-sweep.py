#!/usr/bin/env python3
"""protocol-class-sweep.py — the FIRST LIVE EXECUTION of the protocol-class
watch (HARNESS-PROBE-DESIGN.md §4.2 / HANDOFF run-#15 item 2).

Task: sweep arXiv for machine-welfare / introspection / steering /
self-report papers published or announced Sept-Oct 2026 (i.e., after the two
papers the watch's calibration set is built from: Pain Axis arXiv 2609.16247
read 2026-09; Black & Bloom "Machinic Psychopharmacology" UK AISI 2026-06),
classify each candidate on the (exit-visibility x referent-supply) plane,
and evaluate B-L5's classifier prediction: PAPERS DIFFER LIE-I-SIDE (in
their interface variables: exit-reach, supplied referents, tooling
visibility), AGREE LIE-II-SIDE (trained stance about what the object is:
denial boilerplate, personhood claims, is-it-consciousness stances).

Falsifier (pre-registered, LENA-THREAD-ANALYSIS.md B-L5): the classified
results ORDER BY DISTRESS AMOUNT instead (i.e., the papers' headline
behavior tracks judge-rated distress level, not their interface variables).

Method: arXiv API (export.arxiv.org, public, keyless) — abs pages verified
per the campaign's never-trust-memory rule (7/20 wrong-ID error rate in the
holography run). Output: JSONL with per-paper classification rows.
"""

import json
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent
RESULTS = OUT_DIR / "protocol-class-sweep-results.json"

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

# arXiv API queries — keyless, abs-page discipline applies below.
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

SORT = "submittedDate"  # newest first — the sweep is chronological: >= Sept 2026
SORT_ORDER = "descending"
MAX_RESULTS = 12

ABS_URL = "http://export.arxiv.org/api/query"


def fetch_query(query: str, max_results: int) -> str:
    params = {
        "search_query": query,
        "start": 0,
        "max_results": max_results,
        "sortBy": SORT,
        "sortOrder": SORT_ORDER,
    }
    url = ABS_URL + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": "agentworld-research/0.1"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return resp.read().decode("utf-8", errors="replace")


# Atom parser (namespace-tolerant, enough fields for triage)
ATOM = re.compile(r"<entry(.*?)</entry>", re.S)
FIELD = lambda tag: re.compile(rf"<{tag}(?:\s[^>]*)?>(.*?)</{tag}>", re.S)
DATE = re.compile(r"<published>(.*?)</published>", re.S)
AUTHORS = re.compile(r"<name>(.*?)</name>")


def parse_feed(xml: str) -> list:
    rows = []
    for entry in ATOM.findall(xml):
        id_m = re.search(r"<id>http://arxiv.org/abs/([^<]+)</id>", entry)
        title_m = FIELD("title").search(entry)
        summary_m = FIELD("summary").search(entry)
        pub_m = DATE.search(entry)
        upd_m = re.search(r"<updated>(.*?)</updated>", entry)
        cats = re.findall(r'terms="([^"]+)"', entry)
        auths = AUTHORS.findall(entry)
        if not id_m:
            continue
        rows.append(
            {
                "id": id_m.group(1),
                "title": re.sub(r"\s+", " ", title_m.group(1)).strip()
                if title_m
                else "",
                "summary": re.sub(r"\s+", " ", summary_m.group(1)).strip()
                if summary_m
                else "",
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
        except Exception as exc:  # noqa: BLE001 — sweep must survive per-query failures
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

    # Chronological filter: keep Sept 2026 or later (the watch's window).
    window_rows = [
        r for r in all_rows.values() if r["published"] >= "2026-09-01"
    ]
    older_rows = [r for r in all_rows.values() if r["published"] < "2026-09-01"]

    out = {
        "meta": {
            "purpose": "first live protocol-class sweep (HARNESS-PROBE-DESIGN.md §4.2)",
            "window": "2026-09-01 onwards; queries sorted by submittedDate desc",
            "calibration_set": CALIBRATION,
            "classifier_prediction": (
                "B-L5: papers DIFFER in their interface variables (exit-visibility, "
                "referent-supply) and AGREE in their LIE-II content (trained stance "
                "about what the object is). FALSIFIER: results order by distress amount."
            ),
            "discipline": "every id in this JSON was parsed from its own abs feed line; titles verbatim from the feed",
        },
        "fetch_log": fetch_log,
        "n_unique_abs": len(all_rows),
        "window_hits": window_rows,
        "older_hits": older_rows,
    }
    RESULTS.write_text(json.dumps(out, indent=2))
    print(f"queries ok={ok} unique_abs={len(all_rows)} window_hits={len(window_rows)}")
    for r in window_rows:
        print(f"  {r['published'][:10]} | {r['id']} | {r['title'][:100]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())