#!/opt/homebrew/bin/python3.14
"""protocol-class-sweep3.py — the THIRD LIVE SWEEP (quarterly re-run) of the
protocol-class watch (HARNESS-PROBE-DESIGN.md §4.2; run 65 executes it).

Carries the run-52 PRE-REGISTERED fix: the THIRD QUERY-ARM (the recall-gap
repair). Run 52's diagnosis: two Sep-27-2026 postings (2609.33702 NLA
confabulation, 2609.34033 Faithful Activation Verbalization) posted INSIDE
both quarterly sweeps' windows yet appear in NEITHER sweep's result JSON —
the sweeps' query vocabulary (memory-continuity/introspection/welfare) does
not reach the NLA/verbalizer literature's own names for its objects.
Pre-registered fix (watch §51, verbatim): arm 3 = verbalization-class anchors
(NLA / activation verbalization / activation explanation / activation decoder
/ interpreter adapter / model-organism leak).

Structure (single-purpose tool; never clobbers sweep 1/2 JSONs):
- ARM 1: the SAME NINE keyword queries (comparability control).
- ARM 3: EIGHT verbalization-class queries (the fix).
- RECALL-REPAIR SELF-CHECK (machine verdict in the JSON):
  * repair-test: the two Sep-27 postings MUST appear in THIS sweep's results
    (abs-verified via the arXiv API) — the gap's repair;
  * gap-reproduction control: both IDs grepped in sweep-1/sweep-2 JSONs —
    expected ABSENT (the diagnosis's reproduction);
  * positive controls: 2609.16247 (Pain Axis), 2610.06174 (Izawa) must be
    returned by their own queries.
- ARM 2 (citation mining) SHIPPED SEPARATELY: sweep3-citations.json (S2
  batch call over the decoder-line root + the watch-bet primaries — the
  B-SA-3 / B-IZ / B-SG / B-PA / B-MK / B-SY citation baselines in ONE call).
- WATCH RIDE-ALONGS (same run, separate files, fetched before the sweep):
  sweep3-watch.json — GitHub repo states + arXiv version checks.

Window: PUBLISHED >= 2026-09-15 (covers sweep-2's tail + the current
quarter-to-date; older hits retained for census).
"""
import json
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent
RESULTS = OUT_DIR / "protocol-class-sweep3-results.json"
CITES = OUT_DIR / "sweep3-citations.json"
WATCH = OUT_DIR / "sweep3-watch.json"

AGENTWORLD = Path("/Users/curtisfox/agentworld/sources/harness-probe")
SWEEP1 = AGENTWORLD / "protocol-class-sweep-results.json"
SWEEP2 = AGENTWORLD / "protocol-class-sweep2-results.json"

WINDOW_START = "2026-09-15"

ARM1 = [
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

# ARM 3 — the run-52 pre-registration, executed verbatim as an arm:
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

CITATION_IDS = [
    "arXiv:2412.08686",   # Pan LatentQA (decoder-line root)
    "arXiv:2605.27836",   # Symmetry Defeats Auditing (B-SA-3 baseline, was 0)
    "arXiv:2610.06174",   # Izawa anosognosia (B-IZ baselines)
    "arXiv:2602.02467",   # Steinmetz Yalon (B-SY baselines)
    "arXiv:2605.26242",   # Singh criterion (B-SG baselines)
    "arXiv:2606.12747",   # PAB (B-PA baselines)
    "arXiv:2602.06941",   # ESR (B-MK baselines)
    "arXiv:2603.21396",   # Macar mechanisms (B-MA)
    "arXiv:2511.21399",   # Rivera steering awareness (B-RV)
]

REPO_PROBES = [
    ("HOT-3-empty-release", "https://api.github.com/repos/Noamste21/HOT-3"),
    ("Macar-mechanisms", "https://api.github.com/repos/uzaymacar/introspective-awareness"),
    ("ESR", "https://api.github.com/repos/agencyenterprise/endogenous-steering-resistance"),
    ("SAD-ia-pilot", "https://api.github.com/repos/elsehow/ia-pilot"),
    ("TransluceAI-org-pcd-watch", "https://api.github.com/orgs/TransluceAI/repos?per_page=100"),
]

VERSION_PROBES = ["2602.02467", "2606.12747", "2602.06941", "2512.15712"]

ABS = "https://export.arxiv.org/api/query"
S2_BATCH = "https://api.semanticscholar.org/graph/v1/paper/batch?fields=citationCount,influentialCitationCount,title,externalIds,publicationDate"

ATOM = re.compile(r"<entry(.*?)</entry>", re.S)


def fetch_url(url, timeout=60, data=None):
    req = urllib.request.Request(
        url,
        data=data,
        headers={"User-Agent": "agentworld-research/0.1"},
    )
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", errors="replace")


def parse_feed(xml):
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
        rows.append({
            "id": id_m.group(1),
            "title": re.sub(r"\s+", " ", title_m.group(1)).strip() if title_m else "",
            "summary": re.sub(r"\s+", " ", summary_m.group(1)).strip() if summary_m else "",
            "published": pub_m.group(1) if pub_m else "",
            "updated": upd_m.group(1) if upd_m else "",
            "categories": cats[:6],
            "authors": auths[:8],
        })
    return rows


def api(params):
    return fetch_url(ABS + "?" + urllib.parse.urlencode(params))


def arxiv_by_id(arxiv_id):
    xml = api({"id_list": arxiv_id, "max_results": 1})
    rows = parse_feed(xml)
    return rows[0] if rows else None


def main():
    fetch_log = []
    all_rows = {}
    seen = set()

    for arm_name, queries in (("arm1", ARM1), ("arm3", ARM3)):
        for q in queries:
            try:
                xml = api({"search_query": q, "start": 0, "max_results": 30,
                           "sortBy": "submittedDate", "sortOrder": "descending"})
            except Exception as exc:  # noqa: BLE001
                fetch_log.append({"arm": arm_name, "query": q, "error": str(exc)})
                continue
            rows = parse_feed(xml)
            fetch_log.append({"arm": arm_name, "query": q, "hits": len(rows),
                              "error": None})
            for r in rows:
                if r["id"] in seen:
                    continue
                seen.add(r["id"])
                all_rows[r["id"]] = r
            time.sleep(3.0)  # arXiv API courtesy

    # ---- recall-repair self-check ----
    repair_ids = ["2609.33702", "2609.34033"]
    repair_found = {rid: (rid in all_rows) for rid in repair_ids}
    gap_reproduction = {}
    for rid in repair_ids:
        in1 = rid in SWEEP1.read_text()
        in2 = rid in SWEEP2.read_text()
        gap_reproduction[rid] = {"sweep1": in1, "sweep2": in2}
    pos_control = {}
    for rid, q in [("2609.16247", None), ("2610.06174", None)]:
        live = arxiv_by_id(rid)
        pos_control[rid] = {"live_title": (live or {}).get("title", ""),
                            "in_sweep3": bool(live and rid in all_rows)}
        time.sleep(2.0)
    # force-include live-fetched positives so their rows are on file
    for rid in ["2609.16247", "2610.06174", "2609.33702", "2609.34033"]:
        if rid not in all_rows:
            live = arxiv_by_id(rid)
            if live:
                all_rows[rid] = live
            time.sleep(2.0)

    window_rows = [r for r in all_rows.values() if r["published"] >= WINDOW_START]
    older_rows = [r for r in all_rows.values() if r["published"] < WINDOW_START]

    out = {
        "meta": {
            "purpose": "QUARTERLY sweep 3 (run 65) — carries the run-52 pre-registered THIRD QUERY-ARM (recall-gap repair)",
            "window": "2026-09-15 onwards; queries sorted by submittedDate desc",
            "arm1": "SAME NINE queries (comparability control)",
            "arm3": "EIGHT verbalization-class queries (the fix, executed verbatim as pre-registered)",
            "arm2_note": "citation-mining shipped separately: sweep3-citations.json",
            "classifier_prediction": (
                "B-L5: papers DIFFER in interface variables (exit-visibility, "
                "referent-supply) and AGREE in LIE-II content. FALSIFIER: results order by distress amount."
            ),
            "discipline": "every id parsed from the live abs feed; titles verbatim",
        },
        "fetch_log": fetch_log,
        "n_unique_abs": len(all_rows),
        "recall_repair": {
            "repair_test": repair_found,
            "gap_reproduction_sweeps1_2": gap_reproduction,
            "positive_controls": pos_control,
        },
        "window_hits": window_rows,
        "older_hits": older_rows,
    }
    RESULTS.write_text(json.dumps(out, indent=2))
    print(f"sweep3 done: unique_abs={len(all_rows)} window={len(window_rows)}")
    print("repair_test:", repair_found, "| pos_controls:",
          {k: v["in_sweep3"] for k, v in pos_control.items()})
    for r in sorted(window_rows, key=lambda x: x["published"], reverse=True):
        print(f"  {r['published'][:10]} | {r['id']:22s} | {r['title'][:96]}")
    return 0


def main_watch():
    out = {}
    # GitHub repos
    for name, url in REPO_PROBES:
        try:
            raw = fetch_url(url, timeout=40)
            data = json.loads(raw)
            if isinstance(data, list):
                out[name] = {
                    "kind": "org_repo_list",
                    "n_repos": len(data),
                    "names": sorted(r.get("name", "") for r in data),
                }
            else:
                out[name] = {
                    "kind": "repo",
                    "full_name": data.get("full_name"),
                    "created_at": data.get("created_at"),
                    "pushed_at": data.get("pushed_at"),
                    "size_kb": data.get("size"),
                    "language": data.get("language"),
                }
        except Exception as exc:  # noqa: BLE001
            out[name] = {"error": repr(exc)}
        time.sleep(2.0)
    # arXiv version checks (live, og-discipline)
    for vid in VERSION_PROBES:
        try:
            xml = api({"id_list": vid, "max_results": 1})
            rows = parse_feed(xml)
            out[f"arxiv_{vid}"] = {"id_version": rows[0]["id"] if rows else None,
                                   "updated": rows[0]["updated"] if rows else None}
        except Exception as exc:  # noqa: BLE001
            out[f"arxiv_{vid}"] = {"error": repr(exc)}
        time.sleep(2.0)
    WATCH.write_text(json.dumps(out, indent=2))
    print("watch probes done ->", WATCH.name)
    for k, v in out.items():
        if isinstance(v, dict) and "error" not in v:
            print(f"  {k}: pushed_at={v.get('pushed_at', '-')} size={v.get('size_kb', '-')}"
                  if v.get("kind") == "repo" else f"  {k}: {v.get('n_repos', v)}")
    return 0


def main_cites():
    body = json.dumps({"ids": CITATION_IDS}).encode()
    try:
        raw = fetch_url(S2_BATCH, timeout=60, data=body)
        data = json.loads(raw)
    except Exception as exc:  # noqa: BLE001
        CITES.write_text(json.dumps({"error": repr(exc)}, indent=2))
        print("s2 batch FAILED:", repr(exc))
        return 1
    # NOTE (run 65): the batch endpoint returns a BARE LIST of paper records
    # (or a list with nulls for unmatched IDs) — NOT an envelope with "data".
    recs = data if isinstance(data, list) else data.get("data", [])
    rows = {}
    for rec in recs:
        if not rec:
            continue
        ext = rec.get("externalIds") or {}
        rows[ext.get("ArXiv", rec.get("DOI", rec.get("PaperId", "?")))] = {
            "title": rec.get("title"),
            "citationCount": rec.get("citationCount"),
            "influentialCitationCount": rec.get("influentialCitationCount"),
        }
    out = {
        "meta": "S2 citation baselines for the watch bets (B-SA-3 was 0 at run 53/54; "
                "B-IZ/B-SG/B-PA/B-MK/B-SY registered from their read-runs)",
        "retrieved_at": "2026-10-08 run 65",
        "rows": rows,
    }
    CITES.write_text(json.dumps(out, indent=2))
    print("citations done ->", CITES.name)
    for k, v in sorted(rows.items()):
        print(f"  {k:14s} cites={v['citationCount']:>4} infl={v['influentialCitationCount']:>3} | {str(v['title'])[:60]}")
    return 0


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "watch":
        sys.exit(main_watch())
    if len(sys.argv) > 1 and sys.argv[1] == "cites":
        sys.exit(main_cites())
    sys.exit(main())